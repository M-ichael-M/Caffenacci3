import { useState } from 'react'
import { Check, X } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { useCountdown } from '../hooks/useCountdown'
import {
  PASSWORD_RULES, checkPassword, isPasswordValid, isPasswordTooLong, isValidEmail,
} from '../utils/validation'

interface Props {
  onDone: () => void
  onBack: () => void
}

const RESEND_SECONDS = 60

export default function ForgotPasswordForm({ onDone, onBack }: Props) {
  const { t, tApi } = useI18n()
  const [step, setStep] = useState<'email' | 'code'>('email')
  const [email, setEmail] = useState('')
  const [code, setCode] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [info, setInfo] = useState<string | null>(null)
  const [cooldown, setCooldown] = useCountdown(0)
  const pwChecks = checkPassword(password)
  const normEmail = email.trim().toLowerCase()

  const requestCode = async () => {
    setError(null); setInfo(null)
    if (!isValidEmail(normEmail)) { setError(t('register.err.email')); return }
    setLoading(true)
    try {
      const res = await fetch(`${API_URL}/auth/password-reset/request`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: normEmail }),
      })
      const data = await res.json().catch(() => null)
      if (!res.ok) { setError(tApi(data?.detail, 'reset.err.generic')); return }
      setStep('code')
      setCooldown(RESEND_SECONDS)
      setInfo(t('reset.codeSent', { email: normEmail }))
    } catch {
      setError(t('common.genericError'))
    } finally { setLoading(false) }
  }

  const confirm = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    const digits = code.replace(/\D/g, '')
    if (digits.length !== 6) { setError(t('verify.err.length')); return }
    if (isPasswordTooLong(password)) { setError(t('register.err.passwordLong')); return }
    if (!isPasswordValid(password)) { setError(t('register.err.passwordWeak')); return }
    setLoading(true)
    try {
      const res = await fetch(`${API_URL}/auth/password-reset/confirm`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: normEmail, code: digits, new_password: password }),
      })
      const data = await res.json().catch(() => null)
      if (!res.ok) { setError(tApi(data?.detail, 'reset.err.generic')); return }
      onDone()
    } catch {
      setError(t('common.genericError'))
    } finally { setLoading(false) }
  }

  return (
    <div className="form-wrapper">
      <div className="form-header">
        <h2 className="form-title">{t('reset.title')}</h2>
        <p className="form-subtitle">{t('reset.subtitle')}</p>
      </div>

      {step === 'email' ? (
        <form className="form" noValidate onSubmit={e => { e.preventDefault(); requestCode() }}>
          <div className="field">
            <label className="field__label" htmlFor="reset-email">{t('reset.email')}</label>
            <input
              id="reset-email" type="email" className="field__input"
              value={email} onChange={e => setEmail(e.target.value)}
              placeholder={t('login.emailPlaceholder')} autoComplete="email" autoFocus
            />
          </div>
          {error && <div className="form-error" role="alert">{error}</div>}
          <button type="submit" className="btn btn--primary" disabled={loading || !email}>
            {loading ? t('reset.sending') : t('reset.sendCode')}
          </button>
        </form>
      ) : (
        <form className="form" noValidate onSubmit={confirm}>
          {info && <div className="form-success" role="status">{info}</div>}

          <div className="field">
            <label className="field__label" htmlFor="reset-code">{t('reset.code')}</label>
            <input
              id="reset-code" className="field__input" value={code}
              onChange={e => setCode(e.target.value.replace(/[^\d\s]/g, '').slice(0, 7))}
              inputMode="numeric" autoComplete="one-time-code" placeholder="123456" dir="ltr"
              style={{ letterSpacing: '0.4em', fontFamily: 'monospace', fontSize: '1.25rem', textAlign: 'center' }}
            />
          </div>

          <div className="field">
            <label className="field__label" htmlFor="reset-password">{t('reset.newPassword')}</label>
            <input
              id="reset-password" type="password" className="field__input"
              value={password} onChange={e => setPassword(e.target.value)}
              placeholder={t('register.passwordPlaceholder')} autoComplete="new-password"
            />
            <ul className="pw-rules" aria-live="polite">
              {PASSWORD_RULES.map(r => (
                <li key={r} className={`pw-rules__item${pwChecks[r] ? ' pw-rules__item--ok' : ''}`}>
                  {pwChecks[r] ? <Check size={12} /> : <X size={12} />} {t(`register.pw.${r}`)}
                </li>
              ))}
            </ul>
          </div>

          {error && <div className="form-error" role="alert">{error}</div>}

          <button type="submit" className="btn btn--primary" disabled={loading || !code || !password}>
            {loading ? t('reset.submitting') : t('reset.submit')}
          </button>

          <div className="form-switch">
            <p>
              <button type="button" className="link-btn" onClick={requestCode} disabled={cooldown > 0 || loading}>
                {cooldown > 0 ? t('reset.resendIn', { s: cooldown }) : t('reset.resend')}
              </button>
            </p>
            <p style={{ marginTop: '0.5rem' }}>
              <button type="button" className="link-btn"
                onClick={() => { setStep('email'); setError(null); setInfo(null); setCode('') }}>
                {t('reset.changeEmail')}
              </button>
            </p>
          </div>
        </form>
      )}

      <div className="form-switch">
        <p><button type="button" className="link-btn" onClick={onBack}>{t('reset.backToLogin')}</button></p>
      </div>
    </div>
  )
}