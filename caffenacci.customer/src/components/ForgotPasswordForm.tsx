import { useState } from 'react'
import { Check, X } from 'lucide-react'
import { API_URL } from '../config'
import { apiErrorText } from '../i18n/apiError'
import { useI18n } from '../i18n/I18nProvider'
import { useCooldown } from '../hooks/useCooldown'
import {
  PASSWORD_RULES, checkPassword, isPasswordValid, isPasswordTooLong, isValidEmail,
} from '../utils/validation'

interface Props {
  onBack: () => void
  onDone: () => void
}

const RESEND_SECONDS = 60

export default function ForgotPasswordForm({ onBack, onDone }: Props) {
  const { t } = useI18n()
  const [step, setStep] = useState<'email' | 'confirm'>('email')
  const [email, setEmail] = useState('')
  const [code, setCode] = useState('')
  const [password, setPassword] = useState('')
  const [passwordConfirm, setPasswordConfirm] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [info, setInfo] = useState<string | null>(null)
  const cooldown = useCooldown(0)
  const pwChecks = checkPassword(password)

  const post = (path: string, body: object) =>
    fetch(`${API_URL}/client-auth/password-reset${path}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    })

  // Backend zawsze odpowiada tak samo (nie zdradza, czy konto istnieje) — UI też.
  const requestCode = async (): Promise<boolean> => {
    const clean = email.trim().toLowerCase()
    if (!isValidEmail(clean)) { setError(t('reg.err_email')); return false }
    setLoading(true)
    setError(null)
    try {
      const res = await post('/request', { email: clean })
      if (!res.ok) {
        const data = await res.json().catch(() => null)
        setError(apiErrorText(data?.detail, t, 'reset.err_generic'))
        return false
      }
      setEmail(clean)
      cooldown.start(RESEND_SECONDS)
      return true
    } catch {
      setError(t('reg.err_unexpected'))
      return false
    } finally {
      setLoading(false)
    }
  }

  const handleRequest = async (e: React.FormEvent) => {
    e.preventDefault()
    setInfo(null)
    if (await requestCode()) setStep('confirm')
  }

  const handleResend = async () => {
    setInfo(null)
    if (await requestCode()) { setCode(''); setInfo(t('reset.resent')) }
  }

  const handleConfirm = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    setInfo(null)
    if (code.length !== 6) { setError(t('verify.err_code_format')); return }
    if (isPasswordTooLong(password)) { setError(t('reg.err_password_long')); return }
    if (!isPasswordValid(password)) { setError(t('reg.err_password_weak')); return }
    if (password !== passwordConfirm) { setError(t('reg.err_password_mismatch')); return }
    setLoading(true)
    try {
      const res = await post('/confirm', { email, code, new_password: password })
      if (!res.ok) {
        const data = await res.json().catch(() => null)
        setError(apiErrorText(data?.detail, t, 'reset.err_generic'))
        return
      }
      onDone()
    } catch {
      setError(t('reg.err_unexpected'))
    } finally {
      setLoading(false)
    }
  }

  if (step === 'email') {
    return (
      <div className="form-wrapper">
        <div className="form-header">
          <h2 className="form-title">{t('reset.title')}</h2>
          <p className="form-subtitle">{t('reset.subtitle_email')}</p>
        </div>

        <form onSubmit={handleRequest} className="form" noValidate>
          <div className="field">
            <label className="field__label" htmlFor="reset-email">{t('login.email')}</label>
            <input
              id="reset-email"
              type="email"
              className={`field__input${error ? ' field__input--error' : ''}`}
              value={email}
              onChange={e => setEmail(e.target.value)}
              autoComplete="email"
              maxLength={254}
              autoFocus
            />
          </div>

          {error && <div className="form-error" role="alert">{error}</div>}

          <button type="submit" className="btn btn--primary" disabled={loading || !email.trim()}>
            {loading ? t('reset.sending') : t('reset.send_code')}
          </button>
        </form>

        <div className="form-switch">
          <p><button type="button" className="link-btn" onClick={onBack}>{t('reset.back')}</button></p>
        </div>
      </div>
    )
  }

  return (
    <div className="form-wrapper">
      <div className="form-header">
        <h2 className="form-title">{t('reset.title')}</h2>
        <p className="form-subtitle">{t('reset.subtitle_confirm', { email })}</p>
      </div>

      <form onSubmit={handleConfirm} className="form" noValidate>
        <div className="field">
          <label className="field__label" htmlFor="reset-code">{t('reset.code')}</label>
          <input
            id="reset-code"
            type="text"
            inputMode="numeric"
            autoComplete="one-time-code"
            dir="ltr"
            className="field__input"
            style={{ letterSpacing: '0.4em', fontSize: '1.25rem', textAlign: 'center' }}
            value={code}
            onChange={e => setCode(e.target.value.replace(/\D/g, '').slice(0, 6))}
            placeholder="······"
            autoFocus
          />
        </div>

        <div className="field">
          <label className="field__label" htmlFor="reset-password">{t('reset.new_password')}</label>
          <input
            id="reset-password"
            type="password"
            className="field__input"
            value={password}
            onChange={e => setPassword(e.target.value)}
            autoComplete="new-password"
          />
          <ul className="pw-rules" aria-live="polite">
            {PASSWORD_RULES.map(r => (
              <li key={r} className={`pw-rules__item${pwChecks[r] ? ' pw-rules__item--ok' : ''}`}>
                {pwChecks[r] ? <Check size={12} /> : <X size={12} />} {t(`reg.pw_${r}`)}
              </li>
            ))}
          </ul>
        </div>

        <div className="field">
          <label className="field__label" htmlFor="reset-password-confirm">{t('reset.new_password_confirm')}</label>
          <input
            id="reset-password-confirm"
            type="password"
            className="field__input"
            value={passwordConfirm}
            onChange={e => setPasswordConfirm(e.target.value)}
            autoComplete="new-password"
          />
        </div>

        {error && <div className="form-error" role="alert">{error}</div>}
        {info && <div className="form-success" role="status">{info}</div>}

        <button type="submit" className="btn btn--primary" disabled={loading}>
          {loading ? t('reset.submitting') : t('reset.submit')}
        </button>
      </form>

      <div className="form-switch">
        <p>
          <button type="button" className="link-btn" onClick={handleResend}
            disabled={loading || cooldown.left > 0}>
            {cooldown.left > 0 ? t('reset.resend_in', { seconds: cooldown.left }) : t('reset.resend')}
          </button>
        </p>
        <p style={{ marginTop: '0.5rem' }}>
          <button type="button" className="link-btn" onClick={() => { setStep('email'); setError(null); setInfo(null) }}>
            {t('reset.change_email')}
          </button>
          {' · '}
          <button type="button" className="link-btn" onClick={onBack}>{t('reset.back')}</button>
        </p>
      </div>
    </div>
  )
}