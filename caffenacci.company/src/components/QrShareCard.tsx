import { useEffect, useMemo, useState } from 'react'
import {
  Check, Copy, Download, FileCode2, FileImage, Lock, Printer, QrCode, ChevronDown, ChevronUp,
} from 'lucide-react'
import { useI18n } from '../i18n'
import {
  buildPrintableCardHtml,
  colorsFromPaletteVars,
  DEFAULT_QR_COLORS,
  downloadDataUrl,
  downloadSvgString,
  exportA6CardPng,
  loadLogoAsDataUrl,
  makeQrPngDataUrl,
  makeQrSvg,
  prettyDisplayUrl,
  printHtmlDocument,
  safeSlugFromUrl,
  type QrBrandColors,
  type QrCardOptions,
  type QrCardStyle,
  type QrPrintLayout,
} from '../utils/qrExport'

const SHARE_SOURCES = ['qr', 'flyer', 'nfc', 'newsletter', 'social'] as const
type ShareSource = typeof SHARE_SOURCES[number]

type PresetId = 'all' | 'menu' | 'order' | 'reserve' | 'review'
const PRESETS: PresetId[] = ['all', 'menu', 'order', 'reserve', 'review']
const STYLES: QrCardStyle[] = ['classic', 'minimal', 'dark-header']
const LAYOUTS: QrPrintLayout[] = ['a6', 'a4-2up', 'tent']

interface Props {
  shareUrl: string
  cafeName: string
  logoUrl?: string | null
  paletteVars?: Record<string, string> | null
  isPublished?: boolean
  defaultOpenDesigner?: boolean
  embedded?: boolean
}

