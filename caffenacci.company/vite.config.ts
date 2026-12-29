import { securityHeadersPlugin } from './vite-security.js'
import { defineConfig, loadEnv, type Plugin } from 'vite'
import react from '@vitejs/plugin-react'

/** robots.txt + sitemap.xml dla landingu (PL: "/", EN: "/en"). Auth URLs mają osobne strony noindex. */
function seoFiles(origin: string): Plugin {
  const pl = `${origin}/`
  const en = `${origin}/en`

  const robots = [
    'User-agent: *',
    'Allow: /',
    '',
    `Sitemap: ${origin}/sitemap.xml`,
    '',
  ].join('\n')

  const lastmod = new Date().toISOString().slice(0, 10)
  const entry = (loc: string) =>
    `<url><loc>${loc}</loc><lastmod>${lastmod}</lastmod>` +
    `<xhtml:link rel="alternate" hreflang="pl" href="${pl}"/>` +
    `<xhtml:link rel="alternate" hreflang="en" href="${en}"/>` +
    `<xhtml:link rel="alternate" hreflang="x-default" href="${pl}"/></url>`

  const sitemap =
    '<?xml version="1.0" encoding="UTF-8"?>\n' +
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' +
    `${entry(pl)}\n${entry(en)}\n</urlset>\n`

  return {
    name: 'caffenacci-seo-files',
    transformIndexHtml(html) {
      return html.replaceAll('__VITE_COMPANY_URL__', origin)
    },
    configureServer(server) {            // podgląd w dev
      server.middlewares.use((req, res, next) => {
        const path = req.url?.split('?')[0]
        if (path === '/robots.txt') {
          res.setHeader('Content-Type', 'text/plain; charset=utf-8'); res.end(robots)
        } else if (path === '/sitemap.xml') {
          res.setHeader('Content-Type', 'application/xml; charset=utf-8'); res.end(sitemap)
        } else next()
      })
    },
    generateBundle() {                   // build → dist/
      this.emitFile({ type: 'asset', fileName: 'robots.txt', source: robots })
      this.emitFile({ type: 'asset', fileName: 'sitemap.xml', source: sitemap })
    },
  }
}

export default defineConfig(({ command, mode }) => {
  const env = loadEnv(mode, process.cwd(), '')
  let origin = (env.VITE_COMPANY_URL ?? '').replace(/\/+$/, '')
  if (!origin) {
    if (command === 'build') throw new Error('Brak VITE_COMPANY_URL w konfiguracji builda')
    origin = 'http://localhost:5173'
  }

  return {
    plugins: [react(), seoFiles(origin), securityHeadersPlugin()],
    optimizeDeps: {
      exclude: ['maplibre-gl'],
    },
    build: {
      rollupOptions: {
        output: {
          manualChunks(id) {
            if (!id.includes('node_modules')) return
            if (id.includes('maplibre-gl')) return 'vendor-maplibre'
            if (id.includes('libphonenumber-js')) return 'vendor-phone'
            if (id.includes('flag-icons')) return 'vendor-flags'
            if (id.includes('lucide-react')) return 'vendor-icons'
            if (/[\\/]node_modules[\\/](react|react-dom|scheduler)[\\/]/.test(id)) return 'vendor-react'
          },
        },
      },
    },
  }
})
