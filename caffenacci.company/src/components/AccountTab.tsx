import { useEffect, useState, type ReactNode } from 'react'
import { Download, Trash2, AlertTriangle, X, Loader2, ShieldAlert } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { useCountdown } from '../hooks/useCountdown'
import { useDialog } from '../hooks/useDialogs'
import { useCafeSettings } from './CafeSettingsContext'
import { parseUtc } from '../utils/cafeTime'
import OwnerCredentials from './OwnerCredentials'

interface DeleteInfo {
  has_active_access: boolean
  subscription_kind: string | null
  access_until: string | null
}

interface Props {
  token: string
  email?: string
  details?: ReactNode
  /** Wołane po skutecznym usunięciu konta (czyści sesję i przechodzi do logowania). */
  onDeleted: () => void
}

const CONSEQUENCE_KEYS = ['c1', 'c2', 'c3', 'c4', 'c5', 'c6'] as const
const authHeader = (token: string) => ({ Authorization: `Bearer ${token}` })

// ═════════════════════════════════════════════════════════════════════════════
// MODAL USUWANIA — krok 1: hasło, krok 2: kod z e-maila
// ═════════════════════════════════════════════════════════════════════════════

function DeleteAccountModal({ token, info, onClose, onDeleted }: {
  token: string
  info: DeleteInfo | null
  onClose: () => void
  onDeleted: () => void
}) {
  const { t, tApi, locale } = useI18n()
  const { timeZone } = useCafeSettings()
  const [step, setStep] = useState<'password' | 'code'>('password')
  const [password, setPassword] = useState('')
  const [accepted, setAccepted] = useState(false)
  const [code, setCode] = useState('')
  const [email, setEmail] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [cooldown, setCooldown] = useCountdown(0)
  const dlg = useDialog(() => { if (!busy) onClose() })

  const accessUntil = info?.has_active_access && info.access_until
    ? parseUtc(info.access_until).toLocaleDateString(locale, { day: 'numeric', month: 'long', year: 'numeric', timeZone })
    : null

  const requestCode = async () => {
    setError(null)
    if (!password) { setError(t('account.delete.err.password')); return }
    if (!accepted) { setError(t('account.delete.err.accept')); return }
    setBusy(true)
    try {
      const res = await fetch(`${API_URL}/cafe-account/delete/request`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', ...authHeader(token) },
        body: JSON.stringify({ password }),
      })
      const data = await res.json().catch(() => null)
      if (!res.ok) { setError(tApi(data?.detail, 'account.delete.err.request')); return }
      setEmail(data?.email ?? '')
      setCooldown(data?.resend_after_seconds ?? 60)
      setCode('')
      setStep('code')
    } catch {
      setError(t('common.genericError'))
    } finally { setBusy(false) }
  }

  const confirmDelete = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    const digits = code.replace(/\D/g, '')
    if (digits.length !== 6) { setError(t('verify.err.length')); return }
    setBusy(true)
    try {
      const res = await fetch(`${API_URL}/cafe-account/delete/confirm`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', ...authHeader(token) },
        body: JSON.stringify({ code: digits, accept_no_refund: true }),
      })
      if (res.status === 204 || res.ok) { onDeleted(); return }
      const data = await res.json().catch(() => null)
      setError(tApi(data?.detail, 'account.delete.err.confirm'))
    } catch {
      setError(t('common.genericError'))
    } finally { setBusy(false) }
  }

  return (
    <div className="lc-overlay" onClick={e => { if (e.target === e.currentTarget && !busy) onClose() }}>
      <div className="lc-modal" {...dlg.props} style={{ maxWidth: 520 }} aria-label={t('account.delete.modalTitle')}>
        <div className="lc-header" style={{ background: '#5A2323' }}>
          <div>
            <div className="lc-eyebrow" style={{ color: '#F0A0A0' }}>{t('account.delete.eyebrow')}</div>
            <h2 className="lc-title">{t('account.delete.modalTitle')}</h2>
          </div>
          <button type="button" className="me-close" onClick={onClose} disabled={busy} aria-label={t('common.close')}>
            <X size={16} />
          </button>
        </div>

        {step === 'password' ? (
          <form className="lc-body" style={{ alignItems: 'stretch' }} noValidate
            onSubmit={e => { e.preventDefault(); void requestCode() }}>
            <div className="me-label">{t('account.delete.step1')}</div>

            <div className="form-error" style={{ display: 'flex', gap: '0.5rem', alignItems: 'flex-start' }} role="note">
              <AlertTriangle size={16} style={{ flexShrink: 0, marginTop: 2 }} />
              <span>
                <strong>{t('account.delete.noRefund')}</strong>
                {accessUntil && <><br />{t('account.delete.activeUntil', { date: accessUntil })}</>}
              </span>
            </div>

            <div>
              <div className="me-label" style={{ marginBottom: '0.375rem' }}>{t('account.delete.consequences')}</div>
              <ul className="acc-list">
                {CONSEQUENCE_KEYS.map(k => <li key={k}>{t(`account.delete.${k}`)}</li>)}
              </ul>
            </div>

            <div className="field">
              <label className="field__label" htmlFor="acc-del-password">{t('account.delete.password')}</label>
              <input id="acc-del-password" type="password" className="field__input"
                value={password} onChange={e => setPassword(e.target.value)}
                autoComplete="current-password" autoFocus />
            </div>

            <div className="checkbox-field">
              <input type="checkbox" id="acc-del-accept" className="checkbox-field__input"
                checked={accepted} onChange={e => setAccepted(e.target.checked)} />
              <label htmlFor="acc-del-accept" className="checkbox-field__label">{t('account.delete.accept')}</label>
            </div>

            {error && <div className="form-error" role="alert">{error}</div>}

            <div className="lc-footer" style={{ padding: 0, border: 'none' }}>
              <button type="button" className="btn btn--outline-dark" onClick={onClose} disabled={busy}>
                {t('common.cancel')}
              </button>
              <button type="submit" className="btn btn--primary acc-danger-btn"
                disabled={busy || !password || !accepted}>
                {busy ? t('account.delete.sending') : t('account.delete.sendCode')}
              </button>
            </div>
          </form>
        ) : (
          <form className="lc-body" style={{ alignItems: 'stretch' }} noValidate onSubmit={confirmDelete}>
            <div className="me-label">{t('account.delete.step2')}</div>
            <div className="form-success" role="status" translate="no">
              {t('account.delete.codeSent', { email })}
            </div>

            <div className="field">
              <label className="field__label" htmlFor="acc-del-code">{t('account.delete.code')}</label>
              <input id="acc-del-code" className="field__input" value={code}
                onChange={e => setCode(e.target.value.replace(/[^\d\s]/g, '').slice(0, 7))}
                inputMode="numeric" autoComplete="one-time-code" placeholder="123456" dir="ltr" autoFocus
                style={{ letterSpacing: '0.4em', fontFamily: 'monospace', fontSize: '1.25rem', textAlign: 'center' }} />
            </div>

            {error && <div className="form-error" role="alert">{error}</div>}

            <div className="form-switch" style={{ display: 'flex', justifyContent: 'space-between', gap: '1rem', flexWrap: 'wrap' }}>
              <button type="button" className="link-btn" onClick={requestCode} disabled={cooldown > 0 || busy}>
                {cooldown > 0 ? t('account.delete.resendIn', { s: cooldown }) : t('account.delete.resend')}
              </button>
              <button type="button" className="link-btn" disabled={busy}
                onClick={() => { setStep('password'); setError(null) }}>
                {t('account.delete.back')}
              </button>
            </div>

            <div className="lc-footer" style={{ padding: 0, border: 'none' }}>
              <button type="button" className="btn btn--outline-dark" onClick={onClose} disabled={busy}>
                {t('common.cancel')}
              </button>
              <button type="submit" className="btn btn--primary acc-danger-btn"
                disabled={busy || code.replace(/\D/g, '').length !== 6}>
                {busy ? t('account.delete.confirming') : t('account.delete.confirm')}
              </button>
            </div>
          </form>
        )}
      </div>
    </div>
  )
}

