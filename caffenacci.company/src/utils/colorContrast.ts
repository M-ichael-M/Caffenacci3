export const WCAG_AA_NORMAL_TEXT = 4.5

function parseHex(hex: string): [number, number, number] | null {
  const match = /^#?([\da-f]{2})([\da-f]{2})([\da-f]{2})$/i.exec(hex)
  return match ? [parseInt(match[1], 16), parseInt(match[2], 16), parseInt(match[3], 16)] : null
}

function luminance(hex: string): number {
  const rgb = parseHex(hex)
  if (!rgb) return 0
  const channels = rgb.map(value => {
    const channel = value / 255
    return channel <= 0.04045 ? channel / 12.92 : ((channel + 0.055) / 1.055) ** 2.4
  })
  return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]
}

export function contrastRatio(foreground: string, background: string): number {
  const a = luminance(foreground), b = luminance(background)
  return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05)
}

/** Darkens a brand accent only as much as needed for readable text on light surfaces. */
export function ensureLightSurfaceContrast(color: string, backgrounds: string[], minimum = WCAG_AA_NORMAL_TEXT): string {
  const rgb = parseHex(color)
  if (!rgb || backgrounds.every(background => contrastRatio(color, background) >= minimum)) return color
  let low = 0, high = 1
  for (let i = 0; i < 24; i++) {
    const factor = (low + high) / 2
    const candidate = `#${rgb.map(value => Math.round(value * factor).toString(16).padStart(2, '0')).join('')}`
    if (backgrounds.every(background => contrastRatio(candidate, background) >= minimum)) low = factor
    else high = factor
  }
  return `#${rgb.map(value => Math.round(value * low).toString(16).padStart(2, '0')).join('')}`.toUpperCase()
}

export function checkPaletteContrast(gold: string, goldHover: string, cream: string, surface: string) {
  const text = Math.min(contrastRatio(gold, cream), contrastRatio(gold, surface))
  const hoverButton = contrastRatio(goldHover, '#FFFFFF')
  return { text, hoverButton, passes: text >= WCAG_AA_NORMAL_TEXT && hoverButton >= WCAG_AA_NORMAL_TEXT }
}
