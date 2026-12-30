import { securityHeadersPlugin } from './vite-security.js'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// Wyłącznie 127.0.0.1. Nie dodawaj `--host` ani `allowedHosts`.
const local = {
  host: '127.0.0.1',
  port: 5180,
  strictPort: true,
  cors: false,
  proxy: { '/api': { target: 'http://127.0.0.1:8001', changeOrigin: true, rewrite: (p: string) => p.replace(/^\/api/, '') } },
}

export default defineConfig({
  plugins: [react(), securityHeadersPlugin()],
  server: local,
  preview: local,
})
