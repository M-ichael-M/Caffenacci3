import { useCallback, useEffect, useState } from 'react'
import {
  ArrowRight, CalendarDays, Coffee, Compass, CreditCard, ExternalLink,
  Rocket, ShoppingCart, Star,
} from 'lucide-react'
import { API_URL, CUSTOMER_URL } from '../config'
import { ensurePreviewSession } from '../utils/previewToken'
import { useI18n } from '../i18n'
import { thumbUrl } from '../utils/imageUrl'
import { formatMoney } from '../utils/currency'
import { parseUtc, todayInTz } from '../utils/cafeTime'
import { useCafeSettings } from './CafeSettingsContext'
import { useNotifications } from './NotificationsProvider'
import type { TabId } from './Sidebar'

// ── Typy (podzbiór odpowiedzi API) ─────────────────────────────────────────

interface Summary { totals: { pageviews: number }; series: { day: string; visits: number }[] }
interface PublishStatus { is_published: boolean; can_publish: boolean; missing_reasons: string[]; slug: string | null }
interface ProfileLite { logo_url: string | null }
interface ReviewSummary { average_rating: number; count: number }
interface ReservationSettingsLite { mode: 'simple' | 'advanced' }
interface ReservationListLite { reservations: { id: string }[] }
type SubStatus = 'none' | 'active' | 'cancelling' | 'expired' | 'scheduled'
interface Subscription {
  kind: string | null
  status: SubStatus
  period_start: string | null
  period_end: string | null
  promo_code: string | null
  billing_currency: string
  price_minor: number
}

interface Props {
  token: string
  cafeId: string
  cafeName: string
  ownerName: string
  hasMenu: boolean
  onOpenTab: (tab: TabId) => void
}

const DAYS = 7

// ── Małe komponenty ────────────────────────────────────────────────────────

function Stars({ rating, size = '1rem' }: { rating: number; size?: string }) {
  return (
    <span style={{ fontSize: size, letterSpacing: '1px', color: 'var(--gold)', whiteSpace: 'nowrap' }} aria-hidden="true">
      {[1, 2, 3, 4, 5].map(i => <span key={i} style={{ opacity: i <= Math.round(rating) ? 1 : 0.25 }}>★</span>)}
    </span>
  )
}

