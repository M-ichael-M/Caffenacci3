export interface AuthState {
  token: string
  cafe_id: string
  cafe_name: string
  owner_name: string
}

const STORAGE_KEYS = {
  token: 'caffenacci_token',
  cafe_id: 'caffenacci_cafe_id',
  cafe_name: 'caffenacci_cafe_name',
  owner_name: 'caffenacci_owner_name',
} as const

// Limity po stronie przeglądarki. Twardy limit musi też egzekwować backend.
const SESSION_STARTED = 'caffenacci_session_started'
const LAST_ACTIVITY = 'caffenacci_last_activity'
const IDLE_LIMIT_MS = 5 * 60 * 60 * 1000
const MAX_SESSION_MS = 12 * 60 * 60 * 1000

export function startSession() {
  const now = String(Date.now())
  localStorage.setItem(SESSION_STARTED, now)
  localStorage.setItem(LAST_ACTIVITY, now)
}

export function touchSession() {
  const now = Date.now()
  if (now - Number(localStorage.getItem(LAST_ACTIVITY)) > 30_000) {
    localStorage.setItem(LAST_ACTIVITY, String(now))
  }
}

export function isSessionExpired() {
  const now = Date.now()
  const started = Number(localStorage.getItem(SESSION_STARTED))
  const seen = Number(localStorage.getItem(LAST_ACTIVITY))
  return !started || !seen || now - seen > IDLE_LIMIT_MS || now - started > MAX_SESSION_MS
}

export function saveAuth(data: AuthState) {
  localStorage.setItem(STORAGE_KEYS.token, data.token)
  localStorage.setItem(STORAGE_KEYS.cafe_id, data.cafe_id)
  localStorage.setItem(STORAGE_KEYS.cafe_name, data.cafe_name)
  localStorage.setItem(STORAGE_KEYS.owner_name, data.owner_name)
}

export function clearAuth() {
  ;[...Object.values(STORAGE_KEYS), SESSION_STARTED, LAST_ACTIVITY].forEach(key => localStorage.removeItem(key))
}

export function loadAuth(): AuthState | null {
  const token = localStorage.getItem(STORAGE_KEYS.token)
  const cafe_id = localStorage.getItem(STORAGE_KEYS.cafe_id)
  const cafe_name = localStorage.getItem(STORAGE_KEYS.cafe_name)
  const owner_name = localStorage.getItem(STORAGE_KEYS.owner_name)
  return token && cafe_id && cafe_name && owner_name
    ? { token, cafe_id, cafe_name, owner_name }
    : null
}
