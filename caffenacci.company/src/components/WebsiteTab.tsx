import { useState, useEffect, useCallback, useRef } from 'react'
import {
  Palette, SwatchBook, Link as LinkIcon, ExternalLink, Settings, Check, Coffee,
  LayoutDashboard, Sparkles, Clock, Flame, Crown, Factory, GlassWater, Rocket,
  Grid3X3, Wand2, Aperture, Image as ImageIcon, Loader2, Eye, Lock,
  Smartphone, Tablet, Monitor, RefreshCw, QrCode,
} from 'lucide-react'
import { PALETTES } from '../palettes'
import { extractPaletteFromImageUrl } from '../utils/paletteFromImage'
import { API_URL, CUSTOMER_URL } from '../config'
import { ensurePreviewSession } from '../utils/previewToken'
import LanguagesCard, { type LanguagesHandle } from './LanguagesCard'
import CollapsibleCard from './CollapsibleCard'
import SaveBar from './SaveBar'
import { useToast } from './Toast'
import { useUnsavedChanges } from '../hooks/useUnsavedChanges'
import { useI18n } from '../i18n'
import { thumbUrl } from '../utils/imageUrl'
import { checkPaletteContrast } from '../utils/colorContrast'
import QrShareCard from './QrShareCard'

interface Props {
  token: string
  cafeId: string
  cafeName?: string
}

// Musi odpowiadać ALLOWED_TEMPLATES w backend/app/schemas/site.py
type SiteTemplate =
  | 'atelier' | 'classic' | 'modern' | 'magic' | 'usa80s' | 'expressive'
  | 'premium' | 'industrial' | 'glass' | 'futuristic' | 'tiles' | 'bookworm'

const TEMPLATE_ICONS: Record<SiteTemplate, React.ReactNode> = {
  atelier: <Aperture size={20} />,
  classic: <Coffee size={20} />,
  modern: <LayoutDashboard size={20} />,
  magic: <Sparkles size={20} />,
  usa80s: <Clock size={20} />,
  expressive: <Flame size={20} />,
  premium: <Crown size={20} />,
  industrial: <Factory size={20} />,
  glass: <GlassWater size={20} />,
  futuristic: <Rocket size={20} />,
  tiles: <Grid3X3 size={20} />,
  bookworm: <SwatchBook size={20} />,
}

const TEMPLATE_KEYS: SiteTemplate[] = [
  'atelier', 'classic', 'modern', 'magic', 'usa80s', 'expressive',
  'premium', 'industrial', 'glass', 'futuristic', 'tiles', 'bookworm',
]

type Viewport = 'mobile' | 'tablet' | 'desktop'

// width = szerokość "wirtualna", w której strona się renderuje (null = desktop)
const VIEWPORTS: { id: Viewport; width: number | null; icon: React.ReactNode }[] = [
  { id: 'mobile', width: 375, icon: <Smartphone size={16} /> },
  { id: 'tablet', width: 768, icon: <Tablet size={16} /> },
  { id: 'desktop', width: null, icon: <Monitor size={16} /> },
]

const FRAME_H = 720      // wysokość podglądu po przeskalowaniu (px)
const DESKTOP_MIN_W = 1280

interface PublishInfo {
  slug: string | null
  is_published: boolean
  public_path: string | null
}

type CustomPalette = Record<string, string> | null

// ═════════════════════════════════════════════════════════════════════════════
// PODGLĄD — iframe w "wirtualnym" viewporcie, skalowany do szerokości kontenera
// ═════════════════════════════════════════════════════════════════════════════