function Sparkline({ data, label }: { data: number[]; label: string }) {
  const W = 300, H = 72, P = 4
  const max = Math.max(1, ...data)
  const x = (i: number) => P + (data.length <= 1 ? (W - 2 * P) / 2 : (i * (W - 2 * P)) / (data.length - 1))
  const y = (v: number) => H - P - (H - 2 * P) * (v / max)
  const line = data.map((v, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(v).toFixed(1)}`).join(' ')
  const area = `${line} L${x(data.length - 1).toFixed(1)},${H - P} L${x(0).toFixed(1)},${H - P} Z`
  return (
    <svg viewBox={`0 0 ${W} ${H}`} className="ov-spark" role="img" aria-label={label} preserveAspectRatio="none">
      <path d={area} className="an-chart__area" />
      <path d={line} className="an-chart__line" vectorEffect="non-scaling-stroke" />
    </svg>
  )
}

function Card({ icon, title, action, children }: {
  icon: React.ReactNode; title: string; action?: React.ReactNode; children: React.ReactNode
}) {
  return (
    <div className="info-card">
      <div className="info-card__header" style={{ justifyContent: 'space-between' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.625rem' }}>
          <span className="info-card__icon">{icon}</span>
          <h2 className="info-card__title">{title}</h2>
        </div>
        {action}
      </div>
      <div className="info-card__body">{children}</div>
    </div>
  )
}

const SUB_BADGE: Record<SubStatus, string> = {
  active: 'pf-badge--public', cancelling: 'pf-badge--warn', expired: 'pf-badge--private', none: 'pf-badge--private', scheduled: 'pf-badge--warn',
}

// ═════════════════════════════════════════════════════════════════════════════

export default function OverviewTab({ token, cafeId, cafeName, ownerName, hasMenu, onOpenTab }: Props) {
  const { t, tApi, locale } = useI18n()
  const { timeZone } = useCafeSettings()
  const { pendingOrders, pendingReservations } = useNotifications()

  const [loaded, setLoaded] = useState(false)
  const [logoUrl, setLogoUrl] = useState<string | null>(null)
  const [pub, setPub] = useState<PublishStatus | null>(null)
  const [stats, setStats] = useState<Summary | null>(null)
  const [reviews, setReviews] = useState<ReviewSummary | null>(null)
  const [sub, setSub] = useState<Subscription | null>(null)
  const [reservationMode, setReservationMode] = useState<ReservationSettingsLite['mode'] | null>(null)
  const [todayReservations, setTodayReservations] = useState(0)
  const [previewReady, setPreviewReady] = useState(false)

  const load = useCallback(() => {
    let active = true
    const controller = new AbortController()
    const timeout = window.setTimeout(() => controller.abort(), 15000)
    const read = async <T,>(path: string, apply: (data: T) => void) => {
      try {
        const res = await fetch(`${API_URL}${path}`, {
          headers: { Authorization: `Bearer ${token}` }, signal: controller.signal,
        })
        if (res.ok) {
          const data = await res.json() as T
          if (active) apply(data)
        }
      } catch { /* Pozostałe karty mogą działać niezależnie. */ }
    }
    const tasks = [
      read<ProfileLite>('/profile', p => setLogoUrl(p.logo_url ?? null)),
      read<PublishStatus>('/site/publish-status', s => {
        setPub(s)
        if (!(s.is_published && s.slug)) {
          void ensurePreviewSession(token).then(ok => { if (active) setPreviewReady(ok) })
        } else setPreviewReady(false)
      }),
      read<Summary>(`/analytics/summary?days=${DAYS}`, setStats),
      read<ReviewSummary>('/reviews/summary', setReviews),
      read<Subscription>('/billing/status', setSub),
      read<ReservationSettingsLite>('/reservations/settings', r => setReservationMode(r.mode)),
      read<ReservationListLite>(`/reservations?date=${todayInTz(timeZone)}&status=pending&status=confirmed&limit=500`, r => {
        setTodayReservations(r.reservations?.length ?? 0)
      }),
    ]
    setLoaded(true)
    void Promise.allSettled(tasks).then(() => window.clearTimeout(timeout))
    return () => { active = false; controller.abort(); window.clearTimeout(timeout) }
  }, [timeZone, token])

  useEffect(() => load(), [load])
  useEffect(() => {
    let cancel: (() => void) | undefined
    const refresh = () => { cancel?.(); cancel = load() }
    window.addEventListener('caffenacci:profile-saved', refresh)
    return () => { cancel?.(); window.removeEventListener('caffenacci:profile-saved', refresh) }
  }, [load])

  const greeting = (() => {
    const h = new Date().getHours()
    if (h < 5) return t('dashboard.greeting.night')
    if (h < 12) return t('dashboard.greeting.morning')
    if (h < 18) return t('dashboard.greeting.afternoon')
    return t('dashboard.greeting.evening')
  })()

  const live = !!pub?.is_published && !!pub.slug
  const siteUrl = live
    ? `${CUSTOMER_URL}/kawiarnia/${pub!.slug}`
    : previewReady
      ? `${CUSTOMER_URL}/preview/${cafeId}`
      : null

  const fmtDate = (s: string | null) => s
    ? parseUtc(s).toLocaleDateString(locale, { day: 'numeric', month: 'long', year: 'numeric', timeZone })
    : '—'

  const subLine = (() => {
    if (!sub) return ''
    const date = fmtDate(sub.period_end)
    if (sub.status === 'scheduled') return t('billing.scheduledNotice', { date: fmtDate(sub.period_start) })
    if (sub.status === 'active') return t(sub.kind === 'promo' ? 'overview.sub.promoEnds' : 'overview.sub.renews', { date })
    if (sub.status === 'cancelling') return t('overview.sub.cancelling', { date })
    if (sub.status === 'expired') return t('overview.sub.expired', { date })
    return t('overview.sub.none')
  })()

  return (
    <div className="dashboard-content">

      {/* ── Hero ───────────────────────────────────────────────────────── */}
      <div className="welcome-banner">
        <div className="welcome-banner__text">
          <h1 className="welcome-banner__title">
            {greeting}, <span translate="no">{ownerName.split(' ')[0]}</span>
          </h1>
          <p className="welcome-banner__sub">{t('dashboard.welcomeSub', { cafe: cafeName })}</p>

          {/* Stała wysokość + placeholder: etykieta przycisku zależy od statusu publikacji */}
          <div className="ov-hero__actions">
            {loaded ? (
              <>
                {siteUrl && (
                  <a href={siteUrl} target="_blank" rel="noreferrer" className="ov-btn ov-btn--gold">
                    {live ? t('overview.visitSite') : t('overview.previewSite')} <ExternalLink size={15} />
                  </a>
                )}
                {pub && (
                  <button type="button" className="ov-pill" onClick={() => onOpenTab('billing')}>
                    <span className={`ov-pill__dot${pub.is_published ? ' ov-pill__dot--on' : ''}`} aria-hidden="true" />
                    {pub.is_published ? t('overview.status.published') : t('overview.status.unpublished')}
                  </button>
                )}
              </>
            ) : (
              <span className="ov-skel-btn" aria-hidden="true" />
            )}
          </div>
        </div>

        {logoUrl ? (
          <img src={thumbUrl(logoUrl, 256)} alt={cafeName} width={96} height={96} className="ov-hero__logo" />
        ) : (
          <div className="ov-hero__logo ov-hero__logo--fallback" aria-hidden="true">{loaded && <Coffee size={36} />}</div>
        )}
      </div>

      {/* Reszta ekranu pojawia się dopiero po załadowaniu danych — nic nie przesuwa się w dół */}
      {!loaded ? (
        <div className="ov-skeleton" aria-hidden="true" />
      ) : (
        <>
          {/* ── Publikacja ─────────────────────────────────────────────── */}
          {pub && !pub.is_published && (
            <div className="ov-callout" role="note">
              <span className="ov-callout__icon"><Rocket size={20} /></span>
              <div style={{ flex: 1, minWidth: 0 }}>
                <div className="ov-callout__title">{t('overview.publish.title')}</div>
                {pub.missing_reasons.length > 0 && (
                  <ul className="ov-callout__list">
                    {pub.missing_reasons.map((r, i) => <li key={i}>{tApi(r)}</li>)}
                  </ul>
                )}
                {!hasMenu && <p className="ov-callout__list">{t('overview.hint.menu')}</p>}
              </div>
              <button type="button" className="btn btn--outline-dark btn--sm" style={{ width: 'auto' }} onClick={() => onOpenTab('billing')}>
                {t('overview.publish.cta')}
              </button>
            </div>
          )}

          {/* ── Wymaga uwagi ── */}
          <div className="ov-attn">
            <button type="button" className={`ov-tile${pendingOrders > 0 ? ' ov-tile--alert' : ''}`} onClick={() => onOpenTab('orders')}>
              <span className="ov-tile__icon"><ShoppingCart size={22} /></span>
              <span className="ov-tile__text">
                {pendingOrders > 0 ? t('overview.orders.pending', { count: pendingOrders }) : t('overview.orders.none')}
              </span>
              <ArrowRight size={16} aria-hidden="true" />
            </button>
            <button type="button" className={`ov-tile${pendingReservations > 0 ? ' ov-tile--alert' : ''}`} onClick={() => onOpenTab('reservations')}>
              <span className="ov-tile__icon"><CalendarDays size={22} /></span>
              <span className="ov-tile__text">
                {reservationMode === 'advanced'
                  ? t('overview.reservations.today', { count: todayReservations })
                  : <>{t('overview.reservations.today', { count: todayReservations })}, {pendingReservations > 0
                      ? t('overview.reservations.pending', { count: pendingReservations })
                      : t('overview.reservations.none')}</>}
              </span>
              <ArrowRight size={16} aria-hidden="true" />
            </button>
          </div>

          {/* ── Wykres, opinie, subskrypcja ────────────────────────────── */}
          <div className="ov-grid">
            <Card
              icon={<Compass size={18} />}
              title={t('overview.traffic.title')}
              action={<button type="button" className="link-btn" onClick={() => onOpenTab('analytics')}>{t('overview.stats.more')}</button>}
            >
              {stats && stats.totals.pageviews > 0 ? (
                <>
                  <Sparkline data={stats.series.map(d => d.visits)} label={t('analytics.trend.chartAria')} />
                  <p className="an-note">{t('overview.stats.title')}</p>
                </>
              ) : (
                <p className="an-empty">{t('analytics.trend.empty')}</p>
              )}
            </Card>

            <Card
              icon={<Star size={18} />}
              title={t('dashboard.card.reviews')}
              action={<button type="button" className="link-btn" onClick={() => onOpenTab('reviews')}>{t('dashboard.reviews.seeAll')}</button>}
            >
              {reviews && reviews.count > 0 ? (
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.875rem' }}>
                  <div style={{ fontFamily: "'Playfair Display', serif", fontSize: '2.25rem', fontWeight: 600, color: 'var(--text-dark)', lineHeight: 1 }}>
                    {reviews.average_rating.toLocaleString(locale, { minimumFractionDigits: 1, maximumFractionDigits: 1 })}
                  </div>
                  <div>
                    <Stars rating={reviews.average_rating} size="1.125rem" />
                    <div style={{ fontSize: '0.8125rem', color: 'var(--text-muted)' }}>
                      {t('dashboard.reviews.count', { count: reviews.count })}
                    </div>
                  </div>
                </div>
              ) : (
                <p style={{ fontSize: '0.9rem', color: 'var(--text-muted)' }}>{t('dashboard.reviews.none')}</p>
              )}
            </Card>

            <Card
              icon={<CreditCard size={18} />}
              title={t('billing.sub.title')}
              action={sub && <span className={`pf-badge ${SUB_BADGE[sub.status]}`}>{t(`billing.badge.${sub.status}`)}</span>}
            >
              {sub ? (
                <>
                  {sub.status !== 'none' && (
                    <div style={{ fontSize: '0.9375rem', fontWeight: 600, color: 'var(--text-dark)' }}>
                      {sub.kind === 'promo'
                        ? sub.promo_code ? <>{t('billing.label.promoCode')}: <span translate="no">{sub.promo_code}</span></> : t('billing.kind.trial')
                        : <>{t('billing.kind.monthly')} · {t('billing.price.perMonth', { price: formatMoney(sub.price_minor / 100, locale, sub.billing_currency) })}</>}
                    </div>
                  )}
                  <p style={{ fontSize: '0.8125rem', color: 'var(--text-muted)', lineHeight: 1.55 }}>{subLine}</p>
                  <div>
                    <button type="button" className="btn btn--outline-dark btn--sm" style={{ width: 'auto' }} onClick={() => onOpenTab('billing')}>
                      {t('overview.sub.manage')}
                    </button>
                  </div>
                </>
              ) : (
                <p className="an-empty">—</p>
              )}
            </Card>
          </div>

        </>
      )}
    </div>
  )
}
