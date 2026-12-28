import { useState, useEffect, useCallback, useRef, lazy, Suspense } from 'react'
import { useNavigationGuard } from '../hooks/useUnsavedChanges'
import Sidebar, { type TabId } from './Sidebar'
import { ClipboardList, Coffee, Pencil, Leaf, Flame, Ban } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { useCafeSettings, useMoney } from './CafeSettingsContext'
import { NotificationsProvider } from './NotificationsProvider'
import OverviewTab from './OverviewTab'
import AccountDetails, { type MeProfile } from './AccountDetails'
import { panelIndex, tabFromLocation, tabUrl } from '../panelNavigation'

// Zakładki ładowane na żądanie — maplibre-gl (ProfileTab → LocationPicker)
// nie trafia do głównego bundla.
const MenuEditor      = lazy(() => import('./MenuEditor'))
const ReservationTab  = lazy(() => import('./ReservationTab'))
const ProfileTab      = lazy(() => import('./ProfileTab'))
const ReviewsTab      = lazy(() => import('./ReviewsTab'))
const OrdersTab       = lazy(() => import('./OrdersTab'))
const WebsiteTab      = lazy(() => import('./WebsiteTab'))
const LoyaltyTab      = lazy(() => import('./LoyaltyTab'))
const BillingTab      = lazy(() => import('./BillingTab'))
const NewsTab         = lazy(() => import('./NewsTab'))
const AnalyticsTab    = lazy(() => import('./AnalyticsTab'))
const AccountTab      = lazy(() => import('./AccountTab'))

function TabFallback() {
  const { t } = useI18n()
  return (
    <div className="loading-state">
      <div className="loading-spinner" />
      <p>{t('common.loading')}</p>
    </div>
  )
}

interface AuthState {
  token: string
  cafe_id: string
  cafe_name: string
  owner_name: string
}

interface ServerItem {
  id: string
  name: string
  description?: string
  price: number
  position: number
  is_vege: boolean
  is_hot: boolean
  is_unavailable: boolean
  allergens?: string[]
  variants?: { id: string; name: string; price: number }[]
}

interface ServerSection {
  id: string
  name: string
  position: number
  items: ServerItem[]
}

interface Props {
  auth: AuthState
  profile: Record<string, unknown> | null
  loadingProfile: boolean
  onLogout: () => void
}