function PreviewPanel({ src, reloadKey, onRefresh }: { src: string | null; reloadKey: number; onRefresh: () => Promise<boolean> }) {
  const { t } = useI18n()
  const [viewport, setViewport] = useState<Viewport>('desktop')
  const [manual, setManual] = useState(0)
  const [loading, setLoading] = useState(Boolean(src))
  const [stageW, setStageW] = useState(0)
  const stageRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const el = stageRef.current
    if (!el) return
    const update = () => setStageW(el.clientWidth)
    update()
    const ro = new ResizeObserver(update)
    ro.observe(el)
    return () => ro.disconnect()
  }, [])

  useEffect(() => { setLoading(Boolean(src)) }, [reloadKey, src])

  const available = stageW || 320
  const preset = VIEWPORTS.find(v => v.id === viewport)?.width ?? null
  const virtualW = preset ?? Math.max(available, DESKTOP_MIN_W)
  const scale = Math.min(1, available / virtualW)
  const shownW = Math.round(virtualW * scale)

  const refresh = () => {
    setLoading(true)
    void onRefresh().then(ok => {
      if (!ok) setLoading(false)
      setManual(n => n + 1)
    })
  }

  return (
    <>
      <p style={{ fontSize: '0.8125rem', color: 'var(--text-muted)', lineHeight: 1.6 }}>
        {t('website.preview.text')}
      </p>

      <div className="ws-vp" role="group" aria-label={t('website.preview.viewport')}>
        {VIEWPORTS.map(v => (
          <button
            key={v.id}
            type="button"
            className={`res-mode-btn${viewport === v.id ? ' res-mode-btn--active' : ''}`}
            aria-pressed={viewport === v.id}
            title={t(`website.preview.vp.${v.id}`)}
            onClick={() => setViewport(v.id)}
          >
            {v.icon}
            <span className="ws-vp__label">{t(`website.preview.vp.${v.id}`)}</span>
          </button>
        ))}
      </div>

      <div className="ws-stage" ref={stageRef}>
        <div className="ws-refresh-anchor">
          <button
            type="button" className="ws-refresh" onClick={refresh}
            title={t('website.preview.refresh')} aria-label={t('website.preview.refresh')}
          >
            <RefreshCw size={18} className={loading ? 'ws-spin' : undefined} />
          </button>
        </div>

        <div className="ws-frame" style={{ width: shownW, height: FRAME_H }}>
          {src && (
            <iframe
              key={`${reloadKey}-${manual}`}
              src={src}
              title={t('website.preview.iframe')}
              onLoad={() => setLoading(false)}
              style={{
                width: virtualW,
                height: FRAME_H / scale,
                transform: `scale(${scale})`,
              }}
            />
          )}
        </div>
      </div>

      <button
        type="button"
        className="btn btn--outline-dark"
        style={{ width: 'auto', alignSelf: 'flex-start', display: 'inline-flex', alignItems: 'center', gap: '0.5rem' }}
        disabled={!src}
        onClick={() => { if (src) window.open(src, '_blank', 'noopener,noreferrer') }}
      >
        <ExternalLink size={16} />
        {t('website.preview.newTab')}
      </button>
    </>
  )
}

// ═════════════════════════════════════════════════════════════════════════════

