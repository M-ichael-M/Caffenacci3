import { useState, useEffect, useRef, lazy, Suspense } from 'react'
import { ArrowLeft, ArrowRight } from 'lucide-react'
import CityLinks from './components/CityLinks'
import ListingLinks from './components/ListingLinks'
import SeoHandoff from './components/SeoHandoff'
import TopBar from './components/TopBar'
import NotFound from './components/NotFound'
import { loadClientAuth, saveClientAuth, clearClientAuth } from './authStorage'
import type { ClientAuthState } from './authStorage'
import { SESSION_EXPIRED_EVENT } from './sessionGuard'
import logoCircle from './assets/logo/logo_circle.png'
import './index.css'
import { API_URL, COMPANY_URL } from './config'
import { useI18n } from './i18n/I18nProvider'
import { LanguageToggle } from './i18n/siteLanguage'
import './utils/sitePaths'
import { safeDecode } from './utils/safe'
import { readAccountNavigation, writeAccountNavigation } from './utils/accountNavigation'
import type { AccountTab } from './utils/accountNavigation'

const LoginForm        = lazy(() => import('./components/LoginForm'))
const RegisterForm     = lazy(() => import('./components/RegisterForm'))
const AccountDashboard = lazy(() => import('./components/AccountDashboard'))
const HomePage         = lazy(() => import('./components/HomePage'))
const CafePage         = lazy(() => import('./components/CafePage/CafePage'))

const Spinner = () => <div className="session-check"><div className="loading-spinner" /></div>
const PageSpinner = () => <div className="loading-state" style={{ minHeight: '60vh' }}><div className="loading-spinner" /></div>

type View = 'home' | 'login' | 'register' | 'account'

function getCafeIdFromPath(): string | null {
  const m = window.location.pathname.match(/^\/(?:kawiarnia|cafe)\/([^/]+)/)
  return m ? safeDecode(m[1]) : null
}

function getPreviewCafeIdFromPath(): string | null {
  const m = window.location.pathname.match(/^\/preview\/([^/]+)/)
  return m ? safeDecode(m[1]) : null
}

function isKnownCustomerPath(pathname: string): boolean {
  const path = pathname.replace(/\/+$/, '') || '/'
  if (path === '/' || path === '/en') return true
  if (/^\/kawiarnia\/[^/]+(?:\/[^/]+)?$/.test(path)) return true
  if (/^\/(?:cafe|preview)\/[^/]+$/.test(path)) return true
  if (/^\/kawiarnie(?:\/[^/]+(?:\/[^/]+)?)?$/.test(path)) return true
  if (/^\/en\/cafes(?:\/[^/]+(?:\/[^/]+)?)?$/.test(path)) return true
  return false
}

