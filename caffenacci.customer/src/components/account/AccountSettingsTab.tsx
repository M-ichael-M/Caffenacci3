import { useCallback, useEffect, useState } from 'react'
import { Phone, Mail, KeyRound, Download, Trash2, Check, X } from 'lucide-react'
import type { ReactNode } from 'react'
import { API_URL } from '../../config'
import { useI18n } from '../../i18n/I18nProvider'
import { apiErrorText } from '../../i18n/apiError'
import { useCooldown } from '../../hooks/useCooldown'
import PhoneField from '../PhoneField'
import { buildPhone, detectRegion, parseInternational } from '../../utils/phone'
import {
  PASSWORD_RULES, checkPassword, isPasswordTooLong, isPasswordValid, isValidEmail,
} from '../../utils/validation'

interface Props { token: string; onAccountDeleted: () => void }
interface Profile { email: string; phone: string | null }

async function api(token: string, path: string, method: string, body?: unknown) {
  const res = await fetch(`${API_URL}/client-account${path}`, {
    method,
    headers: { Authorization: `Bearer ${token}`, ...(body !== undefined ? { 'Content-Type': 'application/json' } : {}) },
    body: body !== undefined ? JSON.stringify(body) : undefined,
  })
  const data = await res.json().catch(() => null)
  return { res, data }
}

function Section({ icon, title, children }: { icon: ReactNode; title: string; children: ReactNode }) {
  return (
    <div className="info-card">
      <div className="info-card__header">
        <span className="info-card__icon">{icon}</span>
        <h2 className="info-card__title">{title}</h2>
      </div>
      <div className="info-card__body">{children}</div>
    </div>
  )
}

const btn = { width: 'auto', marginTop: 0, alignSelf: 'flex-start' } as const

// ── Telefon ─────────────────────────────────────────────────────────────────
function PhoneSection({ token, profile, onSaved }: { token: string; profile: Profile; onSaved: (p: string | null) => void }) {
  const { t, language } = useI18n()
  const initial = profile.phone ? parseInternational(profile.phone) : null
  const [country, setCountry] = useState(initial?.country ?? detectRegion())
  const [national, setNational] = useState(initial?.national ?? '')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [ok, setOk] = useState(false)

  const save = async () => {
    setError(null); setOk(false)
    const phone = national ? buildPhone(country, national) : null
    if (national && !phone) { setError(t('reg.err_phone')); return }
    setBusy(true)
    try {
      const { res, data } = await api(token, '/phone', 'PUT', { phone })
      if (!res.ok) { setError(apiErrorText(data?.detail, t, 'set.err_generic')); return }
      onSaved(data.phone ?? null); setOk(true)
    } catch { setError(t('reg.err_unexpected')) } finally { setBusy(false) }
  }

  return (
    <Section icon={<Phone size={18} />} title={t('set.phone_title')}>
      <PhoneField
        id="set-phone" label={profile.phone ? t('set.phone_label') : t('set.phone_add')}
        country={country} national={national} locale={language.locale}
        labels={{ country: t('reg.phone_country'), search: t('reg.phone_search'), noResults: t('reg.phone_none') }}
        placeholder={t('reg.phone_ph')} error={error ?? undefined}
        onChange={(c, n) => { setCountry(c); setNational(n); setError(null); setOk(false) }}
      />
      <p className="field__hint">{t('set.phone_hint')}</p>
      {error && <div className="form-error" role="alert">{error}</div>}
      {ok && <div className="form-success" role="status">{t('set.saved')}</div>}
      <button type="button" className="btn btn--primary" style={btn} disabled={busy} onClick={save}>
        {national ? t('set.save') : t('set.phone_remove')}
      </button>
    </Section>
  )
}

