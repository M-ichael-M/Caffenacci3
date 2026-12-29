type Key = 'VITE_API_URL' | 'VITE_COMPANY_URL' | 'VITE_CUSTOMER_URL'

function read(key: Key, devFallback: string): string {
  const v = import.meta.env[key] as string | undefined
  if (v) return v.replace(/\/+$/, '')
  if (import.meta.env.DEV) return devFallback
  throw new Error(`Brak ${key} w konfiguracji builda`)
}

const configuredApi = read('VITE_API_URL', 'http://localhost:8000')
// Existing LAN dev processes may still have the old API address in their environment.
function devApiUrl(url: string): string {
  if (!import.meta.env.DEV || typeof window === 'undefined') return url
  try {
    const parsed = new URL(url)
    if (parsed.port === '8000' && (
      parsed.hostname === window.location.hostname || ['localhost', '127.0.0.1'].includes(parsed.hostname) ||
      ['localhost', '127.0.0.1'].includes(window.location.hostname)
    )) return '/api'
  } catch { /* Relative URLs already use the frontend proxy. */ }
  return url
}
export const API_URL = devApiUrl(configuredApi)
export const COMPANY_URL = read('VITE_COMPANY_URL', 'http://localhost:5173')
export const CUSTOMER_URL = read('VITE_CUSTOMER_URL', 'http://localhost:5174')
