import { useEffect, useState } from 'react'
import { ACCOUNT_BLOCKED_EVENT } from '../sessionGuard'
import { useSiteLanguage } from '../i18n/siteLanguage'

export default function BlockedNotice() {
  const { lang } = useSiteLanguage()
  const [blocked, setBlocked] = useState(false)
  useEffect(() => {
    const show = () => setBlocked(true)
    window.addEventListener(ACCOUNT_BLOCKED_EVENT, show)
    return () => window.removeEventListener(ACCOUNT_BLOCKED_EVENT, show)
  }, [])
  if (!blocked) return null
  const polish = lang === 'pl'
  return <div role="alert" style={{ position: 'fixed', bottom: 16, right: 16, zIndex: 10000,
    maxWidth: 'min(90vw, 420px)', padding: 16, borderRadius: 10, background: '#442a20', color: '#fff',
    boxShadow: '0 4px 20px #0004', display: 'flex', gap: 12, alignItems: 'center' }}>
    <span>{polish ? 'Konto zostało zablokowane przez administratora. Wylogowano Cię.' : 'Your account was blocked by an administrator. You have been logged out.'}</span>
    <button type="button" onClick={() => setBlocked(false)} aria-label={polish ? 'Zamknij' : 'Close'}
      style={{ background: 'transparent', border: 0, color: 'inherit', fontSize: 22, cursor: 'pointer' }}>×</button>
  </div>
}
