import { createContext, useCallback, useContext, useEffect, useRef, useState, type ReactNode } from 'react'
import { X } from 'lucide-react'
import { useI18n } from '../i18n'
import { useDialog } from './useDialogs'

interface Ctx {
  setDirty: (v: boolean) => void
  /** Wykonuje akcję od razu albo — gdy są niezapisane zmiany — po potwierdzeniu. */
  guard: (action: () => void) => void
}

const UnsavedCtx = createContext<Ctx>({ setDirty() {}, guard: a => a() })

function LeaveModal({ onStay, onLeave }: { onStay: () => void; onLeave: () => void }) {
  const { t } = useI18n()
  const dlg = useDialog(onStay)
  return (
    <div className="lc-overlay" onClick={e => { if (e.target === e.currentTarget) onStay() }}>
      <div className="lc-modal" {...dlg.props} style={{ maxWidth: 440 }} aria-label={t('unsaved.title')}>
        <div className="lc-header">
          <div>
            <div className="lc-eyebrow">{t('unsaved.eyebrow')}</div>
            <h2 className="lc-title">{t('unsaved.title')}</h2>
          </div>
          <button type="button" className="me-close" onClick={onStay} aria-label={t('common.close')}><X size={16} /></button>
        </div>
        <div className="lc-body" style={{ alignItems: 'stretch' }}>
          <p style={{ fontSize: '0.9375rem', color: 'var(--text-body)', lineHeight: 1.6 }}>{t('unsaved.text')}</p>
        </div>
        <div className="lc-footer">
          <button type="button" className="btn btn--outline-dark" onClick={onLeave}>{t('unsaved.leave')}</button>
          <button type="button" className="btn btn--primary" style={{ width: 'auto', marginTop: 0 }} onClick={onStay} autoFocus>
            {t('unsaved.stay')}
          </button>
        </div>
      </div>
    </div>
  )
}

export function UnsavedChangesProvider({ children }: { children: ReactNode }) {
  const [dirty, setDirtyState] = useState(false)
  const dirtyRef = useRef(false)
  const [pending, setPending] = useState<(() => void) | null>(null)

  const setDirty = useCallback((v: boolean) => { dirtyRef.current = v; setDirtyState(v) }, [])

  const guard = useCallback((action: () => void) => {
    if (!dirtyRef.current) { action(); return }
    setPending(() => action)
  }, [])

  // zamknięcie karty / odświeżenie / wyjście z domeny
  useEffect(() => {
    if (!dirty) return
    const h = (e: BeforeUnloadEvent) => { e.preventDefault(); e.returnValue = '' }
    window.addEventListener('beforeunload', h)
    return () => window.removeEventListener('beforeunload', h)
  }, [dirty])

  const leave = () => {
    const action = pending
    setPending(null)
    setDirty(false)
    action?.()
  }

  return (
    <UnsavedCtx.Provider value={{ setDirty, guard }}>
      {children}
      {pending && <LeaveModal onStay={() => setPending(null)} onLeave={leave} />}
    </UnsavedCtx.Provider>
  )
}

/** Formularz zgłasza tu, czy ma niezapisane zmiany. */
export function useUnsavedChanges(dirty: boolean) {
  const { setDirty } = useContext(UnsavedCtx)
  useEffect(() => {
    setDirty(dirty)
    return () => setDirty(false)
  }, [dirty, setDirty])
}

/** Owija nawigację (zmiana zakładki, wylogowanie). */
export const useNavigationGuard = () => useContext(UnsavedCtx).guard
