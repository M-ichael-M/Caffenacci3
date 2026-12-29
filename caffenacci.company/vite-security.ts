import { loadEnv, type Plugin } from 'vite'

function origin(value: string | undefined): string {
  if (!value) return ''
  try {
    const url = new URL(value)
    return ['http:', 'https:'].includes(url.protocol) ? url.origin : ''
  } catch { return '' }
}

export function securityHeadersPlugin(): Plugin {
  let headers: Record<string, string> = {}
  return {
    name: 'caffenacci:security-headers',
    config(_config, { mode }) {
      const env = loadEnv(mode, process.cwd(), '')
      const api = origin(env.VITE_API_URL)
      const company = origin(env.VITE_COMPANY_URL)
      const customer = origin(env.VITE_CUSTOMER_URL)
      const sources = [...new Set([api, company, customer].filter(Boolean))].join(' ')
      const ancestors = "'none'"
      const csp = [
        "default-src 'self'", "script-src 'self'", "style-src 'self' 'unsafe-inline'",
        `img-src 'self' data: blob: ${api}`,
        "font-src 'self' data:", `connect-src 'self' ${sources} https://tiles.openfreemap.org https://nominatim.openstreetmap.org`,
        "worker-src 'self' blob:", `frame-src 'self' blob: ${customer}`,
        `frame-ancestors ${ancestors}`, "object-src 'none'", "base-uri 'self'", "form-action 'self'",
      ].join('; ').replace(/ +;/g, ';').trim()
      headers = {
        'Content-Security-Policy': csp,
        'X-Content-Type-Options': 'nosniff',
        'Referrer-Policy': 'strict-origin-when-cross-origin',
        'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=()',
        'X-Frame-Options': 'DENY',
        'Cross-Origin-Opener-Policy': 'same-origin',
        'Strict-Transport-Security': 'max-age=31536000; includeSubDomains',
      }
      return { preview: { headers } }
    },
    generateBundle() {
      const nginx = Object.entries(headers).map(([key, value]) => `add_header ${key} "${value}" always;`).join('\n')
      this.emitFile({ type: 'asset', fileName: 'security-headers.conf', source: nginx + '\n' })
    },
  }
}
