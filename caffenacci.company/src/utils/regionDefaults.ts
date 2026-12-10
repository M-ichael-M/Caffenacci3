/** Strefa czasowa przeglądarki (IANA) albo pusty tekst. */
export function browserTimeZone(): string {
  try { return Intl.DateTimeFormat().resolvedOptions().timeZone || '' } catch { return '' }
}

/** Region z JAWNEGO kodu języka (km-KH → KH). Samo „en” nie daje regionu — nie zgadujemy. */
function browserRegion(): string | null {
  if (browserTimeZone() === 'Europe/Warsaw') return 'PL'
  try { return new Intl.Locale(navigator.language).region?.toUpperCase() ?? null } catch { return null }
}

/** Kod ISO kraju z jawnego kodu języka przeglądarki (km-KH → KH) albo pusty tekst. */
export function detectCountryCode(): string {
  return browserRegion() ?? ''
}
