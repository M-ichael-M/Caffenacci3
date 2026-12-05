import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState, type ReactNode } from 'react'
import { CalendarDays, ShoppingCart, X } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import type { TabId } from './Sidebar'

interface PollItem { kind: 'order' | 'reservation'; id: string; title: string }
interface PollOut { pending_orders: number; pending_reservations: number; items: PollItem[] }
interface Toast { key: string; kind: PollItem['kind']; text: string }
interface Value {
  pendingOrders: number
  pendingReservations: number
  soundOn: boolean
  setSoundOn: (v: boolean) => void
}

const Ctx = createContext<Value>({ pendingOrders: 0, pendingReservations: 0, soundOn: true, setSoundOn: () => {} })
export const useNotifications = () => useContext(Ctx)

export const NEW_ITEMS_EVENT = 'caffenacci:new-items'
const POLL_MS = 15_000
const TOAST_MS = 10_000
const SOUND_KEY = 'caffenacci_notif_sound'
const BASE_TITLE = 'Caffenacci Business'

// ── Dźwięk (WebAudio, bez plików) ───────────────────────────────────────
let audio: AudioContext | null = null
function audioCtx(): AudioContext | null {
  if (!audio) {
    const C = window.AudioContext ?? (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext
    if (!C) return null
    audio = new C()
  }
  return audio
}
function chime() {
  const c = audioCtx()
  if (!c) return
  if (c.state === 'suspended') void c.resume()
  const t0 = c.currentTime
  ;[880, 1174.66].forEach((f, i) => {
    const o = c.createOscillator(), g = c.createGain(), s = t0 + i * 0.18
    o.type = 'sine'; o.frequency.value = f
    g.gain.setValueAtTime(0.0001, s)
    g.gain.exponentialRampToValueAtTime(0.25, s + 0.02)
    g.gain.exponentialRampToValueAtTime(0.0001, s + 0.5)
    o.connect(g).connect(c.destination)
    o.start(s); o.stop(s + 0.55)
  })
}

interface Props {
  token: string
  cafeId: string
  onOpenTab: (tab: TabId) => void
  children: ReactNode
}

export function NotificationsProvider({ token, cafeId, onOpenTab, children }: Props) {
  const { t } = useI18n()
  const seenKey = `caffenacci_notif_seen_${cafeId}`
  const [counts, setCounts] = useState({ o: 0, r: 0 })
  const [toasts, setToasts] = useState<Toast[]>([])
  const [soundOn, setSoundOnState] = useState(() => localStorage.getItem(SOUND_KEY) !== '0')
  const soundRef = useRef(soundOn)
  soundRef.current = soundOn
  const tRef = useRef(t)
  tRef.current = t

  // null = to urządzenie jeszcze nigdy nie pobierało listy → pierwszy odczyt bez alarmu
  const seen = useRef<Set<string> | null>(null)
  useEffect(() => {
    try {
      const raw = localStorage.getItem(seenKey)
      seen.current = raw ? new Set(JSON.parse(raw) as string[]) : null
    } catch { seen.current = null }
  }, [seenKey])

  // Przeglądarka pozwala na dźwięk dopiero po geście użytkownika
  useEffect(() => {
    const unlock = () => { void audioCtx()?.resume() }
    window.addEventListener('pointerdown', unlock, { once: true })
    window.addEventListener('keydown', unlock, { once: true })
    return () => { window.removeEventListener('pointerdown', unlock); window.removeEventListener('keydown', unlock) }
  }, [])

  const dismiss = useCallback((key: string) => setToasts(p => p.filter(x => x.key !== key)), [])

  const announce = useCallback((fresh: PollItem[]) => {
    const tr = tRef.current
    const list: Toast[] = fresh.length > 3
      ? [{ key: `many-${Date.now()}`, kind: fresh[0].kind, text: tr('notif.many', { count: fresh.length }) }]
      : fresh.map(i => ({
          key: `${i.kind}:${i.id}`, kind: i.kind,
          text: tr(i.kind === 'order' ? 'notif.newOrder' : 'notif.newReservation', { name: i.title }),
        }))
    setToasts(p => [...p, ...list].slice(-4))
    list.forEach(x => setTimeout(() => dismiss(x.key), TOAST_MS))
    if (soundRef.current) chime()
    if (document.hidden && 'Notification' in window && Notification.permission === 'granted') {
      new Notification(BASE_TITLE, { body: list[0].text })
    }
    window.dispatchEvent(new Event(NEW_ITEMS_EVENT))
  }, [dismiss])

  const poll = useCallback(async () => {
    try {
      const res = await fetch(`${API_URL}/notifications/poll`, { headers: { Authorization: `Bearer ${token}` } })
      if (!res.ok) return
      const d: PollOut = await res.json()
      setCounts({ o: d.pending_orders, r: d.pending_reservations })
      const ids = d.items.map(i => `${i.kind}:${i.id}`)
      const before = seen.current
      seen.current = new Set(ids)
      try { localStorage.setItem(seenKey, JSON.stringify(ids)) } catch { /* ignore */ }
      if (before === null) return
      const fresh = d.items.filter(i => !before.has(`${i.kind}:${i.id}`))
      if (fresh.length) announce(fresh)
    } catch { /* brak sieci — spróbujemy za chwilę */ }
  }, [token, seenKey, announce])

  useEffect(() => {
    void poll()
    const id = window.setInterval(() => { void poll() }, POLL_MS)
    const onVis = () => { if (document.visibilityState === 'visible') void poll() }
    document.addEventListener('visibilitychange', onVis)
    return () => { window.clearInterval(id); document.removeEventListener('visibilitychange', onVis) }
  }, [poll])

  const pendingTotal = counts.o + counts.r
  useEffect(() => {
    document.title = pendingTotal > 0 ? `(${pendingTotal}) ${BASE_TITLE}` : BASE_TITLE
    return () => { document.title = BASE_TITLE }
  }, [pendingTotal])

  const setSoundOn = useCallback((v: boolean) => {
    setSoundOnState(v)
    try { localStorage.setItem(SOUND_KEY, v ? '1' : '0') } catch { /* ignore */ }
    if (v) {
      chime()   // podgląd + odblokowanie audio
      if ('Notification' in window && Notification.permission === 'default') void Notification.requestPermission()
    }
  }, [])

  const value = useMemo<Value>(
    () => ({ pendingOrders: counts.o, pendingReservations: counts.r, soundOn, setSoundOn }),
    [counts, soundOn, setSoundOn],
  )

  return (
    <Ctx.Provider value={value}>
      {children}
      <div className="notif-toasts" role="status" aria-live="polite">
        {toasts.map(x => (
          <div key={x.key} className="notif-toast">
            <button type="button" className="notif-toast__main"
              onClick={() => { onOpenTab(x.kind === 'order' ? 'orders' : 'reservations'); dismiss(x.key) }}>
              {x.kind === 'order' ? <ShoppingCart size={18} /> : <CalendarDays size={18} />}
              <span translate="no">{x.text}</span>
            </button>
            <button type="button" className="notif-toast__x" onClick={() => dismiss(x.key)} aria-label={t('notif.dismiss')}>
              <X size={14} />
            </button>
          </div>
        ))}
      </div>
    </Ctx.Provider>
  )
}