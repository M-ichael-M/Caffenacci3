import { useEffect, useState } from 'react'
import { MapPin, Copy, Check, ExternalLink, CircleCheck, Circle } from 'lucide-react'
import { API_URL, CUSTOMER_URL } from '../config'
import { useI18n } from '../i18n'

interface Props {
  token: string
  cafeId: string
  slug: string | null
  isPublished: boolean
}

interface Social { platform: string; url: string }

const TARGETS = [
  { key: 'google',    open: 'https://business.google.com/', tagged: false },
  { key: 'instagram', open: 'https://www.instagram.com/accounts/edit/', tagged: true },
  { key: 'facebook',  open: 'https://www.facebook.com/', tagged: true },
  { key: 'tiktok',    open: 'https://www.tiktok.com/', tagged: true },
] as const

export default function GoogleVisibilityCard({ token, cafeId, slug, isPublished }: Props) {
  const { t } = useI18n()
  const storeKey = `caffenacci_gv_done_${cafeId}`
  const [socials, setSocials] = useState<Social[]>([])
  const [done, setDone] = useState<Record<string, boolean>>({})
  const [copied, setCopied] = useState<string | null>(null)

  useEffect(() => {
    try { setDone(JSON.parse(localStorage.getItem(storeKey) ?? '{}')) } catch { /* ignore */ }
  }, [storeKey])

  useEffect(() => {
    const load = async () => {
      try {
        const res = await fetch(`${API_URL}/profile`, { headers: { Authorization: `Bearer ${token}` } })
        if (res.ok) setSocials((await res.json()).social_links ?? [])
      } catch { /* ignore */ }
    }
    void load()
    window.addEventListener('caffenacci:profile-saved', load)
    return () => window.removeEventListener('caffenacci:profile-saved', load)
  }, [token])

  if (!slug) return null

  const base = `${CUSTOMER_URL}/kawiarnia/${slug}`
  const urlFor = (tagged: boolean) => (tagged ? `${base}?src=social` : base)

  const toggleDone = (key: string, v: boolean) => {
    const next = { ...done, [key]: v }
    setDone(next)
    try { localStorage.setItem(storeKey, JSON.stringify(next)) } catch { /* ignore */ }
  }

  const copy = async (key: string, text: string) => {
    try {
      await navigator.clipboard.writeText(text)
      setCopied(key)
      setTimeout(() => setCopied(c => (c === key ? null : c)), 2000)
    } catch { /* ignore */ }
  }

  const inProfile = (platform: string) =>
    socials.some(s => s.platform === platform && s.url.trim() !== '')

  return (
    <div className="info-card">
      <div className="info-card__header">
        <span className="info-card__icon"><MapPin size={20} /></span>
        <h2 className="info-card__title">{t('gv.title')}</h2>
      </div>
      <div className="info-card__body">
        <p style={{ fontSize: '0.875rem', color: 'var(--text-muted)', lineHeight: 1.6 }}>{t('gv.intro')}</p>

        {!isPublished && <div className="form-error">{t('gv.notPublished')}</div>}

        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
          {TARGETS.map(tg => {
            const link = urlFor(tg.tagged)
            const linked = inProfile(tg.key)
            return (
              <div key={tg.key} className="res-table-row"
                style={tg.key === 'google' ? { borderColor: 'var(--gold)' } : undefined}>
                <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: '0.75rem', flexWrap: 'wrap' }}>
                  <div style={{ fontWeight: 600, color: 'var(--text-dark)', fontSize: '0.9375rem' }} translate="no">
                    {t(`gv.p.${tg.key}`)}
                    {tg.key === 'google' && (
                      <span className="pf-badge pf-badge--warn" style={{ marginLeft: '0.5rem' }}>{t('gv.priority')}</span>
                    )}
                  </div>
                  <div style={{ display: 'flex', gap: '0.5rem' }}>
                    <button type="button" className="btn btn--outline-dark btn--sm"
                      style={{ width: 'auto', display: 'inline-flex', gap: '0.4rem', alignItems: 'center' }}
                      onClick={() => copy(tg.key, link)}>
                      {copied === tg.key ? <><Check size={14} /> {t('gv.copied')}</> : <><Copy size={14} /> {t('gv.copy')}</>}
                    </button>
                    <a href={tg.open} target="_blank" rel="noreferrer" className="btn btn--outline-dark btn--sm"
                      style={{ width: 'auto', display: 'inline-flex', gap: '0.4rem', alignItems: 'center' }}>
                      {t('gv.open')} <ExternalLink size={13} />
                    </a>
                  </div>
                </div>

                <p style={{ fontSize: '0.8125rem', color: 'var(--text-muted)', lineHeight: 1.55, margin: '0.5rem 0' }}>
                  {t(`gv.p.${tg.key}.hint`)}
                </p>
                <code translate="no" style={{ fontSize: '0.75rem', color: 'var(--gold)', background: 'rgba(169,114,47,0.08)', borderRadius: 4, padding: '2px 8px', wordBreak: 'break-all' }}>
                  {link}
                </code>

                <div style={{ display: 'flex', gap: '1.25rem', flexWrap: 'wrap', marginTop: '0.75rem', fontSize: '0.8125rem' }}>
                  <label style={{ display: 'inline-flex', alignItems: 'center', gap: '0.4rem', cursor: 'pointer', color: 'var(--text-dark)' }}>
                    <input type="checkbox" checked={!!done[tg.key]} onChange={e => toggleDone(tg.key, e.target.checked)} />
                    {t('gv.check.backlink')}
                  </label>
                  <span style={{ display: 'inline-flex', alignItems: 'center', gap: '0.4rem', color: linked ? 'var(--success)' : 'var(--text-muted)' }}>
                    {linked ? <CircleCheck size={15} /> : <Circle size={15} />}
                    {linked ? t('gv.check.sameAs.on') : t('gv.check.sameAs.off')}
                  </span>
                </div>
              </div>
            )
          })}
        </div>

        <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', lineHeight: 1.55 }}>{t('gv.note')}</p>
      </div>
    </div>
  )
}