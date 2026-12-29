import { useState, useEffect, lazy, Suspense } from 'react'
import ForgotPasswordForm from './components/ForgotPasswordForm'
import LanguageSwitcher from './components/LanguageSwitcher'
import NotFound from './components/NotFound'
import Landing from './landing/Landing'
import logoTransparent from './assets/logo/logo_transparent.png'
import './index.css'
import { ArrowRight } from 'lucide-react'
import { API_URL, CUSTOMER_URL } from './config'
import { useI18n } from './i18n'
import { CafeSettingsProvider } from './components/CafeSettingsContext'
import { UnsavedChangesProvider } from './hooks/useUnsavedChanges'
import { loadAuth, saveAuth, clearAuth, startSession, type AuthState } from './authStorage'
import { SESSION_EXPIRED_EVENT } from './sessionGuard'
import { tabFromLocation } from './panelNavigation'

const LoginForm    = lazy(() => import('./components/LoginForm'))
const RegisterForm = lazy(() => import('./components/RegisterForm'))
const Dashboard    = lazy(() => import('./components/Dashboard'))

function ViewFallback({ fullScreen }: { fullScreen?: boolean }) {
  const { t } = useI18n()
  return (
    <div
      className="loading-state"
      style={fullScreen ? { minHeight: '100dvh', justifyContent: 'center' } : undefined}
    >
      <div className="loading-spinner" />
      <p>{t('common.loading')}</p>
    </div>
  )
}

type View = 'landing' | 'login' | 'register' | 'reset' | 'dashboard' | 'notFound'

export type { AuthState } from './authStorage'

// Landing: "/" (PL) i "/en" (EN). Auth ma własne URL-e, stare hashe pozostają obsługiwane.
function viewFromLocation(): View {
  const path = window.location.pathname.replace(/\/+$/, '')
  if (path === '/logowanie') return window.location.hash === '#reset-hasla' ? 'reset' : 'login'
  if (path === '/rejestracja') return 'register'
  if (path === '' || path === '/en') {
    const h = window.location.hash
    return h === '#rejestracja' ? 'register'
      : h === '#logowanie' ? 'login'
      : h === '#reset-hasla' ? 'reset'
      : tabFromLocation() ? 'login'
      : 'landing'
  }
  return 'notFound'
}
const landingLang = () => (window.location.pathname.replace(/\/+$/, '') === '/en' ? 'en' : 'pl')
const authPath = (v: 'login' | 'register' | 'reset') =>
  `${v === 'register' ? '/rejestracja' : '/logowanie'}${v === 'reset' ? '#reset-hasla' : ''}`

