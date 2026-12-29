import { SESSION_EXPIRED_EVENT } from './sessionGuard'

export interface ClientAuthState {
  token: string
  user_id: string
  nick: string
  full_name: string
}

const IDLE_MS = 60 * 60 * 1000        // wylogowanie po godzinie bezczynności
const MAX_MS = 12 * 60 * 60 * 1000    // i najpóźniej 12 h od zalogowania

const STORAGE_KEYS = {
  token:     'caffenacci_client_token',
  user_id:   'caffenacci_client_user_id',
  nick:      'caffenacci_client_nick',
  full_name: 'caffenacci_client_full_name',
  login_at:  'caffenacci_client_login_at',
  seen:      'caffenacci_client_seen',
} as const

function expired() {
  const at = Number(localStorage.getItem(STORAGE_KEYS.login_at))
  const seen = Number(localStorage.getItem(STORAGE_KEYS.seen))
  const now = Date.now()
  return !at || !seen || now - at > MAX_MS || now - seen > IDLE_MS
}

export function saveClientAuth(data: ClientAuthState) {
  // Odświeżenie tokenu nie może przedłużać limitu 12 h.
  if (localStorage.getItem(STORAGE_KEYS.user_id) !== data.user_id || expired()) {
    localStorage.setItem(STORAGE_KEYS.login_at, String(Date.now()))
    localStorage.setItem(STORAGE_KEYS.seen, String(Date.now()))
  }
  localStorage.setItem(STORAGE_KEYS.token,     data.token)
  localStorage.setItem(STORAGE_KEYS.user_id,   data.user_id)
  localStorage.setItem(STORAGE_KEYS.nick,      data.nick)
  localStorage.setItem(STORAGE_KEYS.full_name, data.full_name)
}

export function clearClientAuth() {
  Object.values(STORAGE_KEYS).forEach(k => localStorage.removeItem(k))
}

export function loadClientAuth(): ClientAuthState | null {
  const token     = localStorage.getItem(STORAGE_KEYS.token)
  const user_id   = localStorage.getItem(STORAGE_KEYS.user_id)
  const nick      = localStorage.getItem(STORAGE_KEYS.nick)
  const full_name = localStorage.getItem(STORAGE_KEYS.full_name)
  if (!token || !user_id || !nick || !full_name) return null
  if (expired()) {
    clearClientAuth()
    queueMicrotask(() => window.dispatchEvent(new CustomEvent(SESSION_EXPIRED_EVENT, { detail: {} })))
    return null
  }
  return { token, user_id, nick, full_name }
}

export function startSessionTimeout() {
  const touch = () => {
    // najpierw sprawdzenie wygaśnięcia, dopiero potem zapis aktywności
    if (loadClientAuth()) localStorage.setItem(STORAGE_KEYS.seen, String(Date.now()))
  }
  window.addEventListener('pointerdown', touch, true)
  window.addEventListener('keydown', touch, true)
  window.setInterval(() => { loadClientAuth() }, 30_000)
}