export default function QrShareCard({
  shareUrl,
  cafeName,
  logoUrl = null,
  paletteVars = null,
  isPublished,
  defaultOpenDesigner = false,
  embedded = false,
}: Props) {
  const { t, lang } = useI18n()
  const [src, setSrc] = useState<ShareSource>('qr')
  const [copied, setCopied] = useState(false)
  const [designerOpen, setDesignerOpen] = useState(defaultOpenDesigner)

  // Card customization state (null = follow active preset & UI language)
  const [preset, setPreset] = useState<PresetId>('all')
  const [headlineOverride, setHeadlineOverride] = useState<string | null>(null)
  const [subtitleOverride, setSubtitleOverride] = useState<string | null>(null)
  const [scanHintOverride, setScanHintOverride] = useState<string | null>(null)
  const [style, setStyle] = useState<QrCardStyle>('classic')
  const [layout, setLayout] = useState<QrPrintLayout>('a6')
  const [showLogo, setShowLogo] = useState(true)
  const [showUrl, setShowUrl] = useState(true)

  const headline = headlineOverride ?? t(`qr.preset.${preset}.headline`)
  const subtitle = subtitleOverride ?? t(`qr.preset.${preset}.subtitle`)
  const scanHint = scanHintOverride ?? t('qr.card.scanHintDefault')

  // Generated QR preview SVG + busy state
  const [qrSvg, setQrSvg] = useState<string>('')
  const [busy, setBusy] = useState<null | 'png' | 'svg' | 'print' | 'card-png'>(null)
  const [error, setError] = useState<string | null>(null)

  const link = useMemo(() => {
    try {
      const u = new URL(shareUrl)
      u.searchParams.set('src', src)
      return u.toString()
    } catch {
      return shareUrl
    }
  }, [shareUrl, src])

  const displayUrl = useMemo(() => prettyDisplayUrl(link), [link])
  const slug = useMemo(() => safeSlugFromUrl(link), [link])
  const colors: QrBrandColors = useMemo(
    () => (paletteVars ? colorsFromPaletteVars(paletteVars) : DEFAULT_QR_COLORS),
    [paletteVars],
  )
  const qrDark = style === 'minimal' ? '#111111' : colors.dark

  // Render live SVG preview whenever link or color changes
  useEffect(() => {
    let alive = true
    makeQrSvg(link, qrDark, 512)
      .then(svg => { if (alive) setQrSvg(svg) })
      .catch(() => { if (alive) setQrSvg('') })
    return () => { alive = false }
  }, [link, qrDark])

  const cardOptions: QrCardOptions = useMemo(() => ({
    url: link,
    cafeName: cafeName.trim() || 'Caffenacci',
    headline,
    subtitle,
    scanHint,
    footerBrand: 'Caffenacci',
    logoUrl,
    showLogo: showLogo && Boolean(logoUrl),
    showUrl,
    style,
    layout,
    colors,
    foldLabel: t('qr.print.foldLine'),
    cutLabel: t('qr.print.cutLine'),
    lang,
  }), [link, cafeName, headline, subtitle, scanHint, logoUrl, showLogo, showUrl, style, layout, colors, t, lang])

  const copyLink = async () => {
    try {
      await navigator.clipboard.writeText(link)
      setCopied(true)
      setTimeout(() => setCopied(false), 2000)
    } catch { /* ignore */ }
  }

  const handleDownloadPng = async () => {
    setBusy('png'); setError(null)
    try {
      const dataUrl = await makeQrPngDataUrl(link, 1200, qrDark)
      downloadDataUrl(dataUrl, `qr-${slug}-${src}.png`)
    } catch {
      setError(t('qr.err.export'))
    } finally { setBusy(null) }
  }

  const handleDownloadSvg = async () => {
    setBusy('svg'); setError(null)
    try {
      const svg = await makeQrSvg(link, qrDark, 1200)
      downloadSvgString(svg, `qr-${slug}-${src}.svg`)
    } catch {
      setError(t('qr.err.export'))
    } finally { setBusy(null) }
  }

  const handlePrint = async () => {
    setBusy('print'); setError(null)
    try {
      const [svg, logoDataUrl] = await Promise.all([
        makeQrSvg(link, qrDark, 1200),
        cardOptions.showLogo ? loadLogoAsDataUrl(logoUrl) : Promise.resolve(null),
      ])
      const html = buildPrintableCardHtml(cardOptions, svg, logoDataUrl)
      await printHtmlDocument(html)
    } catch {
      setError(t('qr.err.print'))
    } finally { setBusy(null) }
  }

  const handleDownloadCardPng = async () => {
    setBusy('card-png'); setError(null)
    try {
      const logoDataUrl = cardOptions.showLogo ? await loadLogoAsDataUrl(logoUrl) : null
      const dataUrl = await exportA6CardPng(cardOptions, logoDataUrl)
      downloadDataUrl(dataUrl, `stojak-a6-${slug}-${src}.png`)
    } catch {
      setError(t('qr.err.export'))
    } finally { setBusy(null) }
  }

  const content = (
    <div className="qr-kit">
      <p className="qr-kit__intro">{t('analytics.share.text')}</p>

      {isPublished === false && (
        <div className="qr-kit__notice" role="status">
          <Lock size={14} />
          <span>{t('qr.unpublishedHint')}</span>
        </div>
      )}

      {/* Wybór źródła (?src=...) */}
      <div className="an-metric-switch" role="group" aria-label={t('analytics.share.label')}>
        {SHARE_SOURCES.map(k => (
          <button
            key={k}
            type="button"
            className={`an-metric-switch__btn${src === k ? ' an-metric-switch__btn--active' : ''}`}
            aria-pressed={src === k}
            onClick={() => { setSrc(k); setCopied(false) }}
          >
            {t(`analytics.source.${k}`)}
          </button>
        ))}
      </div>

      {/* Główny pasek: podgląd QR + link + pobieranie PNG/SVG */}
      <div className="qr-main">
        <div className="qr-thumb" aria-label={t('qr.previewAria')}>
          {qrSvg ? (
            <div className="qr-thumb__svg"><img alt="" src={`data:image/svg+xml;charset=utf-8,${encodeURIComponent(qrSvg)}`} /></div>
          ) : (
            <div className="qr-thumb__loading" />
          )}
        </div>

        <div className="qr-main__side">
          <div className="qr-link-row">
            <code className="an-link" translate="no">{link}</code>
            <button type="button" className="btn btn--outline-dark btn--sm qr-btn" onClick={copyLink}>
              {copied ? <><Check size={14} /> {t('analytics.copied')}</> : <><Copy size={14} /> {t('analytics.copy')}</>}
            </button>
          </div>

          <div className="qr-actions">
            <button type="button" className="btn btn--primary btn--sm qr-btn" onClick={handleDownloadPng} disabled={busy !== null}>
              <Download size={14} />
              {busy === 'png' ? t('qr.generating') : t('qr.downloadPng')}
            </button>
            <button type="button" className="btn btn--outline-dark btn--sm qr-btn" onClick={handleDownloadSvg} disabled={busy !== null}>
              <FileCode2 size={14} />
              {busy === 'svg' ? t('qr.generating') : t('qr.downloadSvg')}
            </button>
            <button
              type="button"
              className="btn btn--outline-dark btn--sm qr-btn"
              onClick={() => setDesignerOpen(v => !v)}
              aria-expanded={designerOpen}
            >
              <Printer size={14} />
              {t('qr.designerToggle')}
              {designerOpen ? <ChevronUp size={14} /> : <ChevronDown size={14} />}
            </button>
          </div>

          <p className="qr-kit__tip">{t('qr.filesHint')}</p>
        </div>
      </div>

      {error && <div className="form-error" role="alert">{error}</div>}

      {/* Kreator kartki / stojaka A6 do druku */}
      {designerOpen && (
        <div className="qr-designer">
          <div className="qr-designer__preview-col">
            <div className="qr-designer__label">{t('qr.card.previewLabel')}</div>
            <div
              className={`qr-a6 qr-a6--${style}`}
              style={{
                ['--qr-dark' as string]: colors.dark,
                ['--qr-accent' as string]: colors.accent,
                ['--qr-light' as string]: colors.light,
              }}
            >
              <div className="qr-a6__inner">
                <div className="qr-a6__header">
                  {showLogo && logoUrl && (
                    <img src={logoUrl} alt="" className="qr-a6__logo" />
                  )}
                  <div className="qr-a6__cafe" translate="no">{cafeName.trim() || 'Caffenacci'}</div>
                  <div className="qr-a6__rule" />
                </div>

                <div className="qr-a6__body">
                  <div className="qr-a6__headline">{headline}</div>
                  {subtitle.trim() && <div className="qr-a6__sub">{subtitle}</div>}
                  <div className="qr-a6__qr-frame">
                    {qrSvg ? (
                      <div className="qr-a6__qr"><img alt="" src={`data:image/svg+xml;charset=utf-8,${encodeURIComponent(qrSvg)}`} /></div>
                    ) : (
                      <div className="qr-a6__qr qr-thumb__loading" />
                    )}
                  </div>
                  {scanHint.trim() && <div className="qr-a6__hint">{scanHint}</div>}
                </div>

                <div className="qr-a6__footer">
                  {showUrl && <div className="qr-a6__url" translate="no">{displayUrl}</div>}
                  <div className="qr-a6__brand" translate="no">Caffenacci</div>
                </div>
              </div>
            </div>
            <div className="qr-designer__dim">{t(`qr.layout.${layout}.dim`)}</div>
          </div>

          <div className="qr-designer__controls">
            {/* Szablon treści */}
            <div className="qr-field">
              <div className="qr-designer__label">{t('qr.card.presetLabel')}</div>
              <div className="qr-pills">
                {PRESETS.map(p => (
                  <button
                    key={p}
                    type="button"
                    className={`res-mode-btn${preset === p ? ' res-mode-btn--active' : ''}`}
                    onClick={() => {
                      setPreset(p)
                      setHeadlineOverride(null)
                      setSubtitleOverride(null)
                    }}
                  >
                    {t(`qr.preset.${p}.label`)}
                  </button>
                ))}
              </div>
            </div>

            {/* Nagłówek i opis */}
            <div className="qr-field">
              <label className="qr-label" htmlFor={`qr-headline-${slug}`}>{t('qr.card.headline')}</label>
              <input
                id={`qr-headline-${slug}`}
                className="field__input"
                type="text"
                maxLength={60}
                value={headline}
                onChange={e => setHeadlineOverride(e.target.value)}
              />
            </div>

            <div className="qr-field">
              <label className="qr-label" htmlFor={`qr-subtitle-${slug}`}>{t('qr.card.subtitle')}</label>
              <input
                id={`qr-subtitle-${slug}`}
                className="field__input"
                type="text"
                maxLength={140}
                value={subtitle}
                onChange={e => setSubtitleOverride(e.target.value)}
              />
            </div>

            <div className="qr-field">
              <label className="qr-label" htmlFor={`qr-hint-${slug}`}>{t('qr.card.scanHint')}</label>
              <input
                id={`qr-hint-${slug}`}
                className="field__input"
                type="text"
                maxLength={48}
                value={scanHint}
                onChange={e => setScanHintOverride(e.target.value)}
              />
            </div>

            {/* Styl graficzny */}
            <div className="qr-field">
              <div className="qr-designer__label">{t('qr.card.styleLabel')}</div>
              <div className="qr-pills">
                {STYLES.map(s => (
                  <button
                    key={s}
                    type="button"
                    className={`res-mode-btn${style === s ? ' res-mode-btn--active' : ''}`}
                    onClick={() => setStyle(s)}
                  >
                    {t(`qr.style.${s}`)}
                  </button>
                ))}
              </div>
            </div>

            {/* Opcje */}
            <div className="qr-checks">
              {logoUrl && (
                <label className="qr-check">
                  <input type="checkbox" checked={showLogo} onChange={e => setShowLogo(e.target.checked)} />
                  <span>{t('qr.card.showLogo')}</span>
                </label>
              )}
              <label className="qr-check">
                <input type="checkbox" checked={showUrl} onChange={e => setShowUrl(e.target.checked)} />
                <span>{t('qr.card.showUrl')}</span>
              </label>
            </div>

            {/* Format wydruku */}
            <div className="qr-field">
              <div className="qr-designer__label">{t('qr.card.layoutLabel')}</div>
              <div className="qr-layout-grid">
                {LAYOUTS.map(l => (
                  <button
                    key={l}
                    type="button"
                    className={`qr-layout-btn${layout === l ? ' qr-layout-btn--active' : ''}`}
                    aria-pressed={layout === l}
                    onClick={() => setLayout(l)}
                  >
                    <strong>{t(`qr.layout.${l}.title`)}</strong>
                    <span>{t(`qr.layout.${l}.desc`)}</span>
                  </button>
                ))}
              </div>
            </div>

            {/* Akcje druku / pobrania */}
            <div className="qr-export-row">
              <button
                type="button"
                className="btn btn--primary qr-btn"
                onClick={handlePrint}
                disabled={busy !== null}
              >
                <Printer size={15} />
                {busy === 'print' ? t('qr.generating') : t('qr.printBtn')}
              </button>
              <button
                type="button"
                className="btn btn--outline-dark qr-btn"
                onClick={handleDownloadCardPng}
                disabled={busy !== null}
              >
                <FileImage size={15} />
                {busy === 'card-png' ? t('qr.generating') : t('qr.downloadCardPng')}
              </button>
            </div>
            <p className="qr-kit__tip">{t('qr.printTip')}</p>
          </div>
        </div>
      )}
    </div>
  )

  if (embedded) return content

  return (
    <div className="info-card">
      <div className="info-card__header">
        <span className="info-card__icon"><QrCode size={18} /></span>
        <h2 className="info-card__title">{t('qr.cardTitle')}</h2>
      </div>
      <div className="info-card__body">{content}</div>
    </div>
  )
}
