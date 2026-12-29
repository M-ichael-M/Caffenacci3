import QRCode from 'qrcode'

export type QrPrintLayout = 'a6' | 'a4-2up' | 'tent'
export type QrCardStyle = 'classic' | 'minimal' | 'dark-header'

export interface QrBrandColors {
  dark: string
  accent: string
  light: string
}

export const DEFAULT_QR_COLORS: QrBrandColors = {
  dark: '#1A0F08',
  accent: '#A9722F',
  light: '#F6EFE4',
}

export interface QrCardOptions {
  url: string
  cafeName: string
  headline: string
  subtitle: string
  scanHint: string
  footerBrand?: string
  logoUrl?: string | null
  showLogo: boolean
  showUrl: boolean
  style: QrCardStyle
  layout: QrPrintLayout
  colors: QrBrandColors
  foldLabel: string
  cutLabel: string
  lang?: string
}

export function colorsFromPaletteVars(vars?: Record<string, string> | null): QrBrandColors {
  if (!vars) return DEFAULT_QR_COLORS
  const hex = (...values: (string | undefined)[]) => values.find(v => !!v && /^#[0-9a-f]{6}$/i.test(v))
  return {
    dark: hex(vars['--espresso'], vars['--text-dark']) ?? DEFAULT_QR_COLORS.dark,
    accent: hex(vars['--gold']) ?? DEFAULT_QR_COLORS.accent,
    light: hex(vars['--parchment']) ?? DEFAULT_QR_COLORS.light,
  }
}

export function safeSlugFromUrl(url: string): string {
  try {
    const u = new URL(url)
    const parts = u.pathname.split('/').filter(Boolean)
    const last = parts[parts.length - 1] ?? 'kawiarnia'
    return last.replace(/[^a-zA-Z0-9_-]/g, '-').toLowerCase() || 'kawiarnia'
  } catch {
    return 'kawiarnia'
  }
}

export function prettyDisplayUrl(url: string): string {
  try {
    const u = new URL(url)
    const path = u.pathname.replace(/\/+$/, '')
    return `${u.host}${path}`
  } catch {
    return url.replace(/^https?:\/\//, '').split('?')[0].replace(/\/+$/, '')
  }
}

export async function makeQrSvg(url: string, darkColor = '#111111', size = 1200): Promise<string> {
  const raw = await QRCode.toString(url, {
    type: 'svg',
    errorCorrectionLevel: 'Q',
    margin: 4,
    color: { dark: darkColor, light: '#FFFFFF' },
  })
  // Ensure explicit xmlns and square pixel dimensions for Illustrator / CorelDRAW / Inkscape
  let svg = raw.trim()
  if (!/xmlns=/.test(svg)) {
    svg = svg.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"')
  }
  if (!/\bwidth=/.test(svg)) {
    svg = svg.replace('<svg', `<svg width="${size}" height="${size}"`)
  }
  return svg
}

export async function makeQrPngDataUrl(url: string, size = 1200, darkColor = '#111111'): Promise<string> {
  return QRCode.toDataURL(url, {
    width: size,
    margin: 4,
    errorCorrectionLevel: 'Q',
    color: { dark: darkColor, light: '#FFFFFF' },
  })
}

export function downloadDataUrl(dataUrl: string, filename: string): void {
  const a = document.createElement('a')
  a.href = dataUrl
  a.download = filename
  document.body.appendChild(a)
  a.click()
  a.remove()
}

export function downloadSvgString(svg: string, filename: string): void {
  const blob = new Blob([svg], { type: 'image/svg+xml;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = filename
  document.body.appendChild(a)
  a.click()
  a.remove()
  setTimeout(() => URL.revokeObjectURL(url), 1000)
}

/**
 * Fetches the café logo bypassing browser cache (without Origin header cache
 * collisions — same CORS pattern as paletteFromImage.ts). Returns null on failure
 * so print/export always works even if the logo cannot be fetched.
 */
export async function loadLogoAsDataUrl(url: string | null | undefined): Promise<string | null> {
  if (!url) return null
  if (url.startsWith('data:')) return url
  try {
    const sep = url.includes('?') ? '&' : '?'
    const res = await fetch(`${url}${sep}_=${Date.now()}`, { cache: 'no-store', mode: 'cors' })
    if (!res.ok) return null
    const blob = await res.blob()
    return await new Promise<string | null>(resolve => {
      const reader = new FileReader()
      reader.onload = () => resolve(typeof reader.result === 'string' ? reader.result : null)
      reader.onerror = () => resolve(null)
      reader.readAsDataURL(blob)
    })
  } catch {
    return null
  }
}

function escHtml(s: string): string {
  return s
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;')
}

function renderCardMarkup(opts: QrCardOptions, qrSvg: string, logoSrc: string | null, compact = false): string {
  const displayUrl = prettyDisplayUrl(opts.url)
  const showLogoImg = opts.showLogo && Boolean(logoSrc)
  const footer = (opts.footerBrand ?? 'Caffenacci').trim()

  return `
    <div class="card card--${opts.style}${compact ? ' card--compact' : ''}">
      <div class="card__inner">
        <div class="card__header">
          ${showLogoImg ? `<img class="card__logo" src="${escHtml(logoSrc!)}" alt="" />` : ''}
          <div class="card__cafe">${escHtml(opts.cafeName)}</div>
          <div class="card__rule"></div>
        </div>
        <div class="card__body">
          <div class="card__headline">${escHtml(opts.headline)}</div>
          ${opts.subtitle.trim() ? `<div class="card__sub">${escHtml(opts.subtitle)}</div>` : ''}
          <div class="card__qr-frame">
            <div class="card__qr">${qrSvg}</div>
          </div>
          ${opts.scanHint.trim() ? `<div class="card__hint">${escHtml(opts.scanHint)}</div>` : ''}
        </div>
        <div class="card__footer">
          ${opts.showUrl ? `<div class="card__url">${escHtml(displayUrl)}</div>` : ''}
          ${footer ? `<div class="card__brand">${escHtml(footer)}</div>` : ''}
        </div>
      </div>
    </div>
  `
}

export function buildPrintableCardHtml(
  opts: QrCardOptions,
  qrSvg: string,
  logoDataUrl: string | null,
): string {
  const { dark, accent, light } = opts.colors
  const pageRule =
    opts.layout === 'a6'
      ? '@page { size: 105mm 148mm; margin: 0; }'
      : opts.layout === 'a4-2up'
        ? '@page { size: 297mm 210mm; margin: 0; }'
        : '@page { size: 210mm 297mm; margin: 0; }'

  const isCompact = opts.layout === 'tent'
  const card = renderCardMarkup(opts, qrSvg, logoDataUrl, isCompact)

  const sheetBody =
    opts.layout === 'a6'
      ? `<div class="sheet sheet--a6">${card}</div>`
      : opts.layout === 'a4-2up'
        ? `
          <div class="sheet sheet--a4-2up">
            <div class="cut-hint cut-hint--top">${escHtml(opts.cutLabel)}</div>
            <div class="two-up">
              <div class="slot">${card}</div>
              <div class="slot">${card}</div>
            </div>
          </div>
        `
        : `
          <div class="sheet sheet--tent">
            <div class="tent-wrap">
              <div class="tent-panel tent-panel--top">${card}</div>
              <div class="fold-line"><span>${escHtml(opts.foldLabel)}</span></div>
              <div class="tent-panel tent-panel--bottom">${card}</div>
            </div>
            <div class="cut-hint cut-hint--bottom">${escHtml(opts.cutLabel)}</div>
          </div>
        `

  return `<!doctype html>
<html lang="${escHtml(opts.lang || 'pl')}">
<head>
  <meta charset="utf-8" />
  <title>${escHtml(opts.cafeName)} — QR</title>
  <style>
    ${pageRule}
    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    html, body {
      width: 100%;
      height: 100%;
      background: #FFFFFF;
      color: ${dark};
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Arial, sans-serif;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }

    .sheet { position: relative; display: flex; align-items: center; justify-content: center; }
    .sheet--a6 { width: 105mm; height: 148mm; }
    .sheet--a4-2up { width: 297mm; height: 210mm; flex-direction: column; }
    .sheet--tent { width: 210mm; height: 297mm; flex-direction: column; }

    .two-up {
      display: grid;
      grid-template-columns: 105mm 105mm;
      gap: 0;
      border: 0.35mm dashed #A8A29E;
    }
    .slot { width: 105mm; height: 148mm; position: relative; overflow: hidden; }
    .slot + .slot { border-left: 0.35mm dashed #A8A29E; }

    .tent-wrap {
      width: 105mm;
      border: 0.35mm dashed #A8A29E;
      display: flex;
      flex-direction: column;
    }
    .tent-panel { width: 105mm; height: 135mm; overflow: hidden; }
    .tent-panel--top { transform: rotate(180deg); }
    .fold-line {
      position: relative;
      height: 0;
      border-top: 0.4mm dashed #78716C;
      display: flex;
      align-items: center;
      justify-content: center;
      z-index: 2;
    }
    .fold-line span {
      background: #FFFFFF;
      color: #57534E;
      font-size: 6.5pt;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      padding: 0 3mm;
      transform: translateY(-50%);
      white-space: nowrap;
    }
    .cut-hint {
      font-size: 7pt;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: #78716C;
    }
    .cut-hint--top { margin-bottom: 4mm; }
    .cut-hint--bottom { margin-top: 3mm; }

    /* Card base (exact A6 interior) */
    .card {
      width: 100%;
      height: 100%;
      display: flex;
      padding: 6mm;
      background: #FFFFFF;
      color: ${dark};
      overflow: hidden;
    }
    .card--compact { padding: 5mm; }
    .card__inner {
      flex: 1;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      text-align: center;
      padding: 7mm 6mm 5.5mm;
      border: 0.4mm solid ${accent};
      border-radius: 3mm;
      position: relative;
      overflow: hidden;
    }
    .card--compact .card__inner { padding: 5.5mm 5mm 4.5mm; }

    /* Style: classic */
    .card--classic { background: ${light}; }
    .card--classic .card__inner {
      background: #FFFFFF;
      border: 0.45mm solid ${accent};
      box-shadow: inset 0 0 0 1.2mm #FFFFFF, inset 0 0 0 1.45mm ${accent}55;
    }

    /* Style: minimal */
    .card--minimal { background: #FFFFFF; }
    .card--minimal .card__inner {
      border: 0.35mm solid #D6D3D1;
      border-radius: 2mm;
    }
    .card--minimal .card__rule { background: ${dark}; }

    /* Style: dark-header */
    .card--dark-header { background: #FFFFFF; padding: 0; }
    .card--dark-header .card__inner {
      border: none;
      border-radius: 0;
      padding: 0 7mm 6mm;
    }
    .card--dark-header .card__header {
      width: calc(100% + 14mm);
      margin: 0 -7mm 0;
      padding: 8mm 7mm 6mm;
      background: ${dark};
      color: ${light};
    }
    .card--dark-header.card--compact .card__header { padding: 6mm 6mm 4.5mm; }
    .card--dark-header .card__cafe { color: ${light}; }
    .card--dark-header .card__rule { background: ${accent}; }
    .card--dark-header .card__logo { border-color: ${accent}; background: #FFFFFF; }

    .card__header {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 2.2mm;
      width: 100%;
    }
    .card__logo {
      width: 14mm;
      height: 14mm;
      border-radius: 50%;
      object-fit: cover;
      border: 0.45mm solid ${accent};
      background: #FFFFFF;
    }
    .card--compact .card__logo { width: 11.5mm; height: 11.5mm; }
    .card__cafe {
      font-family: Georgia, 'Playfair Display', 'Times New Roman', serif;
      font-size: 13pt;
      font-weight: 700;
      letter-spacing: 0.01em;
      line-height: 1.2;
      color: ${dark};
      max-width: 100%;
      overflow-wrap: anywhere;
    }
    .card--compact .card__cafe { font-size: 11.5pt; }
    .card__rule {
      width: 14mm;
      height: 0.55mm;
      background: ${accent};
      border-radius: 1mm;
    }

    .card__body {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 2.6mm;
      width: 100%;
      margin: auto 0;
      padding: 2mm 0;
    }
    .card--compact .card__body { gap: 2mm; padding: 1.5mm 0; }
    .card__headline {
      font-family: Georgia, 'Playfair Display', 'Times New Roman', serif;
      font-size: 17pt;
      font-weight: 700;
      line-height: 1.15;
      color: ${dark};
      max-width: 96%;
    }
    .card--compact .card__headline { font-size: 15pt; }
    .card__sub {
      font-size: 8.8pt;
      line-height: 1.4;
      color: #57534E;
      max-width: 92%;
    }
    .card--compact .card__sub { font-size: 8pt; }

    .card__qr-frame {
      margin-top: 2mm;
      padding: 2.4mm;
      background: #FFFFFF;
      border: 0.45mm solid ${opts.style === 'minimal' ? '#D6D3D1' : accent};
      border-radius: 3mm;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }
    .card__qr {
      width: 50mm;
      height: 50mm;
      display: block;
    }
    .card--compact .card__qr { width: 44mm; height: 44mm; }
    .card__qr svg { width: 100%; height: 100%; display: block; }

    .card__hint {
      font-size: 7.5pt;
      font-weight: 700;
      letter-spacing: 0.1em;
      text-transform: uppercase;
      color: ${opts.style === 'minimal' ? '#44403C' : accent};
      margin-top: 1mm;
    }

    .card__footer {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 1.2mm;
      width: 100%;
    }
    .card__url {
      font-size: 7.4pt;
      color: #57534E;
      word-break: break-all;
      line-height: 1.3;
    }
    .card__brand {
      font-family: Georgia, 'Playfair Display', 'Times New Roman', serif;
      font-style: italic;
      font-size: 7.5pt;
      letter-spacing: 0.08em;
      color: #8A817C;
    }
  </style>
</head>
<body>
  ${sheetBody}
</body>
</html>`
}

/**
 * Prints an HTML document via a hidden iframe (avoids popup blockers).
 */
export function printHtmlDocument(html: string): Promise<void> {
  return new Promise(resolve => {
    const iframe = document.createElement('iframe')
    iframe.setAttribute('aria-hidden', 'true')
    iframe.style.position = 'fixed'
    iframe.style.right = '0'
    iframe.style.bottom = '0'
    iframe.style.width = '0'
    iframe.style.height = '0'
    iframe.style.border = '0'
    iframe.style.opacity = '0'
    iframe.style.pointerEvents = 'none'

    const cleanup = () => {
      setTimeout(() => {
        iframe.remove()
      }, 1500)
    }

    iframe.onload = () => {
      const win = iframe.contentWindow
      if (!win) {
        cleanup()
        resolve()
        return
      }
      const imgs = Array.from(win.document.images)
      const waitImgs = Promise.all(
        imgs.map(img =>
          img.complete
            ? Promise.resolve()
            : new Promise<void>(r => {
                img.addEventListener('load', () => r(), { once: true })
                img.addEventListener('error', () => r(), { once: true })
              }),
        ),
      )
      void waitImgs.then(() => {
        setTimeout(() => {
          try {
            win.addEventListener('afterprint', cleanup, { once: true })
            win.focus()
            win.print()
          } catch {
            cleanup()
          }
          resolve()
        }, 120)
      })
    }

    iframe.srcdoc = html
    document.body.appendChild(iframe)
    // Safety cleanup if afterprint never fires
    setTimeout(() => {
      if (document.body.contains(iframe)) iframe.remove()
    }, 60_000)
  })
}

function loadImage(src: string): Promise<HTMLImageElement> {
  return new Promise((resolve, reject) => {
    const img = new Image()
    img.onload = () => resolve(img)
    img.onerror = () => reject(new Error('image load failed'))
    img.src = src
  })
}

function drawRoundedRect(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  w: number,
  h: number,
  r: number,
) {
  const radius = Math.min(r, w / 2, h / 2)
  ctx.beginPath()
  ctx.moveTo(x + radius, y)
  ctx.arcTo(x + w, y, x + w, y + h, radius)
  ctx.arcTo(x + w, y + h, x, y + h, radius)
  ctx.arcTo(x, y + h, x, y, radius)
  ctx.arcTo(x, y, x + w, y, radius)
  ctx.closePath()
}

function wrapTextLines(ctx: CanvasRenderingContext2D, text: string, maxWidth: number, maxLines: number): string[] {
  const words = text.trim().split(/\s+/).filter(Boolean)
  if (!words.length) return []
  const lines: string[] = []
  let current = words[0]
  for (let i = 1; i < words.length; i++) {
    const next = `${current} ${words[i]}`
    if (ctx.measureText(next).width <= maxWidth) {
      current = next
    } else {
      lines.push(current)
      current = words[i]
      if (lines.length === maxLines - 1) break
    }
  }
  lines.push(current)
  return lines.slice(0, maxLines)
}

/**
 * Exports an exact A6 @ 300 DPI PNG (1240 × 1748 px) ready for digital sharing or printing.
 */
export async function exportA6CardPng(
  opts: QrCardOptions,
  logoDataUrl: string | null,
): Promise<string> {
  const W = 1240 // 105mm @ 300 DPI
  const H = 1748 // 148mm @ 300 DPI
  const canvas = document.createElement('canvas')
  canvas.width = W
  canvas.height = H
  const ctx = canvas.getContext('2d')
  if (!ctx) throw new Error('Canvas not supported')

  const { dark, accent, light } = opts.colors
  const isClassic = opts.style === 'classic'
  const isMinimal = opts.style === 'minimal'
  const isDarkHdr = opts.style === 'dark-header'

  // Background
  ctx.fillStyle = isClassic ? light : '#FFFFFF'
  ctx.fillRect(0, 0, W, H)

  // Inner card panel / border
  const pad = isDarkHdr ? 0 : 72
  if (!isDarkHdr) {
    drawRoundedRect(ctx, pad, pad, W - pad * 2, H - pad * 2, 34)
    ctx.fillStyle = '#FFFFFF'
    ctx.fill()
    ctx.lineWidth = isMinimal ? 4 : 5
    ctx.strokeStyle = isMinimal ? '#D6D3D1' : accent
    ctx.stroke()
    if (isClassic) {
      drawRoundedRect(ctx, pad + 18, pad + 18, W - (pad + 18) * 2, H - (pad + 18) * 2, 22)
      ctx.lineWidth = 2.5
      ctx.globalAlpha = 0.35
      ctx.strokeStyle = accent
      ctx.stroke()
      ctx.globalAlpha = 1
    }
  }

  let cursorY = isDarkHdr ? 0 : 152

  // Optional dark header block
  const showLogoImg = opts.showLogo && Boolean(logoDataUrl)
  const logoRadius = 82
  const headerBottomPad = 68

  if (isDarkHdr) {
    const headerH = showLogoImg ? 420 : 280
    ctx.fillStyle = dark
    ctx.fillRect(0, 0, W, headerH)
    cursorY = showLogoImg ? 90 : 112
  }

  // Logo
  if (showLogoImg && logoDataUrl) {
    try {
      const logoImg = await loadImage(logoDataUrl)
      const cx = W / 2
      const cy = cursorY + logoRadius
      ctx.save()
      ctx.beginPath()
      ctx.arc(cx, cy, logoRadius, 0, Math.PI * 2)
      ctx.fillStyle = '#FFFFFF'
      ctx.fill()
      ctx.clip()
      const scale = Math.max((logoRadius * 2) / logoImg.width, (logoRadius * 2) / logoImg.height)
      const dw = logoImg.width * scale
      const dh = logoImg.height * scale
      ctx.drawImage(logoImg, cx - dw / 2, cy - dh / 2, dw, dh)
      ctx.restore()

      ctx.beginPath()
      ctx.arc(cx, cy, logoRadius, 0, Math.PI * 2)
      ctx.lineWidth = 5
      ctx.strokeStyle = accent
      ctx.stroke()
      cursorY += logoRadius * 2 + 34
    } catch {
      // Skip logo gracefully if corrupt
    }
  }

  // Café name
  ctx.textAlign = 'center'
  ctx.textBaseline = 'top'
  ctx.font = "700 58px Georgia, 'Playfair Display', 'Times New Roman', serif"
  ctx.fillStyle = isDarkHdr ? light : dark
  const cafeLines = wrapTextLines(ctx, opts.cafeName, W - 240, 2)
  for (const line of cafeLines) {
    ctx.fillText(line, W / 2, cursorY)
    cursorY += 68
  }

  // Rule
  cursorY += 16
  ctx.fillStyle = isMinimal ? dark : accent
  drawRoundedRect(ctx, W / 2 - 80, cursorY, 160, 6, 3)
  ctx.fill()
  cursorY += isDarkHdr ? headerBottomPad + 46 : 70

  // Headline
  ctx.font = "700 76px Georgia, 'Playfair Display', 'Times New Roman', serif"
  ctx.fillStyle = dark
  const headlineLines = wrapTextLines(ctx, opts.headline, W - 250, 2)
  for (const line of headlineLines) {
    ctx.fillText(line, W / 2, cursorY)
    cursorY += 90
  }

  // Subtitle
  if (opts.subtitle.trim()) {
    cursorY += 10
    ctx.font = "400 38px 'Inter', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
    ctx.fillStyle = '#57534E'
    const subLines = wrapTextLines(ctx, opts.subtitle, W - 260, 3)
    for (const line of subLines) {
      ctx.fillText(line, W / 2, cursorY)
      cursorY += 52
    }
  }

  // QR code (centered cleanly in lower middle)
  const qrSize = 600
  const framePad = 28
  const frameSize = qrSize + framePad * 2
  const qrBoxTop = Math.max(cursorY + 34, isDarkHdr ? 760 : 750)
  const clampedQrBoxTop = Math.min(qrBoxTop, H - 250 - frameSize)
  const frameX = (W - frameSize) / 2

  drawRoundedRect(ctx, frameX, clampedQrBoxTop, frameSize, frameSize, 34)
  ctx.fillStyle = '#FFFFFF'
  ctx.fill()
  ctx.lineWidth = 5
  ctx.strokeStyle = isMinimal ? '#D6D3D1' : accent
  ctx.stroke()

  const qrDark = isMinimal ? '#111111' : dark
  const qrUrl = await makeQrPngDataUrl(opts.url, qrSize, qrDark)
  const qrImg = await loadImage(qrUrl)
  ctx.imageSmoothingEnabled = false
  ctx.drawImage(qrImg, frameX + framePad, clampedQrBoxTop + framePad, qrSize, qrSize)
  ctx.imageSmoothingEnabled = true

  // Scan hint
  if (opts.scanHint.trim()) {
    ctx.font = "700 30px 'Inter', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
    ctx.fillStyle = isMinimal ? '#44403C' : accent
    ctx.fillText(opts.scanHint.toUpperCase(), W / 2, clampedQrBoxTop + frameSize + 38)
  }

  // Footer (URL + Brand)
  const footerBaseY = H - (isDarkHdr ? 88 : 132)
  if (opts.showUrl) {
    const displayUrl = prettyDisplayUrl(opts.url)
    ctx.font = "400 30px 'Inter', -apple-system, 'Segoe UI', Roboto, Arial, sans-serif"
    ctx.fillStyle = '#57534E'
    const urlText = displayUrl.length > 58 ? `${displayUrl.slice(0, 56)}…` : displayUrl
    ctx.fillText(urlText, W / 2, footerBaseY - 48)
  }
  const footerBrand = (opts.footerBrand ?? 'Caffenacci').trim()
  if (footerBrand) {
    ctx.font = "italic 400 30px Georgia, 'Playfair Display', 'Times New Roman', serif"
    ctx.fillStyle = '#8A817C'
    ctx.fillText(footerBrand, W / 2, footerBaseY)
  }

  return canvas.toDataURL('image/png')
}
