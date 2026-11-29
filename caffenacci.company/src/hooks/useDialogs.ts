import { useEffect, useId, useRef } from 'react'

const FOCUSABLE =
  'a[href],button:not([disabled]),input:not([disabled]):not([type="hidden"]),select:not([disabled]),textarea:not([disabled]),[tabindex]:not([tabindex="-1"])'

const stack: HTMLElement[] = []
let lockCount = 0

/** Modal: role=dialog, pułapka fokusa, Escape, blokada scrolla, powrót fokusa. */
export function useDialog<T extends HTMLElement = HTMLDivElement>(onClose: () => void, enabled = true) {
  const ref = useRef<T>(null)
  const titleId = useId()
  const closeRef = useRef(onClose)
  closeRef.current = onClose

  useEffect(() => {
    const el = ref.current
    if (!enabled || !el) return
    const previous = document.activeElement as HTMLElement | null
    stack.push(el)
    if (lockCount++ === 0) document.body.style.overflow = 'hidden'

    const items = () =>
      Array.from(el.querySelectorAll<HTMLElement>(FOCUSABLE)).filter(n => n.offsetParent !== null)

    if (!el.contains(document.activeElement)) (items()[0] ?? el).focus()

    const onKey = (e: KeyboardEvent) => {
      if (stack[stack.length - 1] !== el) return
      if (e.key === 'Escape') { e.stopPropagation(); closeRef.current(); return }
      if (e.key !== 'Tab') return
      const list = items()
      if (list.length === 0) { e.preventDefault(); el.focus(); return }
      const first = list[0], last = list[list.length - 1]
      const active = document.activeElement
      if (!el.contains(active)) { e.preventDefault(); first.focus() }
      else if (e.shiftKey && (active === first || active === el)) { e.preventDefault(); last.focus() }
      else if (!e.shiftKey && active === last) { e.preventDefault(); first.focus() }
    }
    document.addEventListener('keydown', onKey, true)

    return () => {
      document.removeEventListener('keydown', onKey, true)
      stack.splice(stack.indexOf(el), 1)
      if (--lockCount === 0) document.body.style.overflow = ''
      previous?.focus?.()
    }
  }, [enabled])

  return {
    titleId,
    props: { ref, role: 'dialog' as const, 'aria-modal': true as const, tabIndex: -1 },
  }
}