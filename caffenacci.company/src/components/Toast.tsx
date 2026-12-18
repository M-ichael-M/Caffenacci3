import { createContext, useCallback, useContext, useMemo, useRef, useState, type ReactNode } from 'react'
import { AlertCircle, CheckCircle2, X } from 'lucide-react'
import { useI18n } from '../i18n'

type Kind = 'success' | 'error'
interface Item { id: number; kind: Kind; text: string }
interface Api { success: (text: string) => void; error: (text: string) => void }

const Ctx = createContext<Api>({ success() {}, error() {} })
export const useToast = () => useContext(Ctx)

export function ToastProvider({ children }: { children: ReactNode }) {
  const { t } = useI18n()
  const [items, setItems] = useState<Item[]>([])
  const seq = useRef(0)

  const dismiss = useCallback((id: number) => setItems(p => p.filter(x => x.id !== id)), [])

  const push = useCallback((kind: Kind, text: string) => {
    const id = ++seq.current
    // ten sam komunikat nie powtarza się na stosie
    setItems(p => [...p.filter(x => x.text !== text), { id, kind, text }].slice(-4))
    window.setTimeout(() => dismiss(id), kind === 'error' ? 7000 : 4000)
  }, [dismiss])

  const api = useMemo<Api>(() => ({
    success: text => push('success', text),
    error: text => push('error', text),
  }), [push])

  return (
    <Ctx.Provider value={api}>
      {children}
      <div className="toast-stack">
        {items.map(x => (
          <div key={x.id} className={`toast toast--${x.kind}`} role={x.kind === 'error' ? 'alert' : 'status'}>
            {x.kind === 'error' ? <AlertCircle size={18} /> : <CheckCircle2 size={18} />}
            <span className="toast__text">{x.text}</span>
            <button type="button" className="toast__x" onClick={() => dismiss(x.id)} aria-label={t('notif.dismiss')}>
              <X size={14} />
            </button>
          </div>
        ))}
      </div>
    </Ctx.Provider>
  )
}