export default function WebsiteTab({ token, cafeId, cafeName = '' }: Props) {
  const { t, tApi } = useI18n()
  const toast = useToast()
  const langRef = useRef<LanguagesHandle>(null)

  const [template, setTemplate] = useState<SiteTemplate>('classic')
  const [palette, setPalette] = useState('espresso-gold')
  const [customPaletteVars, setCustomPaletteVars] = useState<CustomPalette>(null)
  const [saved, setSaved] = useState<{ template: SiteTemplate; palette: string; custom: CustomPalette } | null>(null)

  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [langDirty, setLangDirty] = useState(false)
  const [reloadKey, setReloadKey] = useState(0)

  const [logoUrl, setLogoUrl] = useState<string | null>(null)
  const [generatingPalette, setGeneratingPalette] = useState(false)
  const [paletteGenError, setPaletteGenError] = useState<string | null>(null)
  const [previewReady, setPreviewReady] = useState(false)
  const [publishInfo, setPublishInfo] = useState<PublishInfo | null>(null)

  const refreshPreviewSession = useCallback(async (): Promise<boolean> => {
    const ok = await ensurePreviewSession(token)
    setPreviewReady(ok)
    return ok
  }, [token])

  const fetchSettings = useCallback(async () => {
    setLoading(true)
    try {
      const auth = { Authorization: `Bearer ${token}` }
      const [siteRes, profileRes, publishRes, previewOk] = await Promise.all([
        fetch(`${API_URL}/site/settings`, { headers: auth }),
        fetch(`${API_URL}/profile`, { headers: auth }),
        fetch(`${API_URL}/site/publish-status`, { headers: auth }),
        ensurePreviewSession(token),
      ])
      setPreviewReady(previewOk)
      if (siteRes.ok) {
        const data = await siteRes.json()
        setTemplate(data.template)
        setPalette(data.palette)
        setCustomPaletteVars(data.custom_palette ?? null)
        setSaved({ template: data.template, palette: data.palette, custom: data.custom_palette ?? null })
      }
      if (profileRes.ok) setLogoUrl((await profileRes.json()).logo_url ?? null)
      if (publishRes.ok) {
        const pub = await publishRes.json()
        setPublishInfo({ slug: pub.slug, is_published: pub.is_published, public_path: pub.public_path })
      }
    } catch { /* ignore */ }
    finally { setLoading(false) }
  }, [token])

  useEffect(() => { fetchSettings() }, [fetchSettings])

  const refreshPublishInfo = useCallback(async () => {
    try {
      const res = await fetch(`${API_URL}/site/publish-status`, { headers: { Authorization: `Bearer ${token}` } })
      if (res.ok) {
        const pub = await res.json()
        setPublishInfo({ slug: pub.slug, is_published: pub.is_published, public_path: pub.public_path })
      }
    } catch { /* ignore */ }
  }, [token])

  useEffect(() => {
    window.addEventListener('caffenacci:profile-saved', refreshPublishInfo)
    return () => window.removeEventListener('caffenacci:profile-saved', refreshPublishInfo)
  }, [refreshPublishInfo])

  // ── Niezapisane zmiany (motyw + układ + języki) ─────────────────────────

  const siteKey = (s: { template: string; palette: string; custom: CustomPalette }) =>
    JSON.stringify([s.template, s.palette, s.palette === 'custom' ? s.custom : null])
  const siteDirty = !!saved && siteKey(saved) !== siteKey({ template, palette, custom: customPaletteVars })
  const dirty = siteDirty || langDirty
  useUnsavedChanges(dirty)

  const handleGenerateFromLogo = async () => {
    if (!logoUrl) return
    setGeneratingPalette(true)
    setPaletteGenError(null)
    try {
      const vars = await extractPaletteFromImageUrl(thumbUrl(logoUrl, 128))
      setCustomPaletteVars(vars)
      setPalette('custom')
    } catch (err: unknown) {
      setPaletteGenError(tApi(err instanceof Error ? err.message : null, 'website.err.palette'))
    } finally {
      setGeneratingPalette(false)
    }
  }

  const handleSave = async () => {
    if (saving) return
    setSaving(true)
    try {
      if (siteDirty) {
        const res = await fetch(`${API_URL}/site/settings`, {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
          body: JSON.stringify({
            template, palette,
            custom_palette: palette === 'custom' ? customPaletteVars : null,
          }),
        })
        if (!res.ok) {
          const e = await res.json().catch(() => null)
          toast.error(tApi(e?.detail, 'website.err.save'))
          return
        }
        setSaved({ template, palette, custom: palette === 'custom' ? customPaletteVars : null })
      }
      if (langDirty) {
        const ok = (await langRef.current?.save()) ?? true
        if (!ok) return
      }
      toast.success(t('website.saved'))
      await refreshPreviewSession()
      setReloadKey(k => k + 1)          // podgląd odświeża się sam po zapisie
    } catch {
      toast.error(t('common.genericError'))
    } finally { setSaving(false) }
  }

  const handleDiscard = () => {
    if (saved) {
      setTemplate(saved.template)
      setPalette(saved.palette)
      setCustomPaletteVars(saved.custom)
    }
    langRef.current?.discard()
    toast.success(t('profile.discarded'))
  }

  const previewUrl = previewReady ? `${CUSTOMER_URL}/preview/${cafeId}` : null
  const liveUrl = publishInfo?.slug ? `${CUSTOMER_URL}/kawiarnia/${publishInfo.slug}` : null
  const qrShareUrl = liveUrl ? `${liveUrl}?src=qr` : null
  const activePaletteVars = palette === 'custom'
    ? customPaletteVars
    : (PALETTES.find(p => p.key === palette)?.vars ?? null)

  if (loading) {
    return (
      <div className="loading-state">
        <div className="loading-spinner" />
        <p>{t('website.loading')}</p>
      </div>
    )
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
      <div>
        <div className="page-header__eyebrow" style={{ marginBottom: '0.25rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
          <Settings size={16} />
          {t('common.management')}
        </div>
        <h2 style={{ fontFamily: "'Playfair Display', serif", fontSize: '1.625rem', fontWeight: 600, color: 'var(--text-dark)', letterSpacing: '-0.01em' }}>
          {t('website.title')}
        </h2>
      </div>

      <p style={{ fontSize: '0.875rem', color: 'var(--text-muted)', lineHeight: 1.6, maxWidth: '70ch' }}>
        {t('website.intro')}
      </p>

      {/* Adres publiczny */}
      <div style={{
        background: 'var(--surface)', border: '1px solid var(--border-soft)', borderRadius: 'var(--radius-sm)',
        padding: '0.875rem 1.125rem', display: 'flex', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap',
        boxShadow: 'var(--shadow-sm)',
      }}>
        <LinkIcon size={16} style={{ color: 'var(--text-muted)' }} />
        <span style={{ fontSize: '0.8125rem', color: 'var(--text-muted)' }}>{t('website.address')}</span>
        <code translate="no" style={{
          fontSize: '0.8rem', color: 'var(--gold)', background: 'rgba(169,114,47,0.08)',
          borderRadius: 4, padding: '2px 8px', wordBreak: 'break-all',
        }}>
          caffenacci.com{publishInfo?.public_path ?? ''}
        </code>
        {publishInfo?.is_published && liveUrl ? (
          <a href={liveUrl} target="_blank" rel="noreferrer" className="link"
            style={{ fontSize: '0.8125rem', display: 'inline-flex', alignItems: 'center', gap: '0.35rem' }}>
            {t('common.open')} <ExternalLink size={14} />
          </a>
        ) : (
          <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)', display: 'inline-flex', alignItems: 'center', gap: '0.3rem' }}>
            <Lock size={13} />
            {t('website.notPublished')}
          </span>
        )}
      </div>

      <div className="ws-stack">
        <CollapsibleCard id="preview" icon={Eye} title={t('website.preview.title')}>
          <PreviewPanel src={previewUrl} reloadKey={reloadKey} onRefresh={refreshPreviewSession} />
        </CollapsibleCard>

        <CollapsibleCard id="template" icon={Palette} title={t('website.template.title')} defaultOpen>
          <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
            {TEMPLATE_KEYS.map(key => (
              <button
                key={key}
                type="button"
                onClick={() => setTemplate(key)}
                aria-pressed={template === key}
                style={{
                  flex: '1 1 240px', textAlign: 'left', cursor: 'pointer',
                  border: `2px solid ${template === key ? 'var(--gold)' : 'var(--border)'}`,
                  borderRadius: 'var(--radius-md)', padding: '1.25rem 1.125rem',
                  background: template === key ? 'rgba(169,114,47,0.06)' : 'var(--surface-2)',
                  fontFamily: 'inherit', position: 'relative', transition: 'all 0.2s ease',
                }}
              >
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', marginBottom: '0.75rem' }}>
                  <div style={{ color: template === key ? 'var(--gold)' : 'var(--text-muted)', transition: 'color 0.2s ease' }}>
                    {TEMPLATE_ICONS[key]}
                  </div>
                  <div style={{ fontWeight: 700, color: 'var(--text-dark)', fontSize: '1.05rem' }}>
                    {t(`website.tpl.${key}`)}
                  </div>
                  {template === key && <Check size={18} strokeWidth={3} style={{ color: 'var(--gold)', marginLeft: 'auto' }} />}
                </div>
                <div style={{ fontSize: '0.8125rem', color: 'var(--text-muted)', lineHeight: 1.5 }}>
                  {t(`website.tpl.${key}.desc`)}
                </div>
              </button>
            ))}
          </div>
        </CollapsibleCard>

        <CollapsibleCard id="logo-palette" icon={Wand2} title={t('website.logoPalette.title')}>
          <p style={{ fontSize: '0.8125rem', color: 'var(--text-muted)', lineHeight: 1.6 }}>
            {t('website.logoPalette.text')}
          </p>

          <div style={{ display: 'flex', alignItems: 'center', gap: '1.25rem', flexWrap: 'wrap' }}>
            <div style={{
              width: 72, height: 72, borderRadius: '50%', overflow: 'hidden',
              border: '2px solid var(--border)', flexShrink: 0,
              display: 'flex', alignItems: 'center', justifyContent: 'center', background: 'var(--surface-2)',
            }}>
              {logoUrl ? (
                <img src={thumbUrl(logoUrl, 256)} alt={t('website.logoPalette.alt')} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
              ) : (
                <ImageIcon size={24} style={{ opacity: 0.35 }} />
              )}
            </div>

            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
              <button
                type="button"
                className="btn btn--primary"
                style={{ width: 'auto', marginTop: 0, padding: '0.625rem 1.25rem', display: 'inline-flex', alignItems: 'center', gap: '0.5rem' }}
                onClick={handleGenerateFromLogo}
                disabled={!logoUrl || generatingPalette}
              >
                {generatingPalette ? (
                  <><Loader2 size={18} style={{ animation: 'spin 0.9s linear infinite' }} />{t('website.logoPalette.generating')}</>
                ) : (
                  <><Wand2 size={18} />{customPaletteVars ? t('website.logoPalette.regenerate') : t('website.logoPalette.generate')}</>
                )}
              </button>
              {!logoUrl && <span style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>{t('website.logoPalette.needLogo')}</span>}
            </div>
          </div>

          {paletteGenError && <div className="form-error">{paletteGenError}</div>}

          {customPaletteVars && (
            <div style={{
              border: `2px solid ${palette === 'custom' ? 'var(--gold)' : 'var(--border)'}`,
              borderRadius: 'var(--radius-md)', padding: '1rem 1.125rem',
              background: palette === 'custom' ? 'rgba(169,114,47,0.06)' : 'var(--surface-2)',
            }}>
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap', gap: '0.75rem' }}>
                <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem' }}>
                  <div style={{ display: 'flex', gap: '4px' }}>
                    {[customPaletteVars['--espresso'], customPaletteVars['--gold'], customPaletteVars['--parchment']].map((c, i) => (
                      <span key={i} style={{ width: 22, height: 22, borderRadius: '50%', background: c, border: '1px solid rgba(0,0,0,0.1)' }} />
                    ))}
                  </div>
                  <span style={{ fontSize: '0.875rem', fontWeight: 600, color: 'var(--text-dark)' }}>{t('website.logoPalette.yours')}</span>
                </div>
                <button type="button" className="btn btn--outline-dark btn--sm"
                  style={{ width: 'auto', display: 'inline-flex', alignItems: 'center', gap: '0.4rem' }}
                  onClick={() => setPalette('custom')}>
                  {palette === 'custom' ? (<><Check size={15} /> {t('website.logoPalette.selected')}</>) : t('website.logoPalette.use')}
                </button>
              </div>
              {(() => {
                const c = checkPaletteContrast(customPaletteVars['--gold'], customPaletteVars['--gold-hover'], customPaletteVars['--cream'], customPaletteVars['--surface'])
                return (
                  <div style={{ marginTop: '0.65rem', fontSize: '0.75rem', color: c.passes ? 'var(--text-muted)' : '#A12622' }}>
                    {t('website.palette.contrast')}: {t('website.palette.goldText')} {c.text.toFixed(2)}:1 · {t('website.palette.whiteButtonText')} {c.hoverButton.toFixed(2)}:1 ({c.passes ? 'AA' : t('website.palette.failsAA')})
                  </div>
                )
              })()}
            </div>
          )}
        </CollapsibleCard>

        <CollapsibleCard id="palette" icon={SwatchBook} title={t('website.palette.title')}>
          <p style={{ fontSize: '0.8125rem', color: 'var(--text-muted)' }}>{t('website.palette.text')}</p>
          <div style={{ display: 'flex', gap: '0.875rem', flexWrap: 'wrap' }}>
            {PALETTES.map(p => {
              const label = t(`palette.${p.key}`)
              const c = checkPaletteContrast(p.vars['--gold'], p.vars['--gold-hover'], p.vars['--cream'], p.vars['--surface'])
              return (
                <button
                  key={p.key}
                  type="button"
                  onClick={() => setPalette(p.key)}
                  title={label}
                  style={{
                    cursor: 'pointer',
                    border: `2px solid ${palette === p.key ? 'var(--gold)' : 'var(--border)'}`,
                    borderRadius: 'var(--radius-md)', padding: '0.75rem',
                    background: 'var(--surface-2)', width: 140, fontFamily: 'inherit',
                    display: 'flex', flexDirection: 'column', alignItems: 'center', gap: '0.5rem',
                  }}
                >
                  <div style={{ display: 'flex', gap: '4px' }}>
                    {[p.vars['--espresso'], p.vars['--gold'], p.vars['--parchment']].map((col, i) => (
                      <span key={i} style={{ width: 20, height: 20, borderRadius: '50%', background: col, border: '1px solid rgba(0,0,0,0.1)' }} />
                    ))}
                  </div>
                  <span style={{ fontSize: '0.75rem', fontWeight: 600, color: 'var(--text-dark)', textAlign: 'center', display: 'flex', alignItems: 'center', gap: '0.35rem' }}>
                    {label}
                    {palette === p.key && <Check size={15} strokeWidth={3} style={{ color: 'var(--gold)' }} />}
                  </span>
                  <span style={{ fontSize: '0.625rem', color: c.passes ? 'var(--text-muted)' : '#A12622' }}>
                    {c.text.toFixed(1)}:1 · {c.hoverButton.toFixed(1)}:1 {c.passes ? 'AA' : '⚠'}
                  </span>
                </button>
              )
            })}
          </div>
        </CollapsibleCard>

        <LanguagesCard ref={langRef} token={token} onDirtyChange={setLangDirty} />

        {qrShareUrl && (
          <CollapsibleCard id="qr-code" icon={QrCode} title={t('qr.cardTitle')}>
            <QrShareCard
              shareUrl={qrShareUrl}
              cafeName={cafeName}
              logoUrl={logoUrl ? thumbUrl(logoUrl, 256) : null}
              paletteVars={activePaletteVars}
              isPublished={publishInfo?.is_published}
              defaultOpenDesigner
              embedded
            />
          </CollapsibleCard>
        )}
      </div>

      {dirty && <SaveBar saving={saving} onSave={() => void handleSave()} onDiscard={handleDiscard} />}
    </div>
  )
}
