import type { ProxyOptions } from 'vite'

export const apiProxy: Record<string, ProxyOptions> = {
  '/api': {
    target: 'http://127.0.0.1:8000',
    rewrite: path => path.replace(/^\/api(?=\/|$)/, '') || '/',
    configure(proxy) {
      proxy.on('proxyReq', (request, incoming) => {
        request.setHeader('CF-Connecting-IP', incoming.socket.remoteAddress || '127.0.0.1')
      })
    },
  },
}
