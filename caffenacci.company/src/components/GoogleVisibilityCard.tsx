import { useEffect, useState } from 'react'
import { Globe, Copy, Check, ExternalLink, CircleCheck, Circle, ChevronLeft, ChevronRight, Camera, Users, Music2, Link2, Info } from 'lucide-react'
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
  const [active, setActive] = useState(0)
  const [copied, setCopied] = useState<string | null>(null)

  useEffect(() => {
    queueMicrotask(() => {
      try { setDone(JSON.parse(localStorage.getItem(storeKey) ?? '{}')) } catch { /* ignore */ }
    })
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

  const tg = TARGETS[active]
  const link = urlFor(tg.tagged)
  const linked = inProfile(tg.key)
  const move = (step: number) => setActive(i => (i + step + TARGETS.length) % TARGETS.length)
  const icons = [Globe, Camera, Users, Music2]
  const PlatformIcon = icons[active]

  return (
    <section className="gv-card">
      <header className="info-card__header">
        <span className="info-card__icon"><Globe size={20} /></span>
        <h2 className="info-card__title">{t('gv.title')}</h2>
      </header>
      <div className="gv-card__body">
        <p className="gv-card__intro">{t('gv.intro')}</p>
      {!isPublished && <div className="form-error">{t('gv.notPublished')}</div>}
      <div className="gv-card__switcher">
        <button type="button" className="gv-card__arrow" onClick={() => move(-1)} aria-label={t('gv.prev')}><ChevronLeft size={18} /></button>
        <div className="gv-card__profiles">
          {TARGETS.map((target, index) => {
            const Icon = icons[index]
            return <button key={target.key} type="button" className="gv-card__profile" aria-pressed={active === index} aria-label={t(`gv.p.${target.key}`)} onClick={() => setActive(index)} title={t(`gv.p.${target.key}`)}>
              <Icon size={17} /><span>{target.key === 'google' ? 'Google' : t(`gv.p.${target.key}`)}</span>
            </button>
          })}
        </div>
        <button type="button" className="gv-card__arrow" onClick={() => move(1)} aria-label={t('gv.next')}><ChevronRight size={18} /></button>
      </div>
      <div className="gv-card__content">
        <div className="gv-card__platform" aria-live="polite">
          <span className="gv-card__platform-icon"><PlatformIcon size={22} /></span>
          <div>
            <h3>{t(`gv.p.${tg.key}`)}</h3>
            <p>{t(`gv.p.${tg.key}.hint`)}</p>
          </div>
        </div>
        <div className="gv-card__linkbox">
          <Link2 size={17} />
          <code translate="no">{link}</code>
          <button type="button" className="gv-card__copy" onClick={() => copy(tg.key, link)}>
            {copied === tg.key ? <Check size={16} /> : <Copy size={16} />}
            {copied === tg.key ? t('gv.copied') : t('gv.copy')}
          </button>
          <a className="gv-card__open" href={tg.open} target="_blank" rel="noreferrer">{t('gv.open')} <ExternalLink size={15} /></a>
        </div>
        <div className="gv-card__checks">
          <label><input type="checkbox" checked={!!done[tg.key]} onChange={e => toggleDone(tg.key, e.target.checked)} /> {t('gv.check.backlink')}</label>
          <span className={linked ? 'gv-card__status gv-card__status--linked' : 'gv-card__status'}>
            {linked ? <CircleCheck size={15} /> : <Circle size={15} />}
            {linked ? t('gv.check.sameAs.on') : t('gv.check.sameAs.off')}
          </span>
        </div>
      </div>
      <details className="gv-card__note">
        <summary><Info size={15} /> {t('gv.details')}</summary>
        <p>{t('gv.note')}</p>
      </details>
      </div>
    </section>
  )
}
