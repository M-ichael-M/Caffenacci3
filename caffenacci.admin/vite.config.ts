import { securityHeadersPlugin } from './vite-security.js'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'
export default defineConfig({
  plugins: [react(), securityHeadersPlugin()],
  server: { host: '127.0.0.1', port: 5180, strictPort: true,
    proxy: { '/api': { target: 'http://127.0.0.1:8001', changeOrigin: true, rewrite: p => p.replace(/^\/api/, '') } } },
})