// ═════════════════════════════════════════════════════════════════════════════
// MAIN COMPONENT
// ═════════════════════════════════════════════════════════════════════════════

export default function AccountTab({ token, email, onDeleted, details }: Props) {
  const { t, tApi, locale } = useI18n()
  const { timeZone } = useCafeSettings()
  const [info, setInfo] = useState<DeleteInfo | null>(null)
  const [exporting, setExporting] = useState(false)
  const [exportErr, setExportErr] = useState<string | null>(null)
  const [deleteOpen, setDeleteOpen] = useState(false)

  useEffect(() => {
    let cancelled = false
    ;(async () => {
      try {
        const res = await fetch(`${API_URL}/cafe-account/delete/info`, { headers: authHeader(token) })
        if (res.ok && !cancelled) setInfo(await res.json())
      } catch { /* ostrzeżenie o braku zwrotu i tak jest stałe */ }
    })()
    return () => { cancelled = true }
  }, [token])

  const handleExport = async () => {
    setExporting(true); setExportErr(null)
    try {
      const res = await fetch(`${API_URL}/cafe-account/export`, { headers: authHeader(token) })
      if (!res.ok) {
        const data = await res.json().catch(() => null)
        setExportErr(tApi(data?.detail, 'account.export.err'))
        return
      }
      const blob = await res.blob()
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `caffenacci-kawiarnia-${new Date().toISOString().slice(0, 10).replace(/-/g, '')}.json`
      document.body.appendChild(a)
      a.click()
      a.remove()
      setTimeout(() => URL.revokeObjectURL(url), 1000)
    } catch {
      setExportErr(t('account.export.err'))
    } finally { setExporting(false) }
  }

  const accessUntil = info?.has_active_access && info.access_until
    ? parseUtc(info.access_until).toLocaleDateString(locale, { day: 'numeric', month: 'long', year: 'numeric', timeZone })
    : null

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
      {deleteOpen && (
        <DeleteAccountModal token={token} info={info}
          onClose={() => setDeleteOpen(false)} onDeleted={onDeleted} />
      )}

      <div>
        <div className="page-header__eyebrow" style={{ marginBottom: '0.25rem' }}>{t('common.management')}</div>
        <h2 style={{ fontFamily: "'Playfair Display', serif", fontSize: '1.625rem', fontWeight: 600, color: 'var(--text-dark)', letterSpacing: '-0.01em' }}>
          {t('account.title')}
        </h2>
      </div>

      {details}
      <OwnerCredentials token={token} email={email} />

      {/* ── Eksport danych ─────────────────────────────────────────────── */}
      <div className="info-card">
        <div className="info-card__header">
          <span className="info-card__icon"><Download size={20} /></span>
          <h2 className="info-card__title">{t('account.export.title')}</h2>
        </div>
        <div className="info-card__body">
          <p style={{ fontSize: '0.875rem', color: 'var(--text-muted)', lineHeight: 1.6 }}>
            {t('account.export.text')}
          </p>
          {exportErr && <div className="form-error" role="alert">{exportErr}</div>}
          <div>
            <button type="button" className="btn btn--outline-dark"
              style={{ width: 'auto', display: 'inline-flex', alignItems: 'center', gap: '0.5rem' }}
              onClick={handleExport} disabled={exporting}>
              {exporting
                ? <Loader2 size={16} style={{ animation: 'spin 0.9s linear infinite' }} />
                : <Download size={16} />}
              {exporting ? t('account.export.preparing') : t('account.export.button')}
            </button>
          </div>
        </div>
      </div>

      {/* ── Usunięcie konta ────────────────────────────────────────────── */}
      <div className="info-card acc-danger">
        <div className="info-card__header">
          <span className="info-card__icon" style={{ color: 'var(--error)' }}><ShieldAlert size={20} /></span>
          <h2 className="info-card__title" style={{ color: 'var(--error)' }}>{t('account.delete.title')}</h2>
        </div>
        <div className="info-card__body">
          <p style={{ fontSize: '0.875rem', color: 'var(--text-body)', lineHeight: 1.6 }}>
            {t('account.delete.text')}
          </p>
          <div className="form-error" style={{ display: 'flex', gap: '0.5rem', alignItems: 'flex-start' }} role="note">
            <AlertTriangle size={16} style={{ flexShrink: 0, marginTop: 2 }} />
            <span>
              {t('account.delete.noRefund')}
              {accessUntil && <><br />{t('account.delete.activeUntil', { date: accessUntil })}</>}
            </span>
          </div>
          <div>
            <button type="button" className="btn btn--outline-dark"
              style={{ width: 'auto', display: 'inline-flex', alignItems: 'center', gap: '0.5rem', color: 'var(--error)', borderColor: 'rgba(178,59,59,0.45)' }}
              onClick={() => setDeleteOpen(true)}>
              <Trash2 size={16} />
              {t('account.delete.button')}
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
