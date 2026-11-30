import { useState, useEffect } from 'react'
import { QrCode, X } from 'lucide-react'
import QRCode from 'qrcode'
import { API_URL } from '../config'
import { useI18n } from '../i18n/I18nProvider'
import { useDialog } from '../hooks/useDialogs'

interface Props { token: string }

const API = API_URL

export default function LoyaltyCodeButton({ token }: Props) {
  const { t } = useI18n()
  const [code, setCode] = useState<string | null>(null)
  const [qrDataUrl, setQrDataUrl] = useState<string | null>(null)
  const [open, setOpen] = useState(false)
  const [loading, setLoading] = useState(true)
  const dlg = useDialog(() => setOpen(false), open)

  useEffect(() => {
    (async () => {
      try {
        const res = await fetch(`${API}/loyalty/me`, { headers: { Authorization: `Bearer ${token}` } })
        if (res.ok) {
          const data = await res.json()
          setCode(data.loyalty_code)
        }
      } catch { /* ignore */ }
      finally { setLoading(false) }
    })()
  }, [token])

  useEffect(() => {
    if (!code) {
      setQrDataUrl(null)
      return
    }
    let cancelled = false
    QRCode.toDataURL(code, { width: 260, margin: 2 })
      .then(url => { if (!cancelled) setQrDataUrl(url) })
      .catch(() => { if (!cancelled) setQrDataUrl(null) })
    return () => { cancelled = true }
  }, [code])

  if (loading || !code) return null

  return (
    <>
      <button
        type="button"
        className="btn btn--primary"
        style={{ width: '100%', padding: '0.75rem', display: 'inline-flex', alignItems: 'center', justifyContent: 'center', gap: '0.5rem' }}
        onClick={() => setOpen(true)}
      >
        <QrCode size={17} />
        {t('loy.show_code')}
      </button>

      {open && (
        <div className="menu-editor-overlay" onClick={e => { if (e.target === e.currentTarget) setOpen(false) }}>
          <div className="menu-editor" {...dlg.props} style={{ maxWidth: 440, height: 'auto' }}>
            <div className="me-header">
              <div>
                <div className="me-eyebrow">{t('acc.loyalty_title')}</div>
                <h2 className="me-title">{t('loy.your_code')}</h2>
              </div>
              <button className="me-close" type="button" onClick={() => setOpen(false)} aria-label={t('acc.close')}><X size={16} /></button>
            </div>

            <div className="me-body" style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '1.125rem', textAlign: 'center' }}>
              <p style={{ fontSize: '0.875rem', color: 'var(--text-muted)', margin: 0 }}>{t('loy.show_staff')}</p>
              {qrDataUrl && (
                <img
                  src={qrDataUrl}
                  alt={t('loy.qr_alt')}
                  width={240}
                  height={240}
                  style={{
                    width: 'min(240px, 60vw, 42dvh)',
                    height: 'auto',
                    aspectRatio: '1 / 1',
                    borderRadius: 12,
                    border: '1px solid var(--border)',
                    display: 'block',
                  }}
                />
              )}
              <div style={{
                fontFamily: 'monospace',
                fontSize: 'clamp(1.125rem, 4.5vw, 1.5rem)',
                fontWeight: 700,
                letterSpacing: '0.15em',
                color: 'var(--text-dark)',
                background: 'var(--cream)',
                border: '1px solid var(--border)',
                borderRadius: 8,
                padding: '0.65rem 1.25rem',
                maxWidth: '100%',
                overflowWrap: 'anywhere',
              }}>
                {code}
              </div>
            </div>

            <div className="me-footer">
              <button type="button" className="btn btn--outline-dark" onClick={() => setOpen(false)}>{t('acc.close')}</button>
            </div>
          </div>
        </div>
      )}
    </>
  )
}
