import { useState } from 'react'
import { API_URL } from '../config'
import { apiErrorText } from '../i18n/apiError'
import { useI18n } from '../i18n/I18nProvider'
import ForgotPasswordForm from './ForgotPasswordForm'
import { useCooldown } from '../hooks/useCooldown'
import { loginWaitSeconds, noteLoginFailure, resetLoginFailures } from '../utils/loginThrottle'

interface LoginResponse {
  access_token: string
  token_type: string
  user_id: string
  nick: string
  full_name: string
}

interface Props {
  onSuccess: (data: LoginResponse) => void
  onSwitchToRegister: () => void
  registerSuccess?: boolean
  sessionExpired?: boolean
  passwordChanged?: boolean
}

export default function LoginForm({ onSuccess, onSwitchToRegister, registerSuccess, sessionExpired, passwordChanged }: Props) {
  const { t } = useI18n()
  const [view, setView] = useState<'login' | 'reset'>('login')
  const [resetDone, setResetDone] = useState(false)
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const wait = useCooldown(loginWaitSeconds())

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (loginWaitSeconds() > 0) return
    setError(null)
    setLoading(true)

    try {
      const res = await fetch(`${API_URL}/client-auth/login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: email.trim(), password }),
      })
      const data = await res.json().catch(() => null)
      if (!res.ok) {
        const pause = noteLoginFailure(res)
        if (pause) wait.start(pause)
        else setError(apiErrorText(data?.detail, t, 'login.err_credentials'))
        return
      }
      resetLoginFailures()
      onSuccess(data as LoginResponse)
    } catch {
      setError(t('login.err_unexpected'))
    } finally {
      setLoading(false)
    }
  }

  if (view === 'reset') {
    return (
      <ForgotPasswordForm
        onBack={() => setView('login')}
        onDone={() => { setPassword(''); setResetDone(true); setView('login') }}
      />
    )
  }

  return (
    <div className="form-wrapper">
      <div className="form-header">
        <h2 className="form-title">{t('login.title')}</h2>
        <p className="form-subtitle">{t('login.subtitle')}</p>
      </div>

      {registerSuccess && !resetDone && (
        <div className="form-success" role="status">
          {t('login.registered')}
        </div>
      )}

      {resetDone && <div className="form-success" role="status">{t('reset.done')}</div>}

      {passwordChanged && <div className="form-success" role="status">{t('set.pw_done')} {t('login.session_expired')}</div>}

      {sessionExpired && <div className="form-error" role="alert">{t('login.session_expired')}</div>}

      <form onSubmit={handleSubmit} className="form" noValidate>
        <div className="field">
          <label className="field__label" htmlFor="login-email">{t('login.email')}</label>
          <input
            id="login-email"
            type="email"
            className="field__input"
            value={email}
            onChange={e => setEmail(e.target.value)}
            placeholder={t('login.email')}
            autoComplete="email"
            required
          />
        </div>

        <div className="field">
          <label className="field__label" htmlFor="login-password">{t('login.password')}</label>
          <input
            id="login-password"
            type="password"
            className="field__input"
            value={password}
            onChange={e => setPassword(e.target.value)}
            placeholder={t('login.password')}
            autoComplete="current-password"
            required
          />
          <button
            type="button"
            className="link-btn"
            style={{ alignSelf: 'flex-end', fontSize: '0.8125rem' }}
            onClick={() => { setError(null); setView('reset') }}
          >
            {t('login.forgot')}
          </button>
        </div>

        {wait.left > 0 && <div className="form-error" role="alert">{t('login.err_locked', { seconds: wait.left })}</div>}

        {error && (
          <div className="form-error" role="alert">{error}</div>
        )}

        <button
          type="submit"
          className="btn btn--primary"
          disabled={loading || !email || !password || wait.left > 0}
        >
          {loading ? t('login.submitting') : t('login.submit')}
        </button>
      </form>

      <div className="form-switch">
        <p>
          {t('login.no_account')}{' '}
          <button type="button" className="link-btn" onClick={onSwitchToRegister}>
            {t('login.create')}
          </button>
        </p>
      </div>
    </div>
  )
}