export default function Dashboard({ auth, profile, loadingProfile, onLogout }: Props) {
  const { t } = useI18n()
  const money = useMoney()
  const { loaded, regionConfirmed, timeZone, currency } = useCafeSettings()
  const [regionHintHidden, setRegionHintHidden] = useState(false)
  const p = profile as MeProfile | null
  const cafeName  = p?.cafe_name  ?? auth.cafe_name
  const ownerName = p?.owner_name ?? auth.owner_name
  const cafeId    = p?.id         ?? auth.cafe_id

  const [activeTab, setActiveTab] = useState<TabId>(() => tabFromLocation() ?? 'overview')
  const indexRef = useRef(panelIndex() ?? 0)
  const tabRef = useRef(activeTab)
  const restoreRef = useRef<{ index: number; target: number; approved: boolean; restored: boolean } | null>(null)
  const approvedIndexRef = useRef<number | null>(null)
  const guard = useNavigationGuard()
  const selectTab = useCallback((tab: TabId) => {
    if (tab === tabRef.current) return
    guard(() => {
      const index = indexRef.current + 1
      window.history.pushState({ caffenacciPanelIndex: index }, '', tabUrl(tab))
      indexRef.current = index
      tabRef.current = tab
      setActiveTab(tab)
    })
  }, [guard])

  useEffect(() => {
    window.history.replaceState(
      { ...window.history.state, caffenacciPanelIndex: indexRef.current },
      '',
      tabUrl(tabRef.current),
    )
    const onPopState = () => {
      const index = panelIndex()
      const tab = tabFromLocation()
      if (index === null || !tab) return

      const restore = restoreRef.current
      if (restore) {
        if (index === restore.index) {
          restore.restored = true
          restoreRef.current = null
          if (restore.approved) {
            approvedIndexRef.current = restore.target
            window.history.go(restore.target - index)
          }
        }
        return
      }

      const commit = () => {
        indexRef.current = index
        tabRef.current = tab
        setActiveTab(tab)
      }
      if (approvedIndexRef.current === index) {
        approvedIndexRef.current = null
        commit()
        return
      }
      if (index === indexRef.current) return
      let accepted = false
      let waiting = false
      const transaction = { index: indexRef.current, target: index, approved: false, restored: false }
      guard(() => {
        accepted = true
        if (waiting) {
          transaction.approved = true
          if (transaction.restored) {
            approvedIndexRef.current = transaction.target
            window.history.go(transaction.target - transaction.index)
          }
        } else {
          commit()
        }
      })
      if (!accepted) {
        waiting = true
        restoreRef.current = transaction
        window.history.go(indexRef.current - index)
      }
    }
    window.addEventListener('popstate', onPopState)
    return () => window.removeEventListener('popstate', onPopState)
  }, [guard])
  const [showMenuEditor, setShowMenuEditor] = useState(false)
  const [menuSections, setMenuSections]     = useState<ServerSection[]>([])
  const [loadingMenu, setLoadingMenu]       = useState(true)

  useEffect(() => {
    fetchMenu()
  }, [])

  async function fetchMenu() {
    setLoadingMenu(true)
    try {
      const res = await fetch(`${API_URL}/menu`, {
        headers: { Authorization: `Bearer ${auth.token}` },
      })
      if (res.ok) {
        const data = await res.json()
        setMenuSections(data.sections ?? [])
      }
    } catch { /* ignore */ }
    finally { setLoadingMenu(false) }
  }

  function handleMenuEditorClose() {
    setShowMenuEditor(false)
    fetchMenu()
  }

  const hasMenu = menuSections.length > 0

  return (
    <NotificationsProvider token={auth.token} cafeId={cafeId} onOpenTab={selectTab}>
      {showMenuEditor && (
        <Suspense fallback={null}>
          <MenuEditor token={auth.token} onClose={handleMenuEditorClose} />
        </Suspense>
      )}

      <div className="app-shell">
        <Sidebar
          activeTab={activeTab}
          onSelectTab={selectTab}
          cafeName={cafeName}
          ownerName={ownerName}
          onLogout={() => guard(onLogout)}
        />

        <div className="app-main">
          <main className="dashboard-main">
            <Suspense fallback={<TabFallback />}>
              {loaded && !regionConfirmed && !regionHintHidden && activeTab !== 'profile' && (
                <div className="region-banner" role="status">
                  <span>{t('region.banner.text', { tz: timeZone, currency })}</span>
                  <span className="region-banner__actions">
                    <button type="button" className="btn btn--outline-dark btn--sm" style={{ width: 'auto' }}
                      onClick={() => selectTab('profile')}>{t('region.banner.cta')}</button>
                    <button type="button" className="link-btn" onClick={() => setRegionHintHidden(true)}>
                      {t('region.banner.dismiss')}
                    </button>
                  </span>
                </div>
              )}

              {/* PRZEGLĄD */}
              {activeTab === 'overview' && (
                <OverviewTab
                  token={auth.token}
                  cafeId={cafeId}
                  cafeName={cafeName}
                  ownerName={ownerName}
                  hasMenu={hasMenu}
                  onOpenTab={selectTab}
                />
              )}

              {/* STATYSTYKI */}
              {activeTab === 'analytics' && (
                <div className="dashboard-content">
                  <AnalyticsTab token={auth.token} cafeName={cafeName} />
                </div>
              )}

              {/* MENU */}
              {activeTab === 'menu' && (
                <div className="dashboard-content">
                  <div style={{ display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
                    <div>
                      <div className="page-header__eyebrow">{t('common.management')}</div>
                      <h1 className="page-header__title">{t('dashboard.menu.title')}</h1>
                    </div>
                    <button
                      className="btn btn--primary"
                      style={{ width: 'auto', padding: '0.75rem 1.5rem', display: 'inline-flex', alignItems: 'center', gap: '0.5rem' }}
                      onClick={() => setShowMenuEditor(true)}
                    >
                      {hasMenu ? (
                        <><Pencil size={18} />{t('dashboard.quick.editMenu')}</>
                      ) : (
                        <><Coffee size={18} />{t('dashboard.quick.createMenu')}</>
                      )}
                    </button>
                  </div>

                  <div className="menu-preview-card">
                    <div className="menu-preview-card__header">
                      <div className="menu-preview-card__title-wrap">
                        <span className="info-card__icon"><ClipboardList size={20} /></span>
                        <h2 className="info-card__title">{t('dashboard.menu.preview')}</h2>
                      </div>
                      <button
                        className="btn btn--primary btn--sm"
                        style={{ width: 'auto' }}
                        onClick={() => setShowMenuEditor(true)}
                      >
                        {hasMenu ? t('dashboard.menu.edit') : t('dashboard.quick.createMenu')}
                      </button>
                    </div>

                    <div className="menu-preview-card__body">
                      {loadingMenu ? (
                        <div className="loading-state" style={{ padding: '1.5rem' }}>
                          <div className="loading-spinner" />
                        </div>
                      ) : !hasMenu ? (
                        <div className="menu-empty-state">
                          <p>{t('dashboard.menu.empty')}</p>
                          <p style={{ fontSize: '0.8125rem', marginTop: '0.25rem' }}>
                            {t('dashboard.menu.emptyHint')}
                          </p>
                        </div>
                      ) : (
                        // Treść menu wpisał właściciel — nie jest tłumaczona przez panel
                        // (tłumaczenia menu dla gości robi osobny system na stronie kawiarni).
                        menuSections.map(sec => (
                          <div key={sec.id} className="menu-section-preview">
                            <div className="menu-section-preview__name" translate="no">{sec.name}</div>
                            {sec.items.map(item => (
                              <div
                                key={item.id}
                                className={`menu-item-preview${item.is_unavailable ? ' menu-item-preview--unavailable' : ''}`}
                              >
                                <div className="menu-item-preview__info">
                                  <div className="menu-item-preview__name">
                                    <span translate="no">{item.name}</span>
                                    {item.is_vege && (
                                      <span className="menu-badge menu-badge--vege">
                                        <Leaf size={11} /> {t('menu.badge.vege')}
                                      </span>
                                    )}
                                    {item.is_hot && (
                                      <span className="menu-badge menu-badge--hot">
                                        <Flame size={11} /> {t('menu.badge.hot')}
                                      </span>
                                    )}
                                    {item.is_unavailable && (
                                      <span className="menu-badge menu-badge--unavail">
                                        <Ban size={11} /> {t('menu.badge.unavailable')}
                                      </span>
                                    )}
                                  </div>
                                  {item.description && (
                                    <div className="menu-item-preview__desc" translate="no">{item.description}</div>
                                  )}
                                  {!!item.variants?.length && (
                                    <ul className="menu-item-preview__variants">
                                      {item.variants.map(v => (
                                        <li key={v.id}><span translate="no">{v.name}</span> <span>{money(v.price)}</span></li>
                                      ))}
                                    </ul>
                                  )}
                                  {!!item.allergens?.length && (
                                    <div className="menu-item-preview__desc">
                                      {t('menuEditor.allergens.short')}: {item.allergens.map(k => t(`allergen.${k}`)).join(', ')}
                                    </div>
                                  )}
                                </div>
                                <div className="menu-item-preview__price">
                                  {item.variants?.length
                                    ? t('menu.priceFrom', { price: money(item.price) })
                                    : money(item.price)}
                                </div>
                              </div>
                            ))}
                          </div>
                        ))
                      )}
                    </div>
                  </div>
                </div>
              )}

              {/* REZERWACJE */}
              {activeTab === 'reservations' && (
                <div className="dashboard-content">
                  <ReservationTab token={auth.token} cafeId={cafeId} />
                </div>
              )}

              {/* ZAMÓWIENIA */}
              {activeTab === 'orders' && (
                <div className="dashboard-content">
                  <OrdersTab token={auth.token} cafeId={cafeId} />
                </div>
              )}

              {/* LOJALNOŚĆ */}
              {activeTab === 'loyalty' && (
                <div className="dashboard-content">
                  <LoyaltyTab token={auth.token} />
                </div>
              )}

              {activeTab === 'news' && (
                <div className="dashboard-content">
                  <NewsTab token={auth.token} />
                </div>
              )}

              {/* OPINIE */}
              {activeTab === 'reviews' && (
                <div className="dashboard-content">
                  <ReviewsTab token={auth.token} cafeId={cafeId} />
                </div>
              )}

              {/* PROFIL */}
              {activeTab === 'profile' && (
                <div className="dashboard-content">
                  <ProfileTab token={auth.token} />
                </div>
              )}

              {/* STRONA WWW */}
              {activeTab === 'website' && (
                <div className="dashboard-content">
                  <WebsiteTab token={auth.token} cafeId={cafeId} cafeName={cafeName} />
                </div>
              )}

              {/* PŁATNOŚCI I PUBLIKACJA */}
              {activeTab === 'billing' && (
                <div className="dashboard-content">
                  <BillingTab token={auth.token} cafeId={cafeId} />
                </div>
              )}

              {/* KONTO */}
              {activeTab === 'account' && (
                <div className="dashboard-content">
                  <AccountTab
                    token={auth.token}
                    email={p?.email}
                    onDeleted={onLogout}
                    details={
                      <AccountDetails
                        token={auth.token}
                        profile={p}
                        cafeName={cafeName}
                        ownerName={ownerName}
                        cafeId={cafeId}
                        loading={loadingProfile}
                      />
                    }
                  />
                </div>
              )}
            </Suspense>
          </main>
        </div>
      </div>
    </NotificationsProvider>
  )
}
