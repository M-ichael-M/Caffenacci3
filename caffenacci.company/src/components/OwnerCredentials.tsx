import { useState, type FormEvent, type ReactNode } from 'react'
import { Check, KeyRound, Mail, X } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { useCountdown } from '../hooks/useCountdown'
import { checkPassword, isPasswordTooLong, isPasswordValid, isValidEmail, PASSWORD_RULES } from '../utils/validation'

async function post(token: string, path: string, body: unknown) {
  const res = await fetch(`${API_URL}/cafe-account/${path}`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  })
  return { res, data: await res.json().catch(() => null) }
}

function Card({ icon, title, children }: { icon: ReactNode; title: string; children: ReactNode }) {
  return <div className="info-card">
    <div className="info-card__header">
      <span className="info-card__icon">{icon}</span><h2 className="info-card__title">{title}</h2>
    </div>
    <div className="info-card__body">{children}</div>
  </div>
}

function EmailSection({ token, currentEmail }: { token: string; currentEmail?: string }) {
  const { t, tApi } = useI18n()
  const [step, setStep] = useState<'form' | 'code'>('form')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [code, setCode] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [notice, setNotice] = useState<string | null>(null)
  const [cooldown, setCooldown] = useCountdown()

  const request = async (resend = false) => {
    setError(null); setNotice(null)
    const clean = email.trim().toLowerCase()
    if (!isValidEmail(clean)) { setError(t('register.err.email')); return }
    if (!password) { setError(t('credentials.currentRequired')); return }
    setBusy(true)
    try {
      const { res, data } = await post(token, 'email/request', { email: clean, password })
      if (res.status === 429) setCooldown(Number(res.headers.get('Retry-After')) || 60)
      if (!res.ok) { setError(tApi(data?.detail)); return }
      setEmail(clean); setCooldown(data?.resend_after_seconds ?? 60)
      setCode(''); setStep('code')
      if (resend) setNotice(t('credentials.resent'))
    } catch { setError(t('common.genericError')) } finally { setBusy(false) }
  }

  const confirm = async (e: FormEvent) => {
    e.preventDefault(); setError(null); setNotice(null)
    if (code.length !== 6) { setError(t('verify.err.length')); return }
    setBusy(true)
    try {
      const { res, data } = await post(token, 'email/confirm', { email, code })
      if (!res.ok) { setError(tApi(data?.detail)); return }
      setStep('form'); setEmail(''); setPassword(''); setCode('')
      setNotice(t('credentials.emailDone'))
      window.dispatchEvent(new Event('caffenacci:profile-saved'))
    } catch { setError(t('common.genericError')) } finally { setBusy(false) }
  }

  return <Card icon={<Mail size={20} />} title={t('credentials.emailTitle')}>
    {currentEmail && <p className="field__hint">{t('credentials.currentEmail', { email: currentEmail })}</p>}
    {step === 'form' ? <form className="form" noValidate onSubmit={e => { e.preventDefault(); void request() }}>
      <div className="field">
        <label className="field__label" htmlFor="owner-new-email">{t('credentials.newEmail')}</label>
        <input id="owner-new-email" className="field__input" type="email" autoComplete="email" maxLength={254}
          value={email} onChange={e => setEmail(e.target.value)} />
      </div>
      <div className="field">
        <label className="field__label" htmlFor="owner-email-password">{t('credentials.currentPassword')}</label>
        <input id="owner-email-password" className="field__input" type="password" autoComplete="current-password"
          value={password} onChange={e => setPassword(e.target.value)} />
      </div>
      <button className="btn btn--primary" style={{ width: 'auto', alignSelf: 'flex-start' }} disabled={busy}>
        {t('credentials.sendCode')}
      </button>
    </form> : <form className="form" noValidate onSubmit={confirm}>
      <p className="field__hint">{t('credentials.codeSent', { email })}</p>
      <div className="field">
        <label className="field__label" htmlFor="owner-email-code">{t('verify.code')}</label>
        <input id="owner-email-code" className="field__input" inputMode="numeric" autoComplete="one-time-code"
          value={code} onChange={e => setCode(e.target.value.replace(/\D/g, '').slice(0, 6))} />
      </div>
      <div style={{ display: 'flex', gap: '0.75rem', flexWrap: 'wrap' }}>
        <button className="btn btn--primary" style={{ width: 'auto' }} disabled={busy || code.length !== 6}>{t('credentials.confirmEmail')}</button>
        <button type="button" className="btn btn--outline-dark" disabled={busy || cooldown > 0} onClick={() => void request(true)}>
          {cooldown > 0 ? t('verify.resendIn', { s: cooldown }) : t('verify.resend')}
        </button>
        <button type="button" className="btn btn--outline-dark" disabled={busy}
          onClick={() => { setStep('form'); setCode(''); setError(null); setNotice(null) }}>{t('common.cancel')}</button>
      </div>
    </form>}
    {error && <div className="form-error" role="alert">{error}</div>}
    {notice && <div className="form-success" role="status">{notice}</div>}
  </Card>
}

