// Fonty motywów kawiarni są @importowane w components/CafePage/themes/*.css
// i przychodzą razem ze stylami motywu (themeStyles.ts).
export function loadSiteFonts(): Promise<unknown> {
  return import('./site.css').catch(() => undefined)
}
