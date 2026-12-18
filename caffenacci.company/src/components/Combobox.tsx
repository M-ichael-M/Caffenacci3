import { useEffect, useId, useMemo, useRef, useState, type ReactNode } from 'react'
import { Check, ChevronDown, Search } from 'lucide-react'
import { useI18n } from '../i18n'

export interface ComboOption { value: string; label: string; searchText?: string }

interface Props {
  label: string
  value: string
  onChange: (value: string) => void
  options: ComboOption[]
  /** placeholder pola wyszukiwania */
  placeholder: string
  emptyLabel?: string
  /** np. <InfoTooltip /> obok etykiety */
  labelExtra?: ReactNode
}

/** Rozwijana lista z wyszukiwarką i obsługą klawiatury (↑ ↓ Enter Esc). */
export function Combobox({ label, value, onChange, options, placeholder, emptyLabel, labelExtra }: Props) {
  const { t } = useI18n()
  const id = useId()
  const [open, setOpen] = useState(false)
  const [query, setQuery] = useState('')
  const [active, setActive] = useState(0)
  const wrapRef = useRef<HTMLDivElement>(null)
  const triggerRef = useRef<HTMLButtonElement>(null)
  const searchRef = useRef<HTMLInputElement>(null)
  const listRef = useRef<HTMLUListElement>(null)

  const all = useMemo<ComboOption[]>(
    () => (emptyLabel ? [{ value: '', label: emptyLabel }, ...options] : options),
    [options, emptyLabel],
  )

  const items = useMemo(() => {
    const q = query.trim().toLocaleLowerCase()
    if (!q) return all
    return options.filter(o => `${o.label} ${o.searchText ?? ''}`.toLocaleLowerCase().includes(q))
  }, [all, options, query])

  const selected = all.find(o => o.value === value)
  const selectedLabel = selected?.label ?? value

  const openPanel = () => {
    setQuery('')
    setActive(Math.max(0, all.findIndex(o => o.value === value)))
    setOpen(true)
  }
  const close = (focusTrigger = true) => {
    setOpen(false)
    if (focusTrigger) triggerRef.current?.focus()
  }
  const choose = (o: ComboOption | undefined) => {
    if (!o) return
    onChange(o.value)
    close()
  }

  useEffect(() => {
    if (!open) return
    searchRef.current?.focus()
    const onDown = (e: MouseEvent) => { if (!wrapRef.current?.contains(e.target as Node)) setOpen(false) }
    document.addEventListener('mousedown', onDown)
    return () => document.removeEventListener('mousedown', onDown)
  }, [open])

  useEffect(() => {
    if (!open) return
    ;(listRef.current?.children[active] as HTMLElement | undefined)?.scrollIntoView({ block: 'nearest' })
  }, [active, open])

  const onSearchKey = (e: React.KeyboardEvent) => {
    if (e.key === 'ArrowDown') { e.preventDefault(); setActive(i => Math.min(i + 1, items.length - 1)) }
    else if (e.key === 'ArrowUp') { e.preventDefault(); setActive(i => Math.max(i - 1, 0)) }
    else if (e.key === 'Home') { e.preventDefault(); setActive(0) }
    else if (e.key === 'End') { e.preventDefault(); setActive(items.length - 1) }
    else if (e.key === 'Enter') { e.preventDefault(); choose(items[active]) }
    else if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close() }
    else if (e.key === 'Tab') setOpen(false)
  }

  return (
    <div className="field cb" ref={wrapRef}>
      <div className="pf-label-row">
        <label className="field__label" htmlFor={id}>{label}</label>
        {labelExtra}
      </div>
      <button
        id={id}
        ref={triggerRef}
        type="button"
        className="field__input cb__trigger"
        aria-haspopup="listbox"
        aria-expanded={open}
        onClick={() => (open ? close(false) : openPanel())}
        onKeyDown={e => { if (e.key === 'ArrowDown' && !open) { e.preventDefault(); openPanel() } }}
      >
        <span className={`cb__value${selectedLabel ? '' : ' cb__value--ph'}`}>{selectedLabel || t('combo.select')}</span>
        <ChevronDown size={16} className={`cb__chev${open ? ' cb__chev--open' : ''}`} aria-hidden="true" />
      </button>

      {open && (
        <div className="cb__panel">
          <div className="cb__search">
            <Search size={15} aria-hidden="true" />
            <input
              ref={searchRef}
              type="search"
              value={query}
              placeholder={placeholder}
              aria-label={placeholder}
              aria-controls={`${id}-list`}
              aria-activedescendant={items[active] ? `${id}-o${active}` : undefined}
              onChange={e => { setQuery(e.target.value); setActive(0) }}
              onKeyDown={onSearchKey}
            />
          </div>
          <ul id={`${id}-list`} ref={listRef} className="cb__list" role="listbox" aria-label={label}>
            {items.length === 0 && <li className="cb__empty">{t('languages.search.noResults')}</li>}
            {items.map((o, i) => (
              <li
                key={o.value || '__empty'}
                id={`${id}-o${i}`}
                role="option"
                aria-selected={o.value === value}
                className={`cb__item${i === active ? ' cb__item--active' : ''}`}
                onMouseDown={e => e.preventDefault()}
                onMouseEnter={() => setActive(i)}
                onClick={() => choose(o)}
              >
                <span className="cb__item-label">{o.label}</span>
                {o.value === value && <Check size={15} aria-hidden="true" />}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}