export default function App() {
  const { t } = useI18n()
  const [auth, setAuth] = useState<AuthState | null>(loadAuth)
  const [view, setView] = useState<View>(() => {
    const v = viewFromLocation()
    if (v === 'notFound') return 'notFound'
    return loadAuth() ? 'dashboard' : v
  })
  const [profile, setProfile] = useState<Record<string, unknown> | null>(null)
  const [loadingProfile, setLoadingProfile] = useState(false)
  const [registerSuccess, setRegisterSuccess] = useState(false)
  const [resetSuccess, setResetSuccess] = useState(false)
  const [sessionExpired, setSessionExpired] = useState(false)
  const [passwordChanged, setPasswordChanged] = useState(false)

  function goTo(v: 'landing' | 'login' | 'register' | 'reset') {
    const url = v === 'landing' ? (landingLang() === 'en' ? '/en' : '/') : authPath(v)
    history.pushState(null, '', url)
    setView(v === 'landing' && auth ? 'dashboard' : v)
  }

  useEffect(() => {
    const robots = document.head.querySelector<HTMLMetaElement>('meta[name="robots"]')
    if (view === 'login' || view === 'register' || view === 'reset') {
      if (robots) robots.content = 'noindex, nofollow'
      document.title = view === 'register' ? 'Rejestracja – Caffenacci Business' : 'Logowanie – Caffenacci Business'
      let canonical = document.head.querySelector<HTMLLinkElement>('link[rel="canonical"]')
      if (!canonical) {
        canonical = document.createElement('link')
        canonical.rel = 'canonical'
        document.head.appendChild(canonical)
      }
      canonical.href = `${window.location.origin}${window.location.pathname}`
    } else if (view === 'notFound') {
      if (robots) robots.content = 'noindex, nofollow'
      document.title = t('notFound.metaTitle')
    }
  }, [view, t])

  useEffect(() => {
    const onExpired = (event: Event) => {
      setAuth(null)
      setProfile(null)
      goTo('login')
      setPasswordChanged(event instanceof CustomEvent && !!event.detail?.passwordChanged)
      setSessionExpired(!(event instanceof CustomEvent && (event.detail?.blocked || event.detail?.passwordChanged)))
    }
    window.addEventListener(SESSION_EXPIRED_EVENT, onExpired)
    return () => window.removeEventListener(SESSION_EXPIRED_EVENT, onExpired)
  }, [])

  // Stare linki z hashami oraz przyciski wstecz/dalej.
  useEffect(() => {
    const onLocation = () => {
      const v = viewFromLocation()
      if (v === 'notFound') setView('notFound')
      else if (!loadAuth()) setView(v)
    }
    window.addEventListener('hashchange', onLocation)
    window.addEventListener('popstate', onLocation)
    return () => {
      window.removeEventListener('hashchange', onLocation)
      window.removeEventListener('popstate', onLocation)
    }
  }, [])

  useEffect(() => {
    const refresh = () => { const a = loadAuth(); if (a) void fetchProfile(a.token) }
    window.addEventListener('caffenacci:profile-saved', refresh)
    return () => window.removeEventListener('caffenacci:profile-saved', refresh)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  // Odtworzenie sesji
  useEffect(() => {
    if (auth) fetchProfile(auth.token)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  async function fetchProfile(token: string) {
    setLoadingProfile(true)
    try {
      const res = await fetch(`${API_URL}/me`, { headers: { Authorization: `Bearer ${token}` } })
      if (res.ok) {
        setProfile(await res.json())
      } else if (res.status === 401 || res.status === 404) {
        handleLogout()
      }
    } catch {
      // brak sieci — zostajemy w panelu z zapisanymi danymi
    } finally {
      setLoadingProfile(false)
    }
  }

  function handleLoginSuccess(data: {
    access_token: string
    cafe_id: string
    cafe_name: string
    owner_name: string
  }) {
    const state: AuthState = {
      token:      data.access_token,
      cafe_id:    data.cafe_id,
      cafe_name:  data.cafe_name,
      owner_name: data.owner_name,
    }
    saveAuth(state)
    startSession()
    setSessionExpired(false)
    setPasswordChanged(false)
    setAuth(state)
    const requestedTab = tabFromLocation()
    const destination = landingLang() === 'en' ? '/en' : '/'
    history.replaceState(null, '', requestedTab ? `${destination}?tab=${requestedTab}` : destination)
    setView('dashboard')
    fetchProfile(data.access_token)
  }

  function handleRegisterSuccess() {
    setRegisterSuccess(true)
    goTo('login')
  }

  function handleResetDone() {
    setResetSuccess(true)
    setRegisterSuccess(false)
    goTo('login')
  }

  function handleLogout() {
    void fetch(`${API_URL}/auth/logout`, { method: 'POST', credentials: 'include' }).catch(() => {})
    clearAuth()
    setAuth(null)
    setProfile(null)
    goTo('login')
  }

  // ── Dashboard ──────────────────────────────────
  if (view === 'dashboard' && auth) {
    return (
      <CafeSettingsProvider token={auth.token}>
        <UnsavedChangesProvider>
          <Suspense fallback={<ViewFallback fullScreen />}>
            <Dashboard
              auth={auth}
              profile={profile}
              loadingProfile={loadingProfile}
              onLogout={handleLogout}
            />
          </Suspense>
        </UnsavedChangesProvider>
      </CafeSettingsProvider>
    )
  }

  // ── 404 ────────────────────────────────────────
  if (view === 'notFound') {
    return (
      <NotFound
        onGoHome={() => goTo('landing')}
        onGoLogin={() => goTo('login')}
      />
    )
  }

  // ── Landing ────────────────────────────────────
  if (view === 'landing') return <Landing lang={landingLang()} />

  // ── Logowanie / rejestracja ────────────────────
  return (
    <div className="auth-layout">
      <aside className="auth-brand">
        <div className="auth-brand__rings" aria-hidden="true" />

        <div className="auth-brand__content">
          <a href={landingLang() === 'en' ? '/en' : '/'} aria-label="Caffenacci">
            <img src={logoTransparent} alt="Caffenacci" className="auth-brand__logo" />
          </a>
          <div className="auth-brand__rule" />
          <h1 className="auth-brand__wordmark" translate="no">Caffenacci</h1>
          <p className="auth-brand__tagline">{t('app.tagline')}</p>
          <div className="auth-brand__sep" />
          <p className="auth-brand__description">{t('app.description')}</p>
        </div>

        <div className="auth-brand__footer">
          © {new Date().getFullYear()} Caffenacci
        </div>
      </aside>

      <main className="auth-form-panel">
        <div className="auth-form-container">
          <div style={{ display: 'flex', justifyContent: 'flex-end', marginBottom: '1rem' }}>
            <LanguageSwitcher />
          </div>

          <Suspense fallback={<ViewFallback />}>
            {view === 'login' ? (
              <LoginForm
                onSuccess={handleLoginSuccess}
                onSwitchToRegister={() => { setRegisterSuccess(false); setResetSuccess(false); goTo('register') }}
                onForgotPassword={() => { setResetSuccess(false); goTo('reset') }}
                registerSuccess={registerSuccess}
                resetSuccess={resetSuccess}
                sessionExpired={sessionExpired}
                passwordChanged={passwordChanged}
              />
            ) : view === 'reset' ? (
              <ForgotPasswordForm onDone={handleResetDone} onBack={() => goTo('login')} />
            ) : (
              <RegisterForm
                onSuccess={handleRegisterSuccess}
                onSwitchToLogin={() => goTo('login')}
              />
            )}
          </Suspense>
          <p className="cross-app-link" style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '0.35rem' }}>
            {t('app.crossLink.question')}{' '}
            <a href={CUSTOMER_URL} style={{ display: 'inline-flex', alignItems: 'center', gap: '0.3rem' }}>
              {t('app.crossLink.cta')} <ArrowRight size={14} />
            </a>
          </p>
        </div>
      </main>
    </div>
  )
}
