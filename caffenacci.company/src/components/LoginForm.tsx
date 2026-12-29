import { useState } from 'react'
import { Eye, EyeOff } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { useCountdown } from '../hooks/useCountdown'

interface LoginResponse {
  access_token: string
  token_type: string
  cafe_id: string
  cafe_name: string
  owner_name: string
}

interface Props {
  onSuccess: (data: LoginResponse) => void
  onSwitchToRegister: () => void
  onForgotPassword: () => void
  registerSuccess?: boolean
  resetSuccess?: boolean
  sessionExpired?: boolean
  passwordChanged?: boolean
}

export default function LoginForm({
  onSuccess,
  onSwitchToRegister,
  onForgotPassword,
  registerSuccess,
  resetSuccess,
  sessionExpired,
  passwordChanged,
}: Props) {
  const { t, tApi } = useI18n()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [showPassword, setShowPassword] = useState(false)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [wait, setWait] = useCountdown(0)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    setLoading(true)

    try {
      const res = await fetch(`${API_URL}/auth/login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        credentials: 'include',
        body: JSON.stringify({ email, password }),
      })
      if (res.status === 429) {
        setWait(Number(res.headers.get('Retry-After')) || 60)
        setError(t('login.tooMany'))
        return
      }
      const data = await res.json()
      if (!res.ok) {
        setError(tApi(data.detail, 'login.error'))
        return
      }
      onSuccess(data as LoginResponse)
    } catch {
      setError(t('common.genericError'))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="form-wrapper">
      <div className="form-header">
        <h2 className="form-title">{t('login.title')}</h2>
        <p className="form-subtitle">{t('login.subtitle')}</p>
      </div>

      {registerSuccess && (
        <div className="form-success" role="status">
          {t('login.registered')}
        </div>
      )}

      {resetSuccess && (
        <div className="form-success" role="status">{t('login.passwordReset')}</div>
      )}

      {passwordChanged && <div className="form-success" role="status">{t('credentials.passwordDone')} {t('login.sessionExpired')}</div>}

      {sessionExpired && (
        <div className="form-error" role="alert">{t('login.sessionExpired')}</div>
      )}

      <form onSubmit={handleSubmit} className="form" noValidate>
        <div className="field">
          <label className="field__label" htmlFor="login-email">{t('login.email')}</label>
          <input
            id="login-email"
            type="email"
            className="field__input"
            value={email}
            onChange={e => setEmail(e.target.value)}
            placeholder={t('login.emailPlaceholder')}
            autoComplete="email"
            required
          />
        </div>

        <div className="field">
          <label className="field__label" htmlFor="login-password">{t('login.password')}</label>
          <div className="password-input-wrap"><input
            id="login-password"
            type={showPassword ? 'text' : 'password'}
            className="field__input"
            value={password}
            onChange={e => setPassword(e.target.value)}
            placeholder="••••••••"
            autoComplete="current-password"
            required
          /><button type="button" className="password-toggle" onClick={() => setShowPassword(v => !v)} aria-label={showPassword ? t('password.hide') : t('password.show')} aria-pressed={showPassword}>{showPassword ? <EyeOff size={18} /> : <Eye size={18} />}</button></div>
        </div>

        <div style={{ textAlign: 'right', marginTop: '-0.5rem' }}>
          <button type="button" className="link-btn" onClick={onForgotPassword}>
            {t('login.forgot')}
          </button>
        </div>

        {error && (
          <div className="form-error" role="alert">{error}</div>
        )}

        <button
          type="submit"
          className="btn btn--primary"
          disabled={loading || wait > 0 || !email || !password}
        >
          {wait > 0 ? t('login.wait', { s: wait }) : loading ? t('login.submitting') : t('login.submit')}
        </button>
      </form>

      <div className="form-switch">
        <p>
          {t('login.noAccount')}{' '}
          <button type="button" className="link-btn" onClick={onSwitchToRegister}>
            {t('login.registerLink')}
          </button>
        </p>
      </div>
    </div>
  )
}
