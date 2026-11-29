import { useEffect, useState } from 'react'

// Każdy plik themes/*.css to osobny chunk, pobierany dopiero dla używanego szablonu.
const modules = import.meta.glob<unknown>('./themes/*.css')
const cache = new Map<string, Promise<void>>()
const done = new Set<string>()

export function loadThemeStyles(template: string): Promise<void> {
  let p = cache.get(template)
  if (!p) {
    const load = modules[`./themes/${template}.css`]
    // Błąd/nieznany szablon nie może blokować strony — wtedy zostaje sama baza.
    p = (load ? load() : Promise.resolve()).then(() => undefined, () => undefined).then(() => { done.add(template) })
    cache.set(template, p)
  }
  return p
}

/** true, gdy CSS motywu jest już w dokumencie (zapobiega miganiu stroną w samej bazie). */
export function useThemeStyles(template: string | undefined): boolean {
  const [readyFor, setReadyFor] = useState<string | null>(() => (template && done.has(template) ? template : null))

  useEffect(() => {
    if (!template) return
    let off = false
    loadThemeStyles(template).then(() => { if (!off) setReadyFor(template) })
    return () => { off = true }
  }, [template])

  return !template || readyFor === template || done.has(template)
}