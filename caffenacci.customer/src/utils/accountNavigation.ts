export const ACCOUNT_TABS = ['overview', 'reservations', 'orders', 'loyalty', 'reviews', 'settings'] as const

export type AccountTab = typeof ACCOUNT_TABS[number]

export function readAccountNavigation() {
  const params = new URLSearchParams(window.location.search)
  const tab = params.get('tab')
  return {
    account: params.get('konto') === '1',
    tab: ACCOUNT_TABS.find(id => id === tab) ?? 'overview',
  }
}

export function accountNavigationUrl(tab: AccountTab | null) {
  const url = new URL(window.location.href)
  if (tab === null) {
    url.searchParams.delete('konto')
    url.searchParams.delete('tab')
  } else {
    url.searchParams.set('konto', '1')
    url.searchParams.set('tab', tab)
  }
  return url
}

export function writeAccountNavigation(tab: AccountTab | null) {
  const url = accountNavigationUrl(tab)
  if (url.href !== window.location.href) {
    window.history.pushState(window.history.state, '', url)
  }
}
