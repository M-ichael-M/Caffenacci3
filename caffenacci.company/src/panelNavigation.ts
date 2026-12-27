export const PANEL_TABS = [
  'overview', 'analytics', 'menu', 'orders', 'reservations', 'loyalty',
  'reviews', 'news', 'profile', 'website', 'billing', 'account',
] as const

export type TabId = typeof PANEL_TABS[number]

export function isTabId(value: unknown): value is TabId {
  return typeof value === 'string' && (PANEL_TABS as readonly string[]).includes(value)
}

export function tabFromLocation(): TabId | null {
  const tab = new URLSearchParams(window.location.search).get('tab')
  return isTabId(tab) ? tab : null
}

export function tabUrl(tab: TabId): string {
  const url = new URL(window.location.href)
  url.searchParams.set('tab', tab)
  return `${url.pathname}${url.search}${url.hash}`
}

export function panelIndex(): number | null {
  const index = window.history.state?.caffenacciPanelIndex
  return Number.isSafeInteger(index) && index >= 0 ? index : null
}
