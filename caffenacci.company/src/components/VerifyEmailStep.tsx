import { useState } from 'react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { useCountdown } from '../hooks/useCountdown'

interface Props {
  email: string
  resendAfterSeconds: number
  onVerified: () => void
  onBack: () => void
}

export default function VerifyEmailStep({ email, resendAfterSeconds, onVerified, onBack }: Props) {
  const { t, tApi } = useI18n()
  const [code, setCode] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [info, setInfo] = useState<string | null>(null)
  const [cooldown, setCooldown] = useCountdown(resendAfterSeconds)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null); setInfo(null)
    const digits = code.replace(/\D/g, '')
    if (digits.length !== 6) { setError(t('verify.err.length')); return }
    setLoading(true)
    try {
      const res = await fetch(`${API_URL}/auth/register/verify`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, code: digits }),
      })
      const data = await res.json().catch(() => null)
      if (!res.ok) { setError(tApi(data?.detail, 'verify.err.generic')); return }
      onVerified()
    } catch {
      setError(t('common.genericError'))
    } finally { setLoading(false) }
  }

  const handleResend = async () => {
    setError(null); setInfo(null)
    try {
      const res = await fetch(`${API_URL}/auth/register/resend`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email }),
      })
      const data = await res.json().catch(() => null)
      if (!res.ok) { setError(tApi(data?.detail, 'verify.err.resend')); return }
      setCooldown(data?.resend_after_seconds ?? 60)
      setInfo(t('verify.resent'))
    } catch {
      setError(t('common.genericError'))
    }
  }

  return (
    <div className="form-wrapper">
      <div className="form-header">
        <h2 className="form-title">{t('verify.title')}</h2>
        <p className="form-subtitle">{t('verify.subtitle', { email })}</p>
      </div>

      <form onSubmit={handleSubmit} className="form" noValidate>
        <div className="field">
          <label className="field__label" htmlFor="verify-code">{t('verify.code')}</label>
          <input
            id="verify-code"
            className="field__input"
            value={code}
            onChange={e => setCode(e.target.value.replace(/[^\d\s]/g, '').slice(0, 7))}
            inputMode="numeric"
            autoComplete="one-time-code"
            placeholder="123456"
            maxLength={7}
            autoFocus
            dir="ltr"
            style={{ letterSpacing: '0.4em', fontFamily: 'monospace', fontSize: '1.25rem', textAlign: 'center' }}
          />
          <span className="field__hint">{t('verify.spamHint')}</span>
        </div>

        {error && <div className="form-error" role="alert">{error}</div>}
        {info && <div className="form-success" role="status">{info}</div>}

        <button type="submit" className="btn btn--primary" disabled={loading || code.replace(/\D/g, '').length !== 6}>
          {loading ? t('verify.submitting') : t('verify.submit')}
        </button>
      </form>

      <div className="form-switch">
        <p>
          <button type="button" className="link-btn" onClick={handleResend} disabled={cooldown > 0}>
            {cooldown > 0 ? t('verify.resendIn', { s: cooldown }) : t('verify.resend')}
          </button>
        </p>
        <p style={{ marginTop: '0.5rem' }}>
          <button type="button" className="link-btn" onClick={onBack}>{t('verify.back')}</button>
        </p>
      </div>
    </div>
  )
}