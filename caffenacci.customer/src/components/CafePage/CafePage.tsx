import { useState, useEffect, useCallback, useRef, lazy, Suspense, useMemo } from 'react'
import type { CSSProperties } from 'react'
import { loadClientAuth, saveClientAuth, clearClientAuth } from '../../authStorage'
import { SESSION_EXPIRED_EVENT } from '../../sessionGuard'
import { trackPageview, trackEvent } from '../../analytics'
import type { ClientAuthState } from '../../authStorage'
import { getPaletteVars } from './palettes'
import MenuOrdering from './MenuOrdering'
import ReservationWidget from './ReservationWidget'
import ReviewsWidget from './ReviewsWidget'
import Gallery from './Gallery'
import './cafePage.css'
import NewsWidget from './NewsWidget'
import { CoffeeIcon, PhoneIcon, MailIcon } from './icons'
import { Eye, ExternalLink } from 'lucide-react'
import { BADGE_CATALOG } from '../../badges'
import InfoTooltip from './InfoTooltip'
import { API_URL } from '../../config'
import { syncCafeSlugInUrl, setCafeLangInUrl } from '../../utils/slugUrl'
import { homePath, langFromCafePath } from '../../utils/sitePaths'
import LazyLocationMap from './LazyLocationMap'
import LazyOnVisible from '../LazyOnVisible'
import SeoHandoff from '../SeoHandoff'
import ResponsiveImage, { IMAGE_WIDTHS } from '../ResponsiveImage'
import { CafeI18nProvider, normalizeI18n, useI18n, type CafeI18nData } from '../../i18n/I18nProvider'
import { localizeSite } from '../../i18n/localizeSite'
import { exceptionSentence } from '../../i18n/hours'
import { weekdayName } from '../../i18n/localeFormat'
import LanguageSwitcher from './LanguageSwitcher'
import type { TFunction } from '../../i18n/system'
import { nowInTz, todayInTz, addDays, dowOf, fromMinutes, hoursOn, sessionsFor, offsetLabel, differsFromBrowser } from '../../utils/cafeTime'
import { useCafeHead } from '../../seo/useCafeHead'
import { useThemeStyles } from './themeStyles'

const LoyaltyWidget = lazy(() => import('./LoyaltyWidget'))
const AuthModal     = lazy(() => import('./AuthModal'))
const prefetchAuthModal = () => { void import('./AuthModal') }

// ── Typy (odpowiadają backendowemu PublicSiteOut) ───────────────────────────
interface WeeklyHours { day_of_week: number; open_time: string | null; close_time: string | null }
interface HourException { date: string; is_closed: boolean; open_time: string | null; close_time: string | null }
interface SocialLink { platform: string; url: string; label: string | null }
interface Employee { full_name: string; role: string; bio: string | null }
interface MenuItem {
  id: string; name: string; description: string | null; price: number
  is_vege: boolean; is_hot: boolean; is_unavailable: boolean
  allergens?: string[]
}
interface MenuSection { id: string; name: string; items: MenuItem[] }
interface ReviewItem { id: string; nick: string; rating: number; comment: string | null; created_at: string }
interface GalleryImageItem { url: string; width?: number | null; height?: number | null }
interface NewsPostItem {
  id: string
  title: string
  content: string
  image_url: string | null
  image_width?: number | null
  image_height?: number | null
  created_at: string
}
interface BadgeItem { key: string; featured: boolean }

// Szablon strony — musi odpowiadać ALLOWED_TEMPLATES w backend/app/schemas/site.py
type SiteTemplate =
  | 'classic'
  | 'modern'
  | 'magic'
  | 'usa80s'
  | 'expressive'
  | 'premium'
  | 'industrial'
  | 'glass'
  | 'futuristic'
  | 'tiles'

