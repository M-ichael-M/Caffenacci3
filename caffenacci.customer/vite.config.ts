import { securityHeadersPlugin } from './vite-security.js'
import { apiProxy } from './api-proxy.js'
import { defineConfig, type PluginOption, type Plugin } from 'vite'
import react from '@vitejs/plugin-react'
import { visualizer } from 'rollup-plugin-visualizer'

/** <link rel="preload"> dla wskazanych plików fontów (po nazwie źródłowej, bez hasha). */
function preloadFonts(files: string[]): Plugin {
  let base = '/'
  return {
    name: 'caffenacci:preload-fonts',
    apply: 'build',
    configResolved(c) { base = c.base },
    transformIndexHtml: {
      order: 'post',
      handler(_html, ctx) {
        if (!ctx.bundle) return
        return Object.values(ctx.bundle)
          .filter(f => {
            if (f.type !== 'asset') return false
            const a = f as { names?: string[]; name?: string }
            return (a.names ?? (a.name ? [a.name] : [])).some(n => files.includes(n))
          })
          .map(f => ({
            tag: 'link',
            attrs: { rel: 'preload', as: 'font', type: 'font/woff2', href: `${base}${f.fileName}`, crossorigin: true },
            injectTo: 'head' as const,
          }))
      },
    },
  }
}

export default defineConfig(() => {
  const analyze = process.env.ANALYZE === '1'

  return {
    server: { proxy: apiProxy },
    preview: { proxy: apiProxy },
    plugins: [
      react(),
      securityHeadersPlugin(),
      // Tekst podstawowy. latin-ext = polskie znaki (ą, ę, ł…); przy ruchu głównie EN można go usunąć.
      preloadFonts(['inter-latin-400-normal.woff2', 'inter-latin-ext-400-normal.woff2']),
      analyze && visualizer({ filename: 'stats.html', template: 'treemap', gzipSize: true, brotliSize: true, open: true }),
    ].filter(Boolean) as PluginOption[],
    // MapLibre ładuje własny worker jako osobny moduł; Vite 8 potrafi
    // zgubić jego plik w cache optymalizatora zależności.
    optimizeDeps: {
      exclude: ['maplibre-gl'],
    },
    // …reszta bez zmian
  }
})