// ── E-mail ──────────────────────────────────────────────────────────────────
function EmailSection({ token, profile, onChanged }: { token: string; profile: Profile; onChanged: (e: string) => void }) {
  const { t } = useI18n()
  const [step, setStep] = useState<'form' | 'code'>('form')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [code, setCode] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [info, setInfo] = useState<string | null>(null)
  const [done, setDone] = useState(false)
  const cooldown = useCooldown(0)

  const request = async (resend = false) => {
    setError(null); setInfo(null)
    const clean = email.trim().toLowerCase()
    if (!isValidEmail(clean)) { setError(t('reg.err_email')); return }
    if (!password) { setError(t('set.err_password_required')); return }
    setBusy(true)
    try {
      const { res, data } = await api(token, '/email/request', 'POST', { email: clean, password })
      if (res.status === 429) {
        const wait = Number(res.headers.get('Retry-After')) || 60
        cooldown.start(wait); setError(t('verify.err_cooldown', { seconds: wait })); return
      }
      if (!res.ok) { setError(apiErrorText(data?.detail, t, 'set.err_generic')); return }
      setEmail(clean); cooldown.start(data?.resend_after_seconds ?? 60)
      if (resend) { setCode(''); setInfo(t('verify.resent')) }
      setStep('code'); setDone(false)
    } catch { setError(t('reg.err_unexpected')) } finally { setBusy(false) }
  }

  const confirm = async () => {
    setError(null)
    if (code.length !== 6) { setError(t('verify.err_code_format')); return }
    setBusy(true)
    try {
      const { res, data } = await api(token, '/email/confirm', 'POST', { email, code })
      if (!res.ok) { setError(apiErrorText(data?.detail, t, 'verify.err_generic')); return }
      onChanged(data.email)
      setStep('form'); setEmail(''); setPassword(''); setCode(''); setInfo(null); setDone(true)
    } catch { setError(t('reg.err_unexpected')) } finally { setBusy(false) }
  }

  return (
    <Section icon={<Mail size={18} />} title={t('set.email_title')}>
      <p className="field__hint">{t('set.email_current', { email: profile.email })}</p>
      {done && <div className="form-success" role="status">{t('set.email_done')}</div>}

      {step === 'form' ? (
        <>
          <div className="field">
            <label className="field__label" htmlFor="set-new-email">{t('set.email_new')}</label>
            <input id="set-new-email" type="email" className="field__input" value={email}
              onChange={e => setEmail(e.target.value)} autoComplete="email" maxLength={254} />
          </div>
          <div className="field">
            <label className="field__label" htmlFor="set-email-pw">{t('set.current_password')}</label>
            <input id="set-email-pw" type="password" className="field__input" value={password}
              onChange={e => setPassword(e.target.value)} autoComplete="current-password" />
          </div>
          {error && <div className="form-error" role="alert">{error}</div>}
          <button type="button" className="btn btn--primary" style={btn} disabled={busy} onClick={() => request()}>
            {t('set.email_send')}
          </button>
        </>
      ) : (
        <>
          <p className="field__hint">{t('set.email_sent', { email })}</p>
          <div className="field">
            <label className="field__label" htmlFor="set-email-code">{t('verify.code')}</label>
            <input id="set-email-code" type="text" inputMode="numeric" autoComplete="one-time-code" dir="ltr"
              className="field__input" style={{ letterSpacing: '0.4em', fontSize: '1.25rem', textAlign: 'center' }}
              value={code} onChange={e => setCode(e.target.value.replace(/\D/g, '').slice(0, 6))} placeholder="······" autoFocus />
          </div>
          {error && <div className="form-error" role="alert">{error}</div>}
          {info && <div className="form-success" role="status">{info}</div>}
          <div style={{ display: 'flex', gap: '0.75rem', flexWrap: 'wrap' }}>
            <button type="button" className="btn btn--primary" style={btn} disabled={busy || code.length !== 6} onClick={confirm}>
              {t('set.email_confirm')}
            </button>
            <button type="button" className="btn btn--outline-dark" disabled={busy || cooldown.left > 0} onClick={() => request(true)}>
              {cooldown.left > 0 ? t('verify.resend_in', { seconds: cooldown.left }) : t('verify.resend')}
            </button>
            <button type="button" className="btn btn--outline-dark" onClick={() => { setStep('form'); setError(null); setInfo(null) }}>
              {t('common.cancel')}
            </button>
          </div>
        </>
      )}
    </Section>
  )
}

