import {
  Home, BarChart3, ClipboardList, ShoppingCart, CalendarDays, Gift, Star,
  Newspaper, Settings, Globe, CreditCard, X, LogOut, Bell, BellOff, UserCog,
} from 'lucide-react'
import { useState } from 'react'
import logoTransparent from '../assets/logo/logo_transparent.png'
import LanguageSwitcher from './LanguageSwitcher'
import { useI18n } from '../i18n'
import { useNotifications } from './NotificationsProvider'
import { useDialog } from '../hooks/useDialogs'

export type TabId =
  | 'overview' | 'analytics' | 'menu' | 'orders' | 'reservations'
  | 'loyalty'  | 'reviews' | 'news' | 'profile' | 'website' | 'billing' | 'account'

type TabIcon = React.ComponentType<{ size?: number; strokeWidth?: number }>

const TABS: { id: TabId; icon: TabIcon }[] = [
  { id: 'overview',     icon: Home },
  { id: 'analytics',    icon: BarChart3 },
  { id: 'menu',         icon: ClipboardList },
  { id: 'orders',       icon: ShoppingCart },
  { id: 'reservations', icon: CalendarDays },
  { id: 'loyalty',      icon: Gift },
  { id: 'reviews',      icon: Star },
  { id: 'news',         icon: Newspaper },
  { id: 'profile',      icon: Settings },
  { id: 'website',      icon: Globe },
  { id: 'billing',      icon: CreditCard },
  { id: 'account',      icon: UserCog },
]

function initials(name: string): string {
  return name
    .split(' ')
    .filter(Boolean)
    .slice(0, 2)
    .map(w => w[0]?.toUpperCase())
    .join('') || '?'
}

interface Props {
  activeTab: TabId
  onSelectTab: (t: TabId) => void
  cafeName: string
  ownerName: string
  onLogout: () => void
}

// ── Desktop ────────────────────────────────────────────────────────────

function NavList({ activeTab, onSelectTab }: { activeTab: TabId; onSelectTab: (t: TabId) => void }) {
  const { t } = useI18n()
  const { pendingOrders, pendingReservations } = useNotifications()
  const badge: Partial<Record<TabId, number>> = { orders: pendingOrders, reservations: pendingReservations }
  return (
    <nav className="sidebar__nav">
      {TABS.map(tab => (
        <button
          key={tab.id}
          type="button"
          className={`sidebar__link${activeTab === tab.id ? ' sidebar__link--active' : ''}`}
          onClick={() => onSelectTab(tab.id)}
        >
          <span className="sidebar__link-icon">
            <tab.icon size={18} strokeWidth={1.8} />
          </span>
          <span>{t(`sidebar.tab.${tab.id}`)}</span>
          {!!badge[tab.id] && <span className="sidebar__badge">{badge[tab.id]}</span>}
        </button>
      ))}
    </nav>
  )
}

// ── Mobile: pływający przycisk + panel zakładek ────────────────────────