interface PublicSiteData {
  cafe_id: string
  slug?: string | null
  city_slug?: string
  cafe_name: string
  template: SiteTemplate
  palette: string
  custom_palette: Record<string, string> | null
  country: string; city: string; street: string; building_number: string; postal_code?: string | null
  contact_email: string | null
  contact_phone: string | null
  description: string | null
  translation?: { language: string; version: number | null; texts: Record<string, string> } | null
  logo_url: string | null
  price_range?: string | null
  serves_cuisine?: string[] | null
  payment_methods?: string[] | null
  latitude: number | null
  longitude: number | null
  location_show_map: boolean
  location_show_gmaps_link: boolean
  weekly_hours: WeeklyHours[]
  hour_exceptions: HourException[]
  social_links: SocialLink[]
  employees: Employee[]
  menu_sections: MenuSection[]
  orders_enabled: boolean
  reservations_enabled: boolean
  reservations_mode: string
  reviews_average: number
  reviews_count: number
  reviews: ReviewItem[]
  loyalty_enabled: boolean
  loyalty_mode: string
  loyalty_stamps_max: number
  loyalty_stamps_earn_desc: string | null
  loyalty_stamps_reward_desc: string | null
  loyalty_points_per_amount: number
  loyalty_points_amount_unit: number
  loyalty_rewards: { id: string; name: string; cost_points: number }[]
  gallery_images: GalleryImageItem[]
  news_enabled: boolean
  news_posts: NewsPostItem[]
  badges: BadgeItem[]
  i18n?: Partial<CafeI18nData> | null
}

declare global {
  interface Window { __SITE_DATA__?: PublicSiteData }
}

// Dane wstrzyknięte przez backend (/kawiarnia/{slug}). Tylko odczyt - usuwamy w efekcie.
function readSeedData(identifier: string, mode: 'public' | 'preview'): PublicSiteData | null {
  if (mode !== 'public') return null
  const seed = window.__SITE_DATA__
  if (!seed) return null
  return seed.slug === identifier || seed.cafe_id === identifier ? seed : null
}

interface Props {
  identifier: string        // slug (mode='public') lub cafe_id (mode='preview')
  mode?: 'public' | 'preview'
  previewToken?: string
}

function computeTodayStatus(data: PublicSiteData, t: TFunction, tz: string) {
  const { date, minutes } = nowInTz(tz)
  const hours = hoursOn(data.weekly_hours, data.hour_exceptions)
  const active = sessionsFor(date, hours).find(([a, b]) => a <= minutes && minutes < b)
  if (active) return { open: true, label: t('status.open_until', { time: fromMinutes(active[1]) }) }
  const today = hours(date)
  if (!today.open || !today.close) return { open: false, label: t('status.closed_today') }
  return { open: false, label: t('status.closed_hours', { open: today.open, close: today.close }) }
}

// ── Pływający przycisk powrotu ─────────────────────────────────────
function HomeFab() {
  const { t, language } = useI18n()
  return (
    <a
      className="cp-home-fab"
      href={homePath(language.code)}
      title={t('page.back_home_title')}
    >
      <span className="cp-home-fab__icon" aria-hidden="true"><CoffeeIcon size={16} /></span>
      <span className="cp-home-fab__label">Caffenacci</span>
    </a>
  )
}

function BadgeDisplay({ item }: { item: BadgeItem }) {
  const { t } = useI18n()
  const def = BADGE_CATALOG.find(b => b.key === item.key)
  if (!def) return null
  const Icon = def.icon
  const label = t.has(`badge.${item.key}`) ? t(`badge.${item.key}`) : def.label
  const info = t.has(`badge.${item.key}.info`) ? t(`badge.${item.key}.info`) : def.info
  return (
    <span className={`cp-badge-chip${item.featured ? ' cp-badge-chip--featured' : ''}`}>
      <Icon size={14} />
      {label}
      {info && <InfoTooltip text={info} />}
    </span>
  )
}


function MagicDecoration({ hero = false }: { hero?: boolean }) {
  // Seeded positions keep the night sky stable across renders.
  let seed = 173
  const random = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646 }
  const stars = Array.from({ length: 115 }, (_, i) => {
    const x = random() * 1440, y = random() * 900, r = 0.6 + random() * 1.7
    return <g key={i} opacity={0.25 + random() * 0.65}>
      <circle cx={x} cy={y} r={r} fill="currentColor" />
      {i % 13 === 0 && <path d={`M ${x-6} ${y} Q ${x} ${y-1} ${x} ${y-8} Q ${x+1} ${y} ${x+6} ${y} Q ${x} ${y+1} ${x} ${y+8} Q ${x-1} ${y} ${x-6} ${y}Z`} fill="currentColor" />}
    </g>
  })
  return <svg className={hero ? 'cp-magic-sky cp-magic-sky--hero' : 'cp-magic-sky'} viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{stars}</svg>
}