// ── Hasło ───────────────────────────────────────────────────────────────────
function PasswordSection({ token }: { token: string }) {
  const { t } = useI18n()
  const [current, setCurrent] = useState('')
  const [next, setNext] = useState('')
  const [confirm, setConfirm] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [ok, setOk] = useState(false)
  const checks = checkPassword(next)

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setError(null); setOk(false)
    if (!current) { setError(t('set.err_password_required')); return }
    if (isPasswordTooLong(next)) { setError(t('reg.err_password_long')); return }
    if (!isPasswordValid(next)) { setError(t('reg.err_password_weak')); return }
    if (next !== confirm) { setError(t('reg.err_password_mismatch')); return }
    setBusy(true)
    try {
      const { res, data } = await api(token, '/password', 'POST', { current_password: current, new_password: next })
      if (!res.ok) { setError(apiErrorText(data?.detail, t, 'set.err_generic')); return }
      setCurrent(''); setNext(''); setConfirm(''); setOk(true)
    } catch { setError(t('reg.err_unexpected')) } finally { setBusy(false) }
  }

  return (
    <Section icon={<KeyRound size={18} />} title={t('set.pw_title')}>
      <form onSubmit={submit} className="form" noValidate>
        <div className="field">
          <label className="field__label" htmlFor="set-pw-cur">{t('set.current_password')}</label>
          <input id="set-pw-cur" type="password" className="field__input" value={current}
            onChange={e => setCurrent(e.target.value)} autoComplete="current-password" />
        </div>
        <div className="field">
          <label className="field__label" htmlFor="set-pw-new">{t('set.pw_new')}</label>
          <input id="set-pw-new" type="password" className="field__input" value={next}
            onChange={e => setNext(e.target.value)} autoComplete="new-password" />
          <ul className="pw-rules" aria-live="polite">
            {PASSWORD_RULES.map(r => (
              <li key={r} className={`pw-rules__item${checks[r] ? ' pw-rules__item--ok' : ''}`}>
                {checks[r] ? <Check size={12} /> : <X size={12} />} {t(`reg.pw_${r}`)}
              </li>
            ))}
          </ul>
        </div>
        <div className="field">
          <label className="field__label" htmlFor="set-pw-conf">{t('set.pw_confirm')}</label>
          <input id="set-pw-conf" type="password" className="field__input" value={confirm}
            onChange={e => setConfirm(e.target.value)} autoComplete="new-password" />
        </div>
        {error && <div className="form-error" role="alert">{error}</div>}
        {ok && <div className="form-success" role="status">{t('set.pw_done')}</div>}
        <button type="submit" className="btn btn--primary" style={btn} disabled={busy}>{t('set.pw_submit')}</button>
      </form>
    </Section>
  )
}

// ── Eksport danych ──────────────────────────────────────────────────────────
function ExportSection({ token }: { token: string }) {
  const { t } = useI18n()
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const download = async () => {
    setBusy(true); setError(null)
    try {
      const res = await fetch(`${API_URL}/client-account/export`, { headers: { Authorization: `Bearer ${token}` } })
      if (!res.ok) throw new Error()
      const url = URL.createObjectURL(await res.blob())
      const a = document.createElement('a')
      a.href = url
      a.download = `caffenacci-dane-${new Date().toISOString().slice(0, 10)}.json`
      document.body.appendChild(a); a.click(); a.remove()
      URL.revokeObjectURL(url)
    } catch { setError(t('set.export_err')) } finally { setBusy(false) }
  }

  return (
    <Section icon={<Download size={18} />} title={t('set.export_title')}>
      <p className="field__hint">{t('set.export_desc')}</p>
      {error && <div className="form-error" role="alert">{error}</div>}
      <button type="button" className="btn btn--outline-dark" disabled={busy} onClick={download}>
        {busy ? t('set.export_busy') : t('set.export_btn')}
      </button>
    </Section>
  )
}

