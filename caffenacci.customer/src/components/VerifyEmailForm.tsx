import { useState } from 'react'
import { API_URL } from '../config'
import { apiErrorText } from '../i18n/apiError'
import { useI18n } from '../i18n/I18nProvider'
import { useCooldown } from '../hooks/useCooldown'

export interface PendingVerification {
  email: string
  expires_in_seconds: number
  resend_after_seconds: number
}

interface Props {
  pending: PendingVerification
  onVerified: () => void
  onBack: () => void
}

export default function VerifyEmailForm({ pending, onVerified, onBack }: Props) {
  const { t } = useI18n()
  const [code, setCode] = useState('')
  const [loading, setLoading] = useState(false)
  const [resending, setResending] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [info, setInfo] = useState<string | null>(null)
  const cooldown = useCooldown(pending.resend_after_seconds)

  const post = (path: string, body: object) =>
    fetch(`${API_URL}/client-auth${path}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    })

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    setInfo(null)
    if (code.length !== 6) { setError(t('verify.err_code_format')); return }
    setLoading(true)
    try {
      const res = await post('/register/verify', { email: pending.email, code })
      if (!res.ok) {
        const data = await res.json().catch(() => null)
        setError(apiErrorText(data?.detail, t, 'verify.err_generic'))
        return
      }
      onVerified()
    } catch {
      setError(t('reg.err_unexpected'))
    } finally {
      setLoading(false)
    }
  }

  const handleResend = async () => {
    setError(null)
    setInfo(null)
    setResending(true)
    try {
      const res = await post('/register/resend', { email: pending.email })
      if (res.status === 429) {
        const wait = Number(res.headers.get('Retry-After')) || 60
        cooldown.start(wait)
        setError(t('verify.err_cooldown', { seconds: wait }))
        return
      }
      const data = await res.json().catch(() => null)
      if (!res.ok) {
        setError(apiErrorText(data?.detail, t, 'verify.err_generic'))
        return
      }
      cooldown.start(data?.resend_after_seconds ?? 60)
      setCode('')
      setInfo(t('verify.resent'))
    } catch {
      setError(t('reg.err_unexpected'))
    } finally {
      setResending(false)
    }
  }

  return (
    <div className="form-wrapper">
      <div className="form-header">
        <h2 className="form-title">{t('verify.title')}</h2>
        <p className="form-subtitle">{t('verify.subtitle', { email: pending.email })}</p>
      </div>

      <form onSubmit={handleSubmit} className="form" noValidate>
        <div className="field">
          <label className="field__label" htmlFor="verify-code">{t('verify.code')}</label>
          <input
            id="verify-code"
            type="text"
            inputMode="numeric"
            autoComplete="one-time-code"
            dir="ltr"
            className={`field__input${error ? ' field__input--error' : ''}`}
            style={{ letterSpacing: '0.4em', fontSize: '1.25rem', textAlign: 'center' }}
            value={code}
            onChange={e => setCode(e.target.value.replace(/\D/g, '').slice(0, 6))}
            placeholder="······"
            autoFocus
          />
          <span className="field__hint">
            {t('verify.expires', { minutes: Math.round(pending.expires_in_seconds / 60) })}
          </span>
        </div>

        {error && <div className="form-error" role="alert">{error}</div>}
        {info && <div className="form-success" role="status">{info}</div>}

        <button type="submit" className="btn btn--primary" disabled={loading || code.length !== 6}>
          {loading ? t('verify.submitting') : t('verify.submit')}
        </button>
      </form>

      <div className="form-switch">
        <p>
          <button type="button" className="link-btn" onClick={handleResend}
            disabled={resending || cooldown.left > 0}>
            {resending
              ? t('verify.resending')
              : cooldown.left > 0
                ? t('verify.resend_in', { seconds: cooldown.left })
                : t('verify.resend')}
          </button>
        </p>
        <p style={{ marginTop: '0.5rem' }}>
          <button type="button" className="link-btn" onClick={onBack}>{t('verify.back')}</button>
        </p>
      </div>
    </div>
  )
}