export default function App() {
  const { t } = useI18n()
  const knownPath = isKnownCustomerPath(window.location.pathname)
  const cafeIdFromUrl = getCafeIdFromPath()
  const previewCafeId = getPreviewCafeIdFromPath()
  const listing = window.__LISTING__
  const urlQuery = new URLSearchParams(window.location.search).get('q')?.trim() ?? ''
  const homeInitial = listing
    ? { city: listing.city, country: listing.country, badges: listing.badge ? [listing.badge] : [] }
    : urlQuery
      ? { query: urlQuery }
      : undefined

  const [view, setView] = useState<View>(() =>
    readAccountNavigation().account ? 'account' : 'home')
  const [accountTab, setAccountTab] = useState<AccountTab>(() => readAccountNavigation().tab)
  const viewRef = useRef(view)
  const [auth, setAuth] = useState<ClientAuthState | null>(null)
  const [registerSuccess, setRegisterSuccess] = useState(false)
  const [checkingSession, setCheckingSession] = useState(true)
  const [sessionExpired, setSessionExpired] = useState(false)
  const [passwordChanged, setPasswordChanged] = useState(false)

  useEffect(() => { viewRef.current = view }, [view])

  useEffect(() => {
    const onPopState = () => {
      const navigation = readAccountNavigation()
      setAccountTab(navigation.tab)
      setView(navigation.account ? 'account' : 'home')
    }
    window.addEventListener('popstate', onPopState)
    return () => window.removeEventListener('popstate', onPopState)
  }, [])

  function openAccount(tab: AccountTab = 'overview') {
    writeAccountNavigation(tab)
    setAccountTab(tab)
    setView('account')
  }

  function openHome() {
    if (readAccountNavigation().account) writeAccountNavigation(null)
    setAccountTab('overview')
    setView('home')
  }

  useEffect(() => {
    const onExpired = (event: Event) => {
      setAuth(null)
      setPasswordChanged(event instanceof CustomEvent && !!event.detail?.passwordChanged)
      if (viewRef.current === 'account') {
        setSessionExpired(!(event instanceof CustomEvent && (event.detail?.blocked || event.detail?.passwordChanged)))
        setView('login')
      }
    }
    window.addEventListener(SESSION_EXPIRED_EVENT, onExpired)
    return () => window.removeEventListener(SESSION_EXPIRED_EVENT, onExpired)
  }, [])

  useEffect(() => {
    if (!knownPath || cafeIdFromUrl || previewCafeId) {
      setCheckingSession(false)
      return
    }
    const stored = loadClientAuth()
    if (!stored) {
      setCheckingSession(false)
      return
    }
    fetch(`${API_URL}/client-auth/me`, { headers: { Authorization: `Bearer ${stored.token}` } })
      .then(res => {
        if ([401, 403, 404].includes(res.status)) clearClientAuth()
        else setAuth(stored)
      })
      .catch(() => { setAuth(stored) })
      .finally(() => setCheckingSession(false))
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  function handleLoginSuccess(data: { access_token: string; user_id: string; nick: string; full_name: string }) {
    const state: ClientAuthState = {
      token: data.access_token, user_id: data.user_id, nick: data.nick, full_name: data.full_name,
    }
    saveClientAuth(state)
    setSessionExpired(false)
    setPasswordChanged(false)
    setAuth(state)
    openAccount(readAccountNavigation().account ? readAccountNavigation().tab : 'overview')
  }

  function handleRegisterSuccess() {
    setRegisterSuccess(true)
    setView('login')
  }

  function handleLogout() {
    clearClientAuth()
    setAuth(null)
    openHome()
  }

  if (!knownPath) {
    return <NotFound />
  }
  if (previewCafeId) {
    return <Suspense fallback={<Spinner />}><CafePage identifier={previewCafeId} mode="preview" /></Suspense>
  }
  if (cafeIdFromUrl) {
    return <Suspense fallback={<Spinner />}><CafePage identifier={cafeIdFromUrl} mode="public" /></Suspense>
  }
  if (checkingSession) {
    return <div className="session-check"><div className="loading-spinner" /></div>
  }

  const authBrand = (
    <aside className="auth-brand">
      <div className="auth-brand__rings" aria-hidden="true" />
      <div className="auth-brand__content">
        <img src={logoCircle} alt="Caffenacci" className="auth-brand__logo" />
        <div className="auth-brand__rule" />
        <h1 className="auth-brand__wordmark">Caffenacci</h1>
        <p className="auth-brand__tagline">{t('app.guest_account')}</p>
        <div className="auth-brand__sep" />
        <p className="auth-brand__description">{t('app.brand_desc')}</p>
      </div>
      <div className="auth-brand__footer">© {new Date().getFullYear()} Caffenacci</div>
    </aside>
  )

  const backHome = (
    <p className="cross-app-link" style={{ display: 'flex', justifyContent: 'center' }}>
      <button
        type="button"
        className="link-btn"
        onClick={openHome}
        style={{ display: 'inline-flex', alignItems: 'center', gap: '0.35rem' }}
      >
        <ArrowLeft size={14} /> {t('app.back_home')}
      </button>
    </p>
  )

  if (view === 'login') {
    return (
      <div className="auth-layout">
        {authBrand}
        <main className="auth-form-panel">
          <div className="auth-form-container">
            <div className="auth-lang"><LanguageToggle variant="light" /></div>
            <Suspense fallback={<Spinner />}>
              <LoginForm
                onSuccess={handleLoginSuccess}
                onSwitchToRegister={() => { setRegisterSuccess(false); setView('register') }}
                registerSuccess={registerSuccess}
                sessionExpired={sessionExpired}
                passwordChanged={passwordChanged}
              />
            </Suspense>
            {backHome}
          </div>
        </main>
      </div>
    )
  }

  if (view === 'register') {
    return (
      <div className="auth-layout">
        {authBrand}
        <main className="auth-form-panel">
          <div className="auth-form-container">
            <div className="auth-lang"><LanguageToggle variant="light" /></div>
            <Suspense fallback={<Spinner />}>
              <RegisterForm onSuccess={handleRegisterSuccess} onSwitchToLogin={() => setView('login')} />
            </Suspense>
            {backHome}
          </div>
        </main>
      </div>
    )
  }

  const showAccount = view === 'account' && auth

  return (
    <div className="home-layout">
      <TopBar
        authed={!!auth}
        displayName={auth?.full_name}
        activeView={showAccount ? 'account' : 'home'}
        onLogin={() => setView('login')}
        onRegister={() => { setRegisterSuccess(false); setView('register') }}
        onAccount={() => { if (!showAccount) openAccount() }}
        onSearch={openHome}
        onLogout={handleLogout}
      />

      {showAccount ? (
        <Suspense fallback={<Spinner />}>
          <AccountDashboard auth={auth as ClientAuthState} onAccountDeleted={handleLogout}
            activeTab={accountTab} onTabChange={openAccount} />
          <SeoHandoff />
        </Suspense>
      ) : (
        <>
          <Suspense fallback={<PageSpinner />}>
            <HomePage token={auth?.token ?? null} initial={homeInitial} />
            <SeoHandoff />
          </Suspense>
          <CityLinks />
          <ListingLinks />
          <p
            className="cross-app-link"
            style={{ marginBottom: '2rem', display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '0.35rem', flexWrap: 'wrap' }}
          >
            {t('app.owner_q')}{' '}
            <a href={COMPANY_URL} style={{ display: 'inline-flex', alignItems: 'center', gap: '0.3rem' }}>
              {t('app.owner_link')} <ArrowRight size={14} />
            </a>
          </p>
        </>
      )}
    </div>
  )
}