// ── Usunięcie konta ─────────────────────────────────────────────────────────
function DeleteSection({ token, onDeleted }: { token: string; onDeleted: () => void }) {
  const { t } = useI18n()
  const [open, setOpen] = useState(false)
  const [password, setPassword] = useState('')
  const [understood, setUnderstood] = useState(false)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const submit = async () => {
    setError(null)
    if (!password) { setError(t('set.err_password_required')); return }
    setBusy(true)
    try {
      const { res, data } = await api(token, '/delete', 'POST', { password })
      if (!res.ok) { setError(apiErrorText(data?.detail, t, 'set.err_generic')); return }
      onDeleted()
    } catch { setError(t('reg.err_unexpected')) } finally { setBusy(false) }
  }

  return (
    <Section icon={<Trash2 size={18} />} title={t('set.del_title')}>
      <p className="field__hint">{t('set.del_desc')}</p>
      {!open ? (
        <button type="button" className="btn btn--outline-dark"
          style={{ color: 'var(--error)', borderColor: 'rgba(184,50,50,0.4)' }} onClick={() => setOpen(true)}>
          {t('set.del_open')}
        </button>
      ) : (
        <div className="res-table-row" style={{ display: 'flex', flexDirection: 'column', gap: '0.875rem' }}>
          <div className="form-error" role="alert">{t('set.del_warning')}</div>
          <div className="field">
            <label className="field__label" htmlFor="set-del-pw">{t('set.current_password')}</label>
            <input id="set-del-pw" type="password" className="field__input" value={password}
              onChange={e => setPassword(e.target.value)} autoComplete="current-password" />
          </div>
          <div className="checkbox-field">
            <input id="set-del-ok" type="checkbox" className="checkbox-field__input"
              checked={understood} onChange={e => setUnderstood(e.target.checked)} />
            <label htmlFor="set-del-ok" className="checkbox-field__label">{t('set.del_understand')}</label>
          </div>
          {error && <div className="form-error" role="alert">{error}</div>}
          <div style={{ display: 'flex', gap: '0.75rem', flexWrap: 'wrap' }}>
            <button type="button" className="btn btn--primary" disabled={busy || !understood || !password}
              style={{ ...btn, background: 'var(--error)' }} onClick={submit}>
              {busy ? t('set.del_busy') : t('set.del_btn')}
            </button>
            <button type="button" className="btn btn--outline-dark"
              onClick={() => { setOpen(false); setPassword(''); setUnderstood(false); setError(null) }}>
              {t('common.cancel')}
            </button>
          </div>
        </div>
      )}
    </Section>
  )
}

// ── Zakładka ────────────────────────────────────────────────────────────────
export default function AccountSettingsTab({ token, onAccountDeleted }: Props) {
  const { t } = useI18n()
  const [profile, setProfile] = useState<Profile | null>(null)
  const [failed, setFailed] = useState(false)

  const load = useCallback(async () => {
    try {
      const res = await fetch(`${API_URL}/client-auth/me`, { headers: { Authorization: `Bearer ${token}` } })
      if (!res.ok) throw new Error()
      const d = await res.json()
      setProfile({ email: d.email, phone: d.phone ?? null })
    } catch { setFailed(true) }
  }, [token])

  useEffect(() => { void load() }, [load])

  if (failed) return <div className="form-error" role="alert">{t('set.err_generic')}</div>
  if (!profile) {
    return <div className="loading-state"><div className="loading-spinner" /><p>{t('set.loading')}</p></div>
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
      <div>
        <div className="page-header__eyebrow">{t('acc.eyebrow')}</div>
        <h1 className="page-header__title" style={{ fontSize: '1.625rem' }}>{t('set.title')}</h1>
      </div>
      <div className="dashboard-grid">
        <PhoneSection token={token} profile={profile} onSaved={phone => setProfile(p => p && { ...p, phone })} />
        <EmailSection token={token} profile={profile} onChanged={email => setProfile(p => p && { ...p, email })} />
        <PasswordSection token={token} />
        <ExportSection token={token} />
        <DeleteSection token={token} onDeleted={onAccountDeleted} />
      </div>
    </div>
  )
}