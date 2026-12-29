export function safeDecode(v: string): string {
  try { return decodeURIComponent(v) } catch { return v }
}

/** Segment ścieżki API z adresu strony: bez „/” i „..”, żeby nie dało się wyjść poza endpoint. */
export const pathId = (v: string) => (v === '.' || v === '..' ? '_' : encodeURIComponent(v))

export function safeHttpUrl(v: string): string | undefined {
  try { return ['http:', 'https:'].includes(new URL(v).protocol) ? v : undefined } catch { return undefined }
}

/** Z własnej palety tylko zmienne CSS z kolorem (bez url(), pozycjonowania itd.). */
export function safeTheme(p: Record<string, string>): Record<string, string> {
  return Object.fromEntries(Object.entries(p).filter(([k, v]) =>
    /^--[a-z0-9-]+$/i.test(k) && /^(#[0-9a-f]{3,8}|(rgb|hsl)a?\([\d\s.,%/]+\))$/i.test(String(v).trim())))
}