function MagicWand() {
  return <svg className="cp-magic-wand" viewBox="0 0 220 140" aria-hidden="true">
    <defs>
      <linearGradient id="wand-wood" x1="0" x2="0" y1="0" y2="1"><stop stopColor="#b9844d"/><stop offset=".48" stopColor="#694224"/><stop offset="1" stopColor="#2b170f"/></linearGradient>
      <radialGradient id="wand-light"><stop stopColor="#fff8d8"/><stop offset=".25" stopColor="#f8cc77" stopOpacity=".9"/><stop offset="1" stopColor="#e9a94c" stopOpacity="0"/></radialGradient>
    </defs>
    <g transform="translate(-5 22)"><circle cx="163" cy="31" r="31" fill="url(#wand-light)"/></g>
    <g transform="rotate(-25 100 80)">
      <path d="M22 76 Q40 70 61 74 L164 78 L164 81 L60 83 Q39 89 22 85Z" fill="url(#wand-wood)" stroke="#d3a66c" strokeWidth="1"/>
      <path d="M30 74l7 12m3-14 8 13m3-13 8 11m4-10 5 9" stroke="#d3a66c" strokeWidth="2"/>
      <path d="M73 77q20 4 41 1t35 1" fill="none" stroke="#e0b376" strokeOpacity=".65"/>
    </g>
    <g transform="translate(-5 22)"><path d="M163 15l2 12 12 4-12 3-2 12-3-12-11-3 11-4z" fill="#fff3c2"/>
    <path d="M183 19l3 5 5 2-5 2-3 5-2-5-5-2 5-2z M145 10l2 4 4 2-4 1-2 4-1-4-4-1 4-2z" fill="#f3cf86"/></g>
  </svg>
}