function PasswordSection({ token }: { token: string }) {
  const { t, tApi } = useI18n()
  const [current, setCurrent] = useState('')
  const [next, setNext] = useState('')
  const [confirm, setConfirm] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [done, setDone] = useState(false)
  const checks = checkPassword(next)
  const submit = async (e: FormEvent) => {
    e.preventDefault(); setError(null); setDone(false)
    if (!current) { setError(t('credentials.currentRequired')); return }
    if (isPasswordTooLong(next)) { setError(t('register.err.passwordLong')); return }
    if (!isPasswordValid(next)) { setError(t('register.err.passwordWeak')); return }
    if (next !== confirm) { setError(t('register.err.passwordMismatch')); return }
    setBusy(true)
    try {
      const { res, data } = await post(token, 'password', { current_password: current, new_password: next })
      if (!res.ok) { setError(tApi(data?.detail)); return }
      setCurrent(''); setNext(''); setConfirm(''); setDone(true)
    } catch { setError(t('common.genericError')) } finally { setBusy(false) }
  }
  return <Card icon={<KeyRound size={20} />} title={t('credentials.passwordTitle')}>
    <form className="form" noValidate onSubmit={submit}>
      <div className="field">
        <label className="field__label" htmlFor="owner-current-password">{t('credentials.currentPassword')}</label>
        <input id="owner-current-password" className="field__input" type="password" autoComplete="current-password"
          value={current} onChange={e => setCurrent(e.target.value)} />
      </div>
      <div className="field">
        <label className="field__label" htmlFor="owner-next-password">{t('credentials.newPassword')}</label>
        <input id="owner-next-password" className="field__input" type="password" autoComplete="new-password"
          value={next} onChange={e => setNext(e.target.value)} />
        <ul className="pw-rules" aria-live="polite">
          {PASSWORD_RULES.map(rule => <li key={rule} className={`pw-rules__item${checks[rule] ? ' pw-rules__item--ok' : ''}`}>
            {checks[rule] ? <Check size={12} /> : <X size={12} />} {t(`credentials.rule.${rule}`)}
          </li>)}
        </ul>
      </div>
      <div className="field">
        <label className="field__label" htmlFor="owner-confirm-password">{t('credentials.confirmPassword')}</label>
        <input id="owner-confirm-password" className="field__input" type="password" autoComplete="new-password"
          value={confirm} onChange={e => setConfirm(e.target.value)} />
      </div>
      {error && <div className="form-error" role="alert">{error}</div>}
      {done && <div className="form-success" role="status">{t('credentials.passwordDone')}</div>}
      <button className="btn btn--primary" style={{ width: 'auto', alignSelf: 'flex-start' }} disabled={busy}>{t('credentials.changePassword')}</button>
    </form>
  </Card>
}

export default function OwnerCredentials({ token, email }: { token: string; email?: string }) {
  return <><EmailSection token={token} currentEmail={email} /><PasswordSection token={token} /></>
}
