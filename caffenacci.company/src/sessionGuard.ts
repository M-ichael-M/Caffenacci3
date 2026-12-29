import { API_URL } from './config'

export const ACCOUNT_BLOCKED_EVENT = 'caffenacci:account-blocked'
export const SESSION_EXPIRED_EVENT = 'caffenacci:session-expired'
export const API_LIMIT_EVENT = 'caffenacci:api-limit'
export const SESSION_TOKEN_UPDATED_EVENT = 'caffenacci:session-token-updated'

interface Adapter {
  refreshPath: string
  logoutPath?: string
  withCredentials?: boolean
  load: () => { token: string } | null
  setToken: (token: string) => void
  clear: () => void
  isExpired: () => boolean
  touch: () => void
}

const REFRESH_WHEN_LEFT_MS = 20 * 60 * 1000
const CHECK_EVERY_MS = 60 * 1000

function tokenExpiry(token: string): number | null {
  try {
    const part = token.split('.')[1]
    if (!part) return null
    const base64 = part.replace(/-/g, '+').replace(/_/g, '/')
    const { exp } = JSON.parse(atob(base64)) as { exp?: unknown }
    return typeof exp === 'number' ? exp * 1000 : null
  } catch {
    return null
  }
}

let installed = false
let endCurrentSession: ((passwordChanged?: boolean) => void) | undefined

export function endSessionAfterPasswordChange() {
  endCurrentSession?.(true)
}

function notifyLimit(response: Response) {
  if (response.status !== 413 && response.status !== 429) return
  const retry = Number(response.headers.get('Retry-After'))
  window.dispatchEvent(new CustomEvent(API_LIMIT_EVENT, {
    detail: { status: response.status, retryAfter: Number.isFinite(retry) && retry > 0 ? retry : null },
  }))
}

export function installSessionGuard(adapter: Adapter) {
  if (installed) return
  installed = true

  const nativeFetch = window.fetch.bind(window)
  let refreshInFlight: Promise<void> | null = null

  const expire = (passwordChanged = false) => {
    if (!adapter.load()) return
    adapter.clear()
    if (adapter.logoutPath) {
      void nativeFetch(`${API_URL}${adapter.logoutPath}`, { method: 'POST', credentials: 'include' }).catch(() => {})
    }
    window.dispatchEvent(new CustomEvent(SESSION_EXPIRED_EVENT, { detail: { passwordChanged } }))
  }

  endCurrentSession = expire

  const isApiRequest = (target: string) => target === API_URL || target.startsWith(`${API_URL}/`)

  window.fetch = async (input: RequestInfo | URL, init?: RequestInit) => {
    const target = typeof input === 'string'
      ? input
      : input instanceof URL
        ? input.href
        : input.url
    if (!isApiRequest(target)) return nativeFetch(input, init)

    // Ciasteczko HttpOnly udostępnia nieopublikowane menu i profil w podglądzie.
    if (/\/(?:menu|profile)\/public(?:\/|\?|$)/.test(target)) {
      init = { ...init, credentials: 'include' }
    }

    const headers = new Headers(input instanceof Request ? input.headers : undefined)
    new Headers(init?.headers).forEach((value, key) => headers.set(key, value))
    if (!headers.has('Authorization')) {
      const response = await nativeFetch(input, init)
      notifyLimit(response)
      return response
    }

    const currentToken = adapter.load()?.token
    if (currentToken) headers.set('Authorization', `Bearer ${currentToken}`)
    else headers.delete('Authorization')

    const response = await nativeFetch(input, { ...init, headers })
    if (response.status === 403) {
      const data = await response.clone().json().catch(() => null) as { code?: string } | null
      if (data?.code === 'blocked' && adapter.load()?.token === currentToken) {
        adapter.clear()
        if (adapter.logoutPath) {
          void nativeFetch(`${API_URL}${adapter.logoutPath}`, { method: 'POST', credentials: 'include' }).catch(() => {})
        }
        window.dispatchEvent(new Event(ACCOUNT_BLOCKED_EVENT))
        window.dispatchEvent(new CustomEvent(SESSION_EXPIRED_EVENT, { detail: { blocked: true } }))
      }
    }
    notifyLimit(response)
    if (response.status === 401 && currentToken && adapter.load()?.token === currentToken) expire()
    return response
  }

  const maybeRefresh = async () => {
    const stored = adapter.load()
    if (!stored) return
    if (adapter.isExpired()) {
      expire()
      return
    }
    if (refreshInFlight) return refreshInFlight
    const expiry = tokenExpiry(stored.token)
    if (!expiry) return
    const remaining = expiry - Date.now()
    if (remaining <= 0) {
      expire()
      return
    }
    if (remaining > REFRESH_WHEN_LEFT_MS) return

    refreshInFlight = (async () => {
      try {
        const response = await nativeFetch(`${API_URL}${adapter.refreshPath}`, {
          method: 'POST',
          headers: { Authorization: `Bearer ${stored.token}` },
          credentials: adapter.withCredentials ? 'include' : undefined,
        })
        if (adapter.load()?.token !== stored.token) return
        notifyLimit(response)
        if (response.ok) {
          const data = await response.json() as { access_token?: unknown }
          if (adapter.load()?.token === stored.token && typeof data.access_token === 'string' && data.access_token) {
            adapter.setToken(data.access_token)
          }
        } else if (response.status === 403 && (await response.json().catch(() => null))?.code === 'blocked') {
          adapter.clear()
          if (adapter.logoutPath) {
            void nativeFetch(`${API_URL}${adapter.logoutPath}`, { method: 'POST', credentials: 'include' }).catch(() => {})
          }
          window.dispatchEvent(new Event(ACCOUNT_BLOCKED_EVENT))
          window.dispatchEvent(new CustomEvent(SESSION_EXPIRED_EVENT, { detail: { blocked: true } }))
        } else if (response.status === 401) {
          expire()
        }
      } catch {
        // Keep the session during temporary network failures; retry on next check.
      } finally {
        refreshInFlight = null
      }
    })()
    return refreshInFlight
  }

  // Kliknięcie po długiej przerwie nie może "ożywić" wygasłej sesji.
  const onActivity = () => {
    if (!adapter.load()) return
    if (adapter.isExpired()) expire()
    else adapter.touch()
  }
  window.addEventListener('pointerdown', onActivity, true)
  window.addEventListener('keydown', onActivity, true)

  void maybeRefresh()
  window.addEventListener('storage', event => {
    if (event.key === 'caffenacci_token' && event.oldValue && !event.newValue && !adapter.load()) {
      window.dispatchEvent(new CustomEvent(SESSION_EXPIRED_EVENT, { detail: {} }))
    }
  })
  window.setInterval(() => { void maybeRefresh() }, CHECK_EVERY_MS)
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible') void maybeRefresh()
  })
}