export default function CafePage({ identifier, mode = 'public', previewToken }: Props) {
  const { t } = useI18n()
  const isPreview = mode === 'preview'
  const [seed] = useState(() => readSeedData(identifier, mode))
  const seededFor = useRef<string | null>(seed ? identifier : null)
  const [data, setData] = useState<PublicSiteData | null>(seed)
  const [loading, setLoading] = useState(seed === null)
  const [notFound, setNotFound] = useState(false)
  // W trybie podglądu nigdy nie ma sensu wczytywać zapisanej sesji klienta —
  // podgląd ma pokazywać stronę tak, jak widzi ją niezalogowany gość.
  const [auth, setAuth] = useState<ClientAuthState | null>(() => (isPreview ? null : loadClientAuth()))
  const [authModal, setAuthModal] = useState<null | 'login' | 'register'>(null)
  const [pendingAction, setPendingAction] = useState<(() => void) | null>(null)

  useEffect(() => {
    const onExpired = () => setAuth(null)
    window.addEventListener(SESSION_EXPIRED_EVENT, onExpired)
    return () => window.removeEventListener(SESSION_EXPIRED_EVENT, onExpired)
  }, [])

  const sparkLayerRef = useRef<HTMLDivElement>(null)

  const fetchSite = useCallback(async () => {
    setLoading(true)
    try {
      const url = mode === 'preview'
        ? `${API_URL}/site/preview/${identifier}?token=${encodeURIComponent(previewToken ?? '')}`
        : `${API_URL}/site/public/by-slug/${identifier}`
      const res = await fetch(url)
      if (!res.ok) { setNotFound(true); return }
      setData(await res.json())
    } catch {
      setNotFound(true)
    } finally {
      setLoading(false)
    }
  }, [identifier, mode, previewToken])

  const fetchTranslations = useCallback(async (lang: string) => {
    const l = encodeURIComponent(lang)
    const url = mode === 'preview'
      ? `${API_URL}/site/preview/${identifier}/translations/${l}?token=${encodeURIComponent(previewToken ?? '')}`
      : `${API_URL}/site/public/by-slug/${identifier}/translations/${l}`
    const res = await fetch(url)
    if (!res.ok) throw new Error(String(res.status))          // 404 → cichy powrót do primary
    return (await res.json()).texts as Record<string, string>
  }, [identifier, mode, previewToken])

  useEffect(() => {
    if (mode === 'public' && seededFor.current === identifier) {
      delete window.__SITE_DATA__   // dane zużyte; kolejne wejście pobierze świeże z API
      return
    }
    fetchSite()
  }, [fetchSite, identifier, mode])
  
  useEffect(() => {
    if (mode === 'public') {
      syncCafeSlugInUrl(data?.slug)
    }
  }, [mode, data?.slug])

  // Podgląd właściciela nigdy nie trafia do indeksu
  useEffect(() => {
    if (!isPreview) return
    const meta = document.createElement('meta')
    meta.name = 'robots'
    meta.content = 'noindex, nofollow'
    document.head.appendChild(meta)
    return () => { meta.remove() }
  }, [isPreview])
  
  // Iskry – tylko motyw magic
  useEffect(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
    if (data?.template !== 'magic') return
    const layer = sparkLayerRef.current
    if (!layer) return

    function spawnSparks(e: MouseEvent) {
      const count = 6 + Math.floor(Math.random() * 5)
      for (let i = 0; i < count; i++) {
        const spark = document.createElement('span')
        spark.className = 'cp-spark'
        const angle = Math.random() * Math.PI * 2
        const dist = 35 + Math.random() * 70
        spark.style.setProperty('--x', `${e.clientX}px`)
        spark.style.setProperty('--y', `${e.clientY}px`)
        spark.style.setProperty('--dx', `${Math.cos(angle) * dist}px`)
        spark.style.setProperty('--dy', `${Math.sin(angle) * dist}px`)
        spark.style.animationDelay = `${(Math.random() * 0.08).toFixed(2)}s`
        layer!.appendChild(spark)
        setTimeout(() => spark.remove(), 950)
      }
    }

    window.addEventListener('click', spawnSparks)
    return () => window.removeEventListener('click', spawnSparks)
  }, [data?.template])

  const themeReady = useThemeStyles(data?.template)

  // W trybie podglądu logowanie/rejestracja są całkowicie wyłączone — to ma
  // być wyłącznie podgląd wizualny, bez możliwości wykonania jakiejkolwiek
  // akcji wymagającej kontaktu z serwerem (zamówienia, rezerwacje, opinie).
  function requireLogin(action: () => void) {
    if (isPreview) return
    if (auth) { action(); return }
    setPendingAction(() => action)
    setAuthModal('login')
  }

  function handleLoginSuccess(d: { access_token: string; user_id: string; nick: string; full_name: string }) {
    const state: ClientAuthState = { token: d.access_token, user_id: d.user_id, nick: d.nick, full_name: d.full_name }
    saveClientAuth(state)
    setAuth(state)
    setAuthModal(null)
    if (pendingAction) {
      const action = pendingAction
      setPendingAction(null)
      setTimeout(action, 0)
    }
  }

  function handleLogout() {
    clearClientAuth()
    setAuth(null)
  }

  if (loading || (data && !themeReady)) {
    return (
      <div className="loading-state" style={{ minHeight: '100vh' }}>
        <div className="loading-spinner" />
      </div>
    )
  }

  if (notFound || !data) {
    return (
      <div className="loading-state" style={{ minHeight: '100vh' }}>
        <p>{t('page.not_found')}</p>
        {!isPreview && <HomeFab />}
      </div>
    )
  }

  return (
    <CafeI18nProvider
      i18n={normalizeI18n(data.i18n)} cafeKey={data.cafe_id} fetchTranslations={fetchTranslations}
      urlLang={isPreview ? null : langFromCafePath()}
      onLanguageChange={isPreview ? undefined : (code, isPrimary) => setCafeLangInUrl(isPrimary ? null : code)}
      initialTranslation={isPreview ? null : data.translation ?? null}
    >
      <CafeContent
        rawData={data}
        isPreview={isPreview}
        auth={auth}
        authModal={authModal}
        setAuthModal={setAuthModal}
        setPendingAction={setPendingAction}
        requireLogin={requireLogin}
        onLoginSuccess={handleLoginSuccess}
        onLogout={handleLogout}
        sparkLayerRef={sparkLayerRef}
      />
    </CafeI18nProvider>
  )
}

