import { useEffect, useRef, useState } from 'react'

export default function ApiLimitNotice() {
  const [notice, setNotice] = useState<{ status: number; retryAfter: number | null } | null>(null)
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null)
  useEffect(() => {
    const onLimit = (event: Event) => {
      const detail = (event as CustomEvent<{ status: number; retryAfter: number | null }>).detail
      setNotice(detail)
      if (timer.current) clearTimeout(timer.current)
      timer.current = setTimeout(() => setNotice(null), 12000)
    }
    window.addEventListener('caffenacci:api-limit', onLimit)
    return () => {
      window.removeEventListener('caffenacci:api-limit', onLimit)
      if (timer.current) clearTimeout(timer.current)
    }
  }, [])
  if (!notice) return null
  const pl = document.documentElement.lang.startsWith('pl')
  const message = notice.status === 413
    ? (pl ? 'Żądanie jest zbyt duże. Zmniejsz plik lub zakres danych.' : 'Request too large. Reduce the file size or amount of data.')
    : (pl ? 'Zbyt wiele żądań. Spróbuj ponownie później.' : 'Too many requests. Please try again later.')
  return <div role="alert" style={{ position: 'fixed', bottom: 20, right: 20, zIndex: 10000,
    maxWidth: 380, padding: 16, borderRadius: 8, background: '#292524', color: '#fff',
    boxShadow: '0 4px 16px #0004', display: 'flex', gap: 12, alignItems: 'center' }}>
    <span>{message}{notice.status === 429 && notice.retryAfter ? ` (${notice.retryAfter} s)` : ''}</span>
    <button type="button" aria-label={pl ? 'Zamknij' : 'Dismiss'} onClick={() => setNotice(null)}>×</button>
  </div>
}