function MobileNav({ activeTab, onSelectTab, cafeName, ownerName, onLogout }: Props) {
  const { t } = useI18n()
  const { pendingOrders, pendingReservations, soundOn, setSoundOn } = useNotifications()
  const [open, setOpen] = useState(false)
  const close = () => setOpen(false)
  const dlg = useDialog<HTMLDivElement>(close, open)

  const badge: Partial<Record<TabId, number>> = { orders: pendingOrders, reservations: pendingReservations }
  const pending = pendingOrders + pendingReservations
  const CurrentIcon = TABS.find(x => x.id === activeTab)?.icon ?? Home

  const select = (tab: TabId) => {
    onSelectTab(tab)
    close()
    window.scrollTo({ top: 0 })
  }

  return (
    <div className="mnav">
      {open && <div className="mnav__backdrop" onClick={close} />}

      {open && (
        <div className="mnav__sheet" {...dlg.props} aria-label={t('sidebar.openMenu')}>
          <div className="mnav__head">
            <img src={logoTransparent} alt="" className="mnav__logo" />
            <div style={{ minWidth: 0 }}>
              <div className="mnav__wordmark" translate="no">Caffenacci</div>
              <div className="mnav__cafe" translate="no">{cafeName}</div>
            </div>
          </div>

          <nav className="mnav__grid">
            {TABS.map(tab => (
              <button
                key={tab.id}
                type="button"
                className={`mnav__item${activeTab === tab.id ? ' mnav__item--active' : ''}`}
                aria-current={activeTab === tab.id ? 'page' : undefined}
                onClick={() => select(tab.id)}
              >
                <tab.icon size={18} strokeWidth={1.8} />
                <span>{t(`sidebar.tab.${tab.id}`)}</span>
                {!!badge[tab.id] && <span className="mnav__badge">{badge[tab.id]}</span>}
              </button>
            ))}
          </nav>

          <div className="mnav__foot">
            <div className="mnav__user">
              <div className="sidebar__avatar">{initials(ownerName)}</div>
              <span className="sidebar__username" translate="no">{ownerName}</span>
            </div>
            <div className="mnav__tools">
              <LanguageSwitcher variant="dark" />
              <button type="button" className="sidebar__sound" onClick={() => setSoundOn(!soundOn)}
                aria-pressed={soundOn} title={t(soundOn ? 'notif.soundOn' : 'notif.soundOff')}
                aria-label={t(soundOn ? 'notif.soundOn' : 'notif.soundOff')}>
                {soundOn ? <Bell size={16} /> : <BellOff size={16} />}
              </button>
              <button type="button" className="sidebar__logout" onClick={onLogout}
                title={t('sidebar.logout')} aria-label={t('sidebar.logout')}>
                <LogOut size={16} strokeWidth={2} />
              </button>
            </div>
          </div>
        </div>
      )}

      <button
        type="button"
        className={`mnav__fab${open ? ' mnav__fab--open' : ''}`}
        onClick={() => setOpen(v => !v)}
        aria-expanded={open}
        aria-label={t(open ? 'sidebar.closeMenu' : 'sidebar.openMenu')}
      >
        {open ? <X size={22} /> : <CurrentIcon size={22} strokeWidth={1.8} />}
        {!open && pending > 0 && <span className="mnav__fab-badge">{pending > 9 ? '9+' : pending}</span>}
      </button>
    </div>
  )
}

// ── Eksport ────────────────────────────────────────────────────────────

export default function Sidebar(props: Props) {
  const { t } = useI18n()
  const { soundOn, setSoundOn } = useNotifications()
  const { activeTab, onSelectTab, cafeName, ownerName, onLogout } = props

  return (
    <>
      <aside className="sidebar">
        <div className="sidebar__brand">
          <img src={logoTransparent} alt="Caffenacci" className="sidebar__logo" />
          <div style={{ minWidth: 0 }}>
            <div className="sidebar__wordmark" translate="no">Caffenacci</div>
            <div className="sidebar__cafename" translate="no">{cafeName}</div>
          </div>
        </div>

        <NavList activeTab={activeTab} onSelectTab={onSelectTab} />

        <div className="sidebar__lang">
          <LanguageSwitcher variant="dark" />
          <button type="button" className="sidebar__sound" onClick={() => setSoundOn(!soundOn)}
            aria-pressed={soundOn} title={t(soundOn ? 'notif.soundOn' : 'notif.soundOff')}
            aria-label={t(soundOn ? 'notif.soundOn' : 'notif.soundOff')}>
            {soundOn ? <Bell size={16} /> : <BellOff size={16} />}
          </button>
        </div>

        <div className="sidebar__footer">
          <div className="sidebar__user">
            <div className="sidebar__avatar">{initials(ownerName)}</div>
            <span className="sidebar__username" translate="no">{ownerName}</span>
          </div>
          <button type="button" className="sidebar__logout" onClick={onLogout}
            title={t('sidebar.logout')} aria-label={t('sidebar.logout')}>
            <LogOut size={16} strokeWidth={2} />
          </button>
        </div>
      </aside>

      <MobileNav {...props} />
    </>
  )
}