interface CafeContentProps {
  rawData: PublicSiteData
  isPreview: boolean
  auth: ClientAuthState | null
  authModal: null | 'login' | 'register'
  setAuthModal: (v: null | 'login' | 'register') => void
  setPendingAction: (v: (() => void) | null) => void
  requireLogin: (action: () => void) => void
  onLoginSuccess: (d: { access_token: string; user_id: string; nick: string; full_name: string }) => void
  onLogout: () => void
  sparkLayerRef: React.RefObject<HTMLDivElement | null>
}

function CafeContent({
  rawData,
  isPreview,
  auth,
  authModal,
  setAuthModal,
  setPendingAction,
  requireLogin,
  onLoginSuccess,
  onLogout,
  sparkLayerRef,
}: CafeContentProps) {
  const { t, tr, fmt, language } = useI18n()
  const data = useMemo(() => localizeSite(rawData, tr), [rawData, tr])

  // Analityka: tylko strona publiczna (nigdy podgląd właściciela)
  useEffect(() => {
    if (isPreview) return
    trackPageview(rawData.cafe_id)
  }, [isPreview, rawData.cafe_id])

  // Jeden delegowany listener: każdy element z data-track="nazwa[:wymiar]" liczy kliknięcie
  useEffect(() => {
    if (isPreview) return
    const onClick = (e: MouseEvent) => {
      const el = (e.target as Element | null)?.closest<HTMLElement>('[data-track]')
      if (!el?.dataset.track) return
      const [name, dim] = el.dataset.track.split(':')
      trackEvent(rawData.cafe_id, name, dim)
    }
    document.addEventListener('click', onClick)
    return () => document.removeEventListener('click', onClick)
  }, [isPreview, rawData.cafe_id])

  const paletteVars = (data.palette === 'custom' && data.custom_palette)
    ? (data.custom_palette as CSSProperties)
    : getPaletteVars(data.palette)
  const tz = fmt.timeZone
  const status = computeTodayStatus(data, t, tz)
  const todayIsoStr = todayInTz(tz)

  // ── Godziny otwarcia z wyjątkami ────────────────────────────────
  const weekStart = addDays(todayIsoStr, -dowOf(todayIsoStr))
  const weekEnd = addDays(weekStart, 6)
  const weekHourRows = data.weekly_hours
    .slice()
    .sort((a, b) => a.day_of_week - b.day_of_week)
    .map(h => {
      const date = addDays(weekStart, h.day_of_week)
      const exception = data.hour_exceptions.find(e => e.date === date) ?? null
      const open_time = exception ? (exception.is_closed ? null : exception.open_time) : h.open_time
      const close_time = exception ? (exception.is_closed ? null : exception.close_time) : h.close_time
      const is_closed = exception ? exception.is_closed : !(h.open_time && h.close_time)

      return { day_of_week: h.day_of_week, date, exception, open_time, close_time, is_closed }
    })

  const upcomingExceptions = data.hour_exceptions
    .filter(e => e.date > weekEnd)
    .sort((a, b) => a.date.localeCompare(b.date))

  // ── Flagi sekcji ───────────────────────────────────────────────
  const hasContact = !!(data.contact_email || data.contact_phone)
  const hasLocation = data.latitude !== null && data.longitude !== null
  const hasSocial = data.social_links.length > 0
  const hasTeam = data.employees.length > 0
  const hasGallery = data.gallery_images.length > 0
  const hasBadges = data.badges.length > 0
  const menuSections = data.menu_sections.filter(s => s.items.length > 0)
  const hasMenu = menuSections.length > 0

  const gmapsUrl = hasLocation ? `https://www.google.com/maps?q=${data.latitude},${data.longitude}` : null
  useCafeHead(data, !isPreview, language.code)

  return (
    <>
      <SeoHandoff />
      <div className={`cafe-page cafe-page--${data.template}`} style={{ ...paletteVars, ...(data.template === 'magic' ? {
        '--text-dark': '#f5e8d1', '--text-body': '#eee1cd', '--text-muted': '#c8b9cf',
        '--surface': '#2b2034', '--cream': '#241a2d', '--border': '#705d77',
      } : {}) } as CSSProperties}>
      {isPreview && (
        <div className="cp-preview-banner">
          <Eye size={15} />
          {t('preview.banner')}
        </div>
      )}
      {data.template === 'magic' && <MagicDecoration />}
      {/* Sticky nav */}
      <nav className="cp-nav">
        <div className="cp-nav__links">
        <button className="cp-nav__link" data-track="nav_click:menu" onClick={() => document.getElementById('cp-menu')?.scrollIntoView({ behavior: 'smooth' })}>{t('nav.menu')}</button>
        {data.reservations_enabled && (
          <button className="cp-nav__link" data-track="nav_click:reservations" onClick={() => document.getElementById('cp-reservations')?.scrollIntoView({ behavior: 'smooth' })}>{t('nav.reservations')}</button>
        )}
        {data.loyalty_enabled && (
          <button className="cp-nav__link" data-track="nav_click:loyalty" onClick={() => document.getElementById('cp-loyalty')?.scrollIntoView({ behavior: 'smooth' })}>{t('nav.loyalty')}</button>
        )}
        {hasGallery && (
          <button className="cp-nav__link" data-track="nav_click:gallery" onClick={() => document.getElementById('cp-gallery')?.scrollIntoView({ behavior: 'smooth' })}>
            {t('nav.gallery')}
          </button>
        )}
        {hasBadges && (
          <button className="cp-nav__link" data-track="nav_click:amenities" onClick={() => document.getElementById('cp-amenities')?.scrollIntoView({ behavior: 'smooth' })}>
            {t('nav.amenities')}
          </button>
        )}
        {(hasContact || hasLocation) && (
          <button className="cp-nav__link" data-track="nav_click:contact" onClick={() => document.getElementById('cp-info')?.scrollIntoView({ behavior: 'smooth' })}>{t('nav.contact')}</button>
        )}
        <button className="cp-nav__link" data-track="nav_click:reviews" onClick={() => document.getElementById('cp-reviews')?.scrollIntoView({ behavior: 'smooth' })}>{t('nav.reviews')}</button>
        </div>
        <div className="cp-nav__spacer" style={{ flex: 1 }} />
        <LanguageSwitcher />
        <div className="cp-account" onPointerEnter={prefetchAuthModal} onFocusCapture={prefetchAuthModal}>
          {isPreview ? (
            // Podgląd jest wyłącznie wizualny — brak logowania/rejestracji/konta.
            <span style={{
              display: 'inline-flex', alignItems: 'center', gap: '0.4rem',
              fontSize: '0.8125rem', color: 'var(--text-muted)',
              border: '1px solid var(--border)', borderRadius: 100, padding: '0.3rem 0.75rem',
            }}>
              <Eye size={14} /> {t('nav.preview')}
            </span>
          ) : auth ? (
            <>
              <a className="btn btn--outline-dark btn--sm" href={`${homePath(language.code)}?konto=1`}>{t('nav.profile')}</a>
              <button className="btn btn--outline-dark btn--sm cp-account__logout" onClick={onLogout}>{t('nav.logout')}</button>
            </>
          ) : (
            <>
              <button className="btn btn--outline-dark btn--sm" data-track="login_open" onClick={() => setAuthModal('login')}>{t('nav.login')}</button>
              <button className="btn btn--primary btn--sm" data-track="register_open" style={{ width: 'auto', marginTop: 0 }} onClick={() => setAuthModal('register')}>{t('nav.register')}</button>
            </>
          )}
        </div>
      </nav>

      {/* Hero */}
      <header className="cp-hero">
        {data.template === 'magic' && <><MagicDecoration hero /><MagicWand /></>}
        {data.logo_url ? (
          <ResponsiveImage
            className="cp-hero__logo"
            src={data.logo_url}
            alt={data.cafe_name}
            widths={IMAGE_WIDTHS.logo}
            sizes="112px"
            priority
          />
        ) : (
          <div className="cp-hero__logo"><CoffeeIcon size={40} /></div>
        )}
        <div>
          <h1 className="cp-hero__name">{data.cafe_name}</h1>
          <p className="cp-hero__address">{[`${data.street} ${data.building_number}`, [data.postal_code, data.city].filter(Boolean).join(' ')].filter(Boolean).join(', ')}</p>
          <span className={`cp-hero__status cp-hero__status--${status.open ? 'open' : 'closed'}`}>{status.label}</span>
          {differsFromBrowser(tz) && <span className="cp-hero__tz">{t('time.cafe_local', { offset: offsetLabel(tz) })}</span>}
        </div>
      </header>

      <main className="cp-main">
        {/* Opis */}
        {data.description && (
          <section>
            <p style={{ fontSize: '1rem', lineHeight: 1.7, color: 'var(--text-body)', maxWidth: '70ch' }}>{data.description}</p>
          </section>
        )}

        {data.news_enabled && data.news_posts.length > 0 && (
          <section id="cp-news">
            <h2 className="cp-section__title">{t('section.news')}</h2>
            <NewsWidget posts={data.news_posts} />
          </section>
        )}

        {/* Menu */}
        <section id="cp-menu">
          <h2 className="cp-section__title">{t('section.menu')}</h2>
          {hasMenu ? (
            <MenuOrdering
              cafeId={data.cafe_id}
              sections={menuSections}
              ordersEnabled={data.orders_enabled}
              requireLogin={requireLogin}
              authToken={auth?.token ?? null}
              weeklyHours={data.weekly_hours}
              hourExceptions={data.hour_exceptions}
              previewMode={isPreview}
            />
          ) : (
            <p className="cp-muted-note">{t('menu.empty')}</p>
          )}
        </section>

        {/* Rezerwacje */}
        {data.reservations_enabled && (
          <section id="cp-reservations">
            <h2 className="cp-section__title">{t('section.reservation')}</h2>
            <ReservationWidget
              cafeId={data.cafe_id}
              enabled={data.reservations_enabled}
              mode={data.reservations_mode}
              requireLogin={requireLogin}
              authToken={auth?.token ?? null}
              previewMode={isPreview}
            />
          </section>
        )}

        {/* Program lojalności */}
        {data.loyalty_enabled && (
          <section id="cp-loyalty">
            <h2 className="cp-section__title">{t('section.loyalty')}</h2>
            <LazyOnVisible placeholder={<p className="cp-muted-note" style={{ minHeight: 160 }}>{t('loading')}</p>}>
              <Suspense fallback={<p className="cp-muted-note" style={{ minHeight: 160 }}>{t('loading')}</p>}>
                <LoyaltyWidget
                  cafeId={data.cafe_id}
                  mode={data.loyalty_mode as 'points' | 'stamps'}
                  stampsMax={data.loyalty_stamps_max}
                  stampsEarnDesc={data.loyalty_stamps_earn_desc}
                  stampsRewardDesc={data.loyalty_stamps_reward_desc}
                  rewards={data.loyalty_rewards}
                  pointsPerAmount={data.loyalty_points_per_amount}
                  pointsAmountUnit={data.loyalty_points_amount_unit}
                  requireLogin={requireLogin}
                  authToken={auth?.token ?? null}
                  previewMode={isPreview}
                />
              </Suspense>
            </LazyOnVisible>
          </section>
        )}

        {/* Galeria */}
        {hasGallery && (
          <section id="cp-gallery">
            <h2 className="cp-section__title">{t('section.gallery')}</h2>
            <Gallery images={data.gallery_images} cafeName={data.cafe_name} city={data.city} />
          </section>
        )}

        {/* Udogodnienia (badges) */}
        {hasBadges && (
          <section id="cp-amenities">
            <h2 className="cp-section__title">{t('section.amenities')}</h2>
            <div className="cp-badge-list">
              {data.badges.map(b => <BadgeDisplay key={b.key} item={b} />)}
            </div>
          </section>
        )}

        {/* Godziny otwarcia – pełna wersja z wyjątkami */}
        <section>
          <h2 className="cp-section__title">{t('section.hours')}</h2>
          <div style={{ maxWidth: 360 }}>
            {weekHourRows.map(row => (
              <div
                key={row.day_of_week}
                className={`cp-hours-row${row.date === todayIsoStr ? ' cp-hours-row--today' : ''}${row.exception ? ' cp-hours-row--exception' : ''}`}
              >
                <span>
                  {weekdayName(row.day_of_week, fmt)}
                  {row.exception && <span className="cp-hours-exception-badge">{t('hours.exception_badge')}</span>}
                </span>
                <span>
                  {!row.is_closed && row.open_time && row.close_time
                    ? <bdi>{row.open_time}–{row.close_time}</bdi>
                    : t('hours.closed')}
                </span>
              </div>
            ))}
          </div>

          {upcomingExceptions.length > 0 && (
            <div className="cp-hours-upcoming">
              {upcomingExceptions.map(e => (
                <p key={e.date} className="cp-hours-upcoming__item">
                  {exceptionSentence(e, t, fmt)}
                </p>
              ))}
            </div>
          )}
        </section>

        {/* Kontakt i lokalizacja */}
        {(hasContact || hasLocation) && (
          <section id="cp-info">
            <h2 className="cp-section__title">{t('section.contact')}</h2>
            <div className="cp-info-grid">
              {hasContact && (
                <div>
                  {data.contact_phone && (
                    <div style={{ marginBottom: '0.375rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                      <PhoneIcon size={15} className="cp-inline-icon" /> <a href={`tel:${data.contact_phone.replace(/\s+/g, '')}`} data-track="phone_click" className="link">{data.contact_phone}</a>
                    </div>
                  )}
                  {data.contact_email && (
                    <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                      <MailIcon size={15} className="cp-inline-icon" /> <a href={`mailto:${data.contact_email}`} data-track="email_click" className="link">{data.contact_email}</a>
                    </div>
                  )}
                </div>
              )}
              {hasLocation && (
                <div>
                  {data.location_show_map && (
                    <div className="cp-location-map">
                      <LazyLocationMap
                        latitude={data.latitude!}
                        longitude={data.longitude!}
                        address={`${data.street} ${data.building_number}, ${data.city}`}
                        gmapsUrl={gmapsUrl}
                      />
                    </div>
                  )}
                  {data.location_show_gmaps_link && gmapsUrl && (
                    <a href={gmapsUrl} data-track="map_click" target="_blank" rel="noreferrer" className="link" style={{ display: 'inline-flex', alignItems: 'center', gap: '0.3rem', marginTop: '0.5rem', fontSize: '0.8125rem' }}>
                      {t('location.open_gmaps')} <ExternalLink size={13} />
                    </a>
                  )}
                </div>
              )}
            </div>
          </section>
        )}

        {/* Zespół */}
        {hasTeam && (
          <section>
            <h2 className="cp-section__title">{t('section.team')}</h2>
            <div className="cp-team-grid">
              {data.employees.map((e, i) => (
                <div key={i} className="cp-team-card">
                  <div className="cp-team-card__name">{e.full_name}</div>
                  <div className="cp-team-card__role">{e.role}</div>
                  {e.bio && <div className="cp-team-card__bio">{e.bio}</div>}
                </div>
              ))}
            </div>
          </section>
        )}

        {/* Social media */}
        {hasSocial && (
          <section>
            <h2 className="cp-section__title">{t('section.social')}</h2>
            <div className="cp-social-links">
              {data.social_links.map((s, i) => (
                <a key={i} href={s.url} data-track={`social_click:${s.platform}`} target="_blank" rel="noreferrer">
                  {s.label || s.platform}
                </a>
              ))}
            </div>
          </section>
        )}

        {/* Opinie */}
        <section id="cp-reviews">
          <h2 className="cp-section__title">{t('section.reviews')}</h2>
          <ReviewsWidget
            cafeId={data.cafe_id}
            average={data.reviews_average}
            count={data.reviews_count}
            reviews={data.reviews}
            requireLogin={requireLogin}
            authToken={auth?.token ?? null}
            previewMode={isPreview}
          />
        </section>
      </main>

      {/* Modal logowania/rejestracji — nigdy nie renderowany w trybie podglądu */}
      {!isPreview && authModal && (
        <Suspense fallback={null}>
          <AuthModal
            mode={authModal}
            onClose={() => { setAuthModal(null); setPendingAction(null) }}
            onSwitch={setAuthModal}
            onLoginSuccess={onLoginSuccess}
          />
        </Suspense>
      )}

      {data.template === 'magic' && <div ref={sparkLayerRef} className="cp-spark-layer" aria-hidden="true" />}
      {!isPreview && <HomeFab />}
    </div>
      </>
  )
}
