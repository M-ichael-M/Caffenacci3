import type { Plugin } from 'vite'

// Panel rozmawia tylko z własnym originem (/api przez proxy), więc CSP może być maksymalnie ciasne.
const csp = [
  "default-src 'none'", "script-src 'self'", "style-src 'self'", "img-src 'self' data:",
  "connect-src 'self'", "frame-ancestors 'none'", "base-uri 'none'", "form-action 'none'",
].join('; ')

const headers: Record<string, string> = {
  'Content-Security-Policy': csp,
  'X-Content-Type-Options': 'nosniff',
  'X-Frame-Options': 'DENY',
  'Referrer-Policy': 'no-referrer',
  'Cross-Origin-Opener-Policy': 'same-origin',
  'Cross-Origin-Resource-Policy': 'same-origin',
  'Permissions-Policy': 'camera=(), microphone=(), geolocation=()',
  'Cache-Control': 'no-store',
}

export function securityHeadersPlugin(): Plugin {
  return {
    name: 'caffenacci:security-headers',
    // Tylko preview: tryb dev potrzebuje skryptów inline do HMR.
    config: () => ({ preview: { headers } }),
    generateBundle() {
      const nginx = Object.entries(headers).map(([key, value]) => `add_header ${key} "${value}" always;`).join('\n')
      this.emitFile({ type: 'asset', fileName: 'security-headers.conf', source: nginx + '\n' })
    },
  }
}
