import { useState, useCallback, useEffect, useRef } from 'react'
import { Leaf, Flame, Ban, X, Plus, GripVertical, ListOrdered } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { useCafeSettings } from './CafeSettingsContext'
import { currencyExponent } from '../utils/currency'
import { useDialog } from '../hooks/useDialogs'
import { useNavigationGuard, useUnsavedChanges } from '../hooks/useUnsavedChanges'
import { ALLERGEN_KEYS, toggleAllergen } from '../allergens'

// ── Types ────────────────────────────────────────────────────────────────────

const MAX_VARIANTS = 6

interface VariantDraft {
  id: string
  serverId?: string
  name: string
  price: string
}

interface MenuItemDraft {
  id: string          // local draft id
  serverId?: string
  originalUnavailable?: boolean
  name: string
  description: string
  price: string       // string for input control, parsed on save
  is_vege: boolean
  is_hot: boolean
  is_unavailable: boolean
  allergens: string[]
  variants: VariantDraft[]
}

interface MenuSectionDraft {
  id: string
  serverId?: string
  name: string
  items: MenuItemDraft[]
}

interface Props {
  token: string
  onClose: () => void
}

// ── Helpers ──────────────────────────────────────────────────────────────────

function uid() {
  return Math.random().toString(36).slice(2)
}

function emptyItem(): MenuItemDraft {
  return { id: uid(), name: '', description: '', price: '', is_vege: false, is_hot: false, is_unavailable: false, allergens: [], variants: [] }
}

function minVariantPrice(variants: VariantDraft[]): number | null {
  const prices = variants.map(v => parseFloat(v.price)).filter(p => !isNaN(p))
  return prices.length ? Math.min(...prices) : null
}

function emptySection(): MenuSectionDraft {
  return { id: uid(), name: '', items: [emptyItem()] }
}

function moveEntry<T>(entries: T[], from: number, to: number): T[] {
  if (from < 0 || to < 0 || from >= entries.length || to >= entries.length || from === to) return entries
  const next = [...entries]
  const [entry] = next.splice(from, 1)
  next.splice(to, 0, entry)
  return next
}

type SortEntry = { kind: 'section'; id: string } | { kind: 'item'; id: string; sectionId: string }

function serverToLocal(sections: ServerSection[]): MenuSectionDraft[] {
  return sections.map(s => ({
    id: s.id,
    serverId: s.id,
    name: s.name,
    items: s.items.map(it => ({
      id: it.id,
      serverId: it.id,
      originalUnavailable: it.is_unavailable,
      name: it.name,
      description: it.description ?? '',
      price: String(it.price),
      allergens: it.allergens ?? [],
      variants: (it.variants ?? []).map(v => ({ id: v.id, serverId: v.id, name: v.name, price: String(v.price) })),
      is_vege: it.is_vege,
      is_hot: it.is_hot,
      is_unavailable: it.is_unavailable,
    })),
  }))
}

// ── Server types ─────────────────────────────────────────────────────────────

interface ServerItem {
  id: string
  name: string
  description?: string
  price: number
  position: number
  is_vege: boolean
  is_hot: boolean
  is_unavailable: boolean
  allergens?: string[]
  variants?: { id: string; name: string; price: number }[]
}

interface ServerSection {
  id: string
  name: string
  position: number
  items: ServerItem[]
}

// ── Badge component ──────────────────────────────────────────────────────────

function Badge({ label, icon, active, onClick, color }: {
  label: string; icon: React.ReactNode; active: boolean; onClick: () => void; color: string
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      style={{
        appearance: 'none',
        display: 'inline-flex',
        alignItems: 'center',
        gap: '0.3rem',
        border: `1.5px solid ${active ? color : 'var(--border)'}`,
        background: active ? color : 'var(--surface)',
        color: active ? '#fff' : 'var(--text-muted)',
        borderRadius: '100px',
        padding: '3px 11px',
        fontSize: '0.72rem',
        fontWeight: 600,
        letterSpacing: '0.05em',
        cursor: 'pointer',
        transition: 'all 0.15s',
        fontFamily: 'inherit',
        lineHeight: '1.6',
        whiteSpace: 'nowrap',
      }}
    >
      {icon}
      {label}
    </button>
  )
}

// ── Warianty ────────────────────────────────────────────────────────────────

function VariantList({ item, currency, step, onChange }: {
  item: MenuItemDraft
  currency: string
  step: string
  onChange: (patch: Partial<MenuItemDraft>) => void
}) {
  const { t } = useI18n()
  const { variants } = item
  const update = (id: string, patch: Partial<VariantDraft>) =>
    onChange({ variants: variants.map(v => v.id === id ? { ...v, ...patch } : v) })
  const add = () => onChange({
    // pierwszy wariant przejmuje dotychczasową cenę produktu
    variants: [...variants, { id: uid(), name: '', price: variants.length ? '' : item.price }],
  })
  const remove = (v: VariantDraft) => {
    const rest = variants.filter(x => x.id !== v.id)
    onChange(rest.length ? { variants: rest } : { variants: rest, price: v.price })
  }

  return (
    <div className="me-variants" role="group" aria-label={t('menuEditor.variants')}>
      {variants.length > 0 && (
        <span className="me-label">{t('menuEditor.variants')} ({variants.length}/{MAX_VARIANTS})</span>
      )}
      {variants.map(v => (
        <div key={v.id} className="me-variant">
          <input className="me-input me-variant__name" type="text" maxLength={50} value={v.name}
            aria-label={t('menuEditor.variantName')} placeholder={t('menuEditor.variantPlaceholder')}
            onChange={e => update(v.id, { name: e.target.value })} />
          <input className="me-input me-input--price me-variant__price" type="number" min="0" step={step}
            value={v.price} aria-label={t('menuEditor.price', { currency })}
            placeholder={t('menuEditor.price', { currency })}
            onChange={e => update(v.id, { price: e.target.value })} />
          <button type="button" className="me-remove-btn me-remove-item" onClick={() => remove(v)}
            title={t('menuEditor.removeVariant')} aria-label={t('menuEditor.removeVariant')}>
            <X size={13} />
          </button>
        </div>
      ))}
      {variants.length < MAX_VARIANTS && (
        <button type="button" className="link-btn me-variants__add" onClick={add}>
          <Plus size={13} /> {t('menuEditor.addVariant')}
        </button>
      )}
    </div>
  )
}

// ── Main component ────────────────────────────────────────────────────────────

export default function MenuEditor({ token, onClose }: Props) {
  const { t, tApi } = useI18n()
  const { currency } = useCafeSettings()
  const exp = currencyExponent(currency)
  const [sections, setSections] = useState<MenuSectionDraft[]>(() => [emptySection()])
  const [savedSnapshot, setSavedSnapshot] = useState(() => JSON.stringify(sections))
  const dirty = JSON.stringify(sections) !== savedSnapshot
  useUnsavedChanges(dirty)
  const guard = useNavigationGuard()
  const requestClose = () => guard(onClose)
  const [loading, setLoading] = useState(false)
  const [fetchingMenu, setFetchingMenu] = useState(true)
  const [saveError, setSaveError] = useState<string | null>(null)
  const [saveSuccess, setSaveSuccess] = useState(false)
  const [hasExisting, setHasExisting] = useState(false)
  const [sorting, setSorting] = useState(false)
  const [dragging, setDragging] = useState<SortEntry | null>(null)
  const dragRef = useRef<SortEntry | null>(null)
  const sortBodyRef = useRef<HTMLDivElement>(null)
  const dlg = useDialog<HTMLDivElement>(requestClose, !fetchingMenu)

  // Load existing menu on mount
  useEffect(() => {
    let cancelled = false
    ;(async () => {
      try {
        const res = await fetch(`${API_URL}/menu`, {
          headers: { Authorization: `Bearer ${token}` },
        })
        if (res.ok && !cancelled) {
          const data = await res.json()
          if (data.sections && data.sections.length > 0) {
            const loaded = serverToLocal(data.sections)
            setSections(loaded)
            setSavedSnapshot(JSON.stringify(loaded))
            setHasExisting(true)
          }
        }
      } catch {
        // network error – start fresh
      } finally {
        if (!cancelled) setFetchingMenu(false)
      }
    })()
    return () => { cancelled = true }
  }, [token])

  // ── Section mutations ────────────────────────────────────────────────

  const addSection = () => {
    setSections(prev => [...prev, emptySection()])
    setSaveSuccess(false)
  }

  const removeSection = (sid: string) => {
    setSections(prev => prev.filter(s => s.id !== sid))
    setSaveSuccess(false)
  }

  const updateSectionName = (sid: string, name: string) => {
    setSections(prev => prev.map(s => s.id === sid ? { ...s, name } : s))
    setSaveSuccess(false)
  }

  // ── Item mutations ───────────────────────────────────────────────────

  const addItem = (sid: string) => {
    setSections(prev => prev.map(s =>
      s.id === sid ? { ...s, items: [...s.items, emptyItem()] } : s
    ))
    setSaveSuccess(false)
  }

  const removeItem = (sid: string, iid: string) => {
    setSections(prev => prev.map(s =>
      s.id === sid ? { ...s, items: s.items.filter(it => it.id !== iid) } : s
    ))
    setSaveSuccess(false)
  }

  const updateItem = useCallback((sid: string, iid: string, patch: Partial<MenuItemDraft>) => {
    setSections(prev => prev.map(s =>
      s.id === sid
        ? { ...s, items: s.items.map(it => it.id === iid ? { ...it, ...patch } : it) }
        : s
    ))
    setSaveSuccess(false)
  }, [])

  function moveSorted(entry: SortEntry, targetId: string) {
    setSections(prev => {
      if (entry.kind === 'section') {
        return moveEntry(prev, prev.findIndex(s => s.id === entry.id), prev.findIndex(s => s.id === targetId))
      }
      return prev.map(s => s.id === entry.sectionId
        ? { ...s, items: moveEntry(s.items, s.items.findIndex(i => i.id === entry.id), s.items.findIndex(i => i.id === targetId)) }
        : s)
    })
    setSaveSuccess(false)
  }

  function moveByKeyboard(entry: SortEntry, direction: number) {
    const entries = entry.kind === 'section' ? sections : sections.find(s => s.id === entry.sectionId)?.items ?? []
    const target = entries[entries.findIndex(e => e.id === entry.id) + direction]
    if (target) moveSorted(entry, target.id)
  }

  function handleSortMove(e: React.PointerEvent<HTMLDivElement>) {
    const active = dragRef.current
    if (!active || !e.currentTarget.hasPointerCapture(e.pointerId)) return
    const hit = document.elementFromPoint(e.clientX, e.clientY)
    const target = hit?.closest<HTMLElement>(active.kind === 'section' ? '[data-sort-section]' : '[data-sort-item]')
    if (!target || !e.currentTarget.contains(target)) return
    if (active.kind === 'item' && target.dataset.sortParent !== active.sectionId) return
    const targetId = active.kind === 'section' ? target.dataset.sortSection : target.dataset.sortItem
    if (!targetId || targetId === active.id) return
    const entries = active.kind === 'section' ? sections : sections.find(s => s.id === active.sectionId)?.items ?? []
    const from = entries.findIndex(item => item.id === active.id)
    const to = entries.findIndex(item => item.id === targetId)
    const rect = target.getBoundingClientRect()
    if ((to > from && e.clientY >= rect.top + rect.height / 2) || (to < from && e.clientY <= rect.top + rect.height / 2)) {
      moveSorted(active, targetId)
    }
  }

  function sortHandle(entry: SortEntry, label: string) {
    return (
      <button
        type="button" className="me-sort-handle" aria-label={label} title={label}
        onPointerDown={e => {
          if (e.button !== 0 || dragRef.current) return
          e.preventDefault()
          sortBodyRef.current?.setPointerCapture(e.pointerId)
          dragRef.current = entry
          setDragging(entry)
        }}
        onKeyDown={e => {
          if (e.key === 'ArrowUp' || e.key === 'ArrowDown') {
            e.preventDefault()
            moveByKeyboard(entry, e.key === 'ArrowUp' ? -1 : 1)
          }
        }}
      ><GripVertical size={19} aria-hidden="true" /></button>
    )
  }

  // ── Save ─────────────────────────────────────────────────────────────

  const handleSave = async () => {
    setSaveError(null)
    setSaveSuccess(false)

    // Basic validation
    for (const sec of sections) {
      if (!sec.name.trim()) {
        setSaveError(t('menuEditor.err.sectionName'))
        return
      }
      for (const it of sec.items) {
        if (!it.name.trim()) {
          setSaveError(t('menuEditor.err.itemName', { section: sec.name }))
          return
        }
        const names = new Set<string>()
        for (const v of it.variants) {
          const name = v.name.trim().toLocaleLowerCase()
          if (!name) {
            setSaveError(t('menuEditor.err.variantName', { item: it.name }))
            return
          }
          if (names.has(name)) {
            setSaveError(t('menuEditor.err.variantDuplicate', { item: it.name }))
            return
          }
          names.add(name)
          const variantPrice = parseFloat(v.price)
          if (isNaN(variantPrice) || variantPrice < 0) {
            setSaveError(t('menuEditor.err.price', { section: sec.name, item: `${it.name} – ${v.name}` }))
            return
          }
        }
        const price = it.variants.length ? 0 : parseFloat(it.price)
        if (isNaN(price) || price < 0) {
          setSaveError(t('menuEditor.err.price', { section: sec.name, item: it.name }))
          return
        }
      }
    }

    setLoading(true)
    try {
      const body = {
        sections: sections.map((s, si) => ({
          id: s.serverId,
          name: s.name.trim(),
          position: si,
          items: s.items.map((it, ii) => ({
            id: it.serverId,
            name: it.name.trim(),
            description: it.description.trim() || null,
            price: it.variants.length ? minVariantPrice(it.variants)! : parseFloat(it.price),
            variants: it.variants.map((v, vi) => ({
              id: v.serverId, name: v.name.trim(), price: parseFloat(v.price), position: vi,
            })),
            allergens: it.allergens,
            position: ii,
            is_vege: it.is_vege,
            is_hot: it.is_hot,
            ...(!it.serverId || it.is_unavailable !== it.originalUnavailable
              ? { is_unavailable: it.is_unavailable } : {}),
          })),
        })),
      }
      const res = await fetch(`${API_URL}/menu`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify(body),
      })
      if (!res.ok) {
        const err = await res.json().catch(() => null)
        setSaveError(tApi(err?.detail, 'menuEditor.err.save'))
        return
      }
      const saved: { sections: ServerSection[] } = await res.json()
      const loaded = serverToLocal(saved.sections)
      setSections(loaded)
      setHasExisting(true)
      setSavedSnapshot(JSON.stringify(loaded))
      setSaveSuccess(true)
      setSorting(false)
    } catch {
      setSaveError(t('common.genericError'))
    } finally {
      setLoading(false)
    }
  }

  // ── Render ───────────────────────────────────────────────────────────

  if (fetchingMenu) {
    return (
      <div className="menu-editor-overlay">
        <div className="menu-editor" {...dlg.props}>
          <div className="loading-state">
            <div className="loading-spinner" />
            <p>{t('menuEditor.loading')}</p>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="menu-editor-overlay" onClick={e => { if (e.target === e.currentTarget) requestClose() }}>
      <div className="menu-editor" {...dlg.props}>
        {/* Header */}
        <div className="me-header">
          <div>
            <div className="me-eyebrow">{t('menuEditor.eyebrow')}</div>
            <h2 className="me-title">{hasExisting ? t('menuEditor.titleEdit') : t('menuEditor.titleCreate')}</h2>
          </div>
          <button className="me-close" type="button" onClick={requestClose} aria-label={t('menuEditor.close')}><X size={16} /></button>
        </div>

        {/* Body */}
        <div className="me-body" ref={sortBodyRef} inert={loading} onPointerMove={handleSortMove}
          onLostPointerCapture={() => { dragRef.current = null; setDragging(null) }}>
          {sorting ? (
            <div className="me-sort-list">
              {sections.map((sec, si) => (
                <div key={sec.id} data-sort-section={sec.id} className={`me-sort-section${dragging?.kind === 'section' && dragging.id === sec.id ? ' me-sort-active' : ''}`}>
                  <div className="me-sort-section-header">
                    {sortHandle({ kind: 'section', id: sec.id }, t('menuEditor.moveSection'))}
                    <span className="me-section-number">{String(si + 1).padStart(2, '0')}</span>
                    <strong>{sec.name || t('menuEditor.sectionPlaceholder')}</strong>
                  </div>
                  <div className="me-sort-items">
                    {sec.items.map(item => (
                      <div key={item.id} data-sort-item={item.id} data-sort-parent={sec.id} className={`me-sort-item${dragging?.kind === 'item' && dragging.id === item.id ? ' me-sort-active' : ''}`}>
                        {sortHandle({ kind: 'item', id: item.id, sectionId: sec.id }, t('menuEditor.moveItem'))}
                        <span>{item.name || t('menuEditor.itemNamePlaceholder')}</span>
                      </div>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          ) : <>
          {sections.map((sec, si) => (
            <div key={sec.id} className="me-section">
              {/* Section header */}
              <div className="me-section-header">
                <div className="me-section-header-left">
                  <span className="me-section-number">{String(si + 1).padStart(2, '0')}</span>
                  <input
                    className="me-section-name-input"
                    type="text"
                    value={sec.name}
                    onChange={e => updateSectionName(sec.id, e.target.value)}
                    placeholder={t('menuEditor.sectionPlaceholder')}
                    aria-label={t('menuEditor.sectionAria')}
                  />
                </div>
                {sections.length > 1 && (
                  <button
                    type="button"
                    className="me-remove-btn me-remove-section"
                    onClick={() => removeSection(sec.id)}
                    title={t('menuEditor.removeSection')}
                  >
                    {t('menuEditor.removeSection')}
                  </button>
                )}
              </div>

              {/* Items */}
              <div className="me-items">
                {sec.items.map((item) => (
                  <div key={item.id} className="me-item">
                    <div className="me-item-row me-item-row--main">
                      <div className="me-item-name-wrap">
                        <label className="me-label">{t('menuEditor.itemName')}</label>
                        <input
                          className="me-input"
                          type="text"
                          value={item.name}
                          onChange={e => updateItem(sec.id, item.id, { name: e.target.value })}
                          placeholder={t('menuEditor.itemNamePlaceholder')}
                        />
                      </div>
                      <div className="me-item-price-wrap">
                        <label className="me-label">{t(item.variants.length ? 'menuEditor.priceFrom' : 'menuEditor.price', { currency })}</label>
                        <input
                          className="me-input me-input--price"
                          type="number"
                          min="0"
                          step={exp === 0 ? '1' : '0.01'}
                          value={item.variants.length ? String(minVariantPrice(item.variants) ?? '') : item.price}
                          disabled={item.variants.length > 0}
                          onChange={e => updateItem(sec.id, item.id, { price: e.target.value })}
                          placeholder={exp === 0 ? '0' : '0.00'}
                        />
                      </div>
                      <button
                        type="button"
                        className="me-remove-btn me-remove-item"
                        onClick={() => removeItem(sec.id, item.id)}
                        title={t('menuEditor.removeItem')}
                        disabled={sec.items.length === 1}
                      >
                        <X size={13} />
                      </button>
                    </div>

                    <div className="me-item-row">
                      <div style={{ flex: 1 }}>
                        <label className="me-label">{t('menuEditor.description')}</label>
                        <input
                          className="me-input"
                          type="text"
                          value={item.description}
                          onChange={e => updateItem(sec.id, item.id, { description: e.target.value })}
                          placeholder={t('menuEditor.descriptionPlaceholder')}
                        />
                      </div>
                    </div>

                    <VariantList item={item} currency={currency} step={exp === 0 ? '1' : '0.01'}
                      onChange={patch => updateItem(sec.id, item.id, patch)} />

                    <div className="me-item-badges">
                      <Badge
                        label={t('menu.badge.vege')}
                        icon={<Leaf size={12} />}
                        active={item.is_vege}
                        onClick={() => updateItem(sec.id, item.id, { is_vege: !item.is_vege })}
                        color="#2E7D32"
                      />
                      <Badge
                        label={t('menu.badge.hot')}
                        icon={<Flame size={12} />}
                        active={item.is_hot}
                        onClick={() => updateItem(sec.id, item.id, { is_hot: !item.is_hot })}
                        color="#B23B3B"
                      />
                      <Badge
                        label={t('menu.badge.unavailable')}
                        icon={<Ban size={12} />}
                        active={item.is_unavailable}
                        onClick={() => updateItem(sec.id, item.id, { is_unavailable: !item.is_unavailable })}
                        color="#8A7362"
                      />
                    </div>

                    <details className="me-allergens">
                      <summary>
                        <span className="me-label">{t('menuEditor.allergens')}</span>
                        <span className="me-allergens__sum">
                          {item.allergens.length
                            ? item.allergens.map(k => t(`allergen.${k}`)).join(', ')
                            : t('menuEditor.allergens.none')}
                        </span>
                      </summary>
                      <div className="me-allergens__list" role="group" aria-label={t('menuEditor.allergens')}>
                        {ALLERGEN_KEYS.map(k => (
                          <button
                            key={k}
                            type="button"
                            className="me-allergen"
                            aria-pressed={item.allergens.includes(k)}
                            onClick={() => updateItem(sec.id, item.id, { allergens: toggleAllergen(item.allergens, k) })}
                          >
                            {t(`allergen.${k}`)}
                          </button>
                        ))}
                      </div>
                    </details>
                  </div>
                ))}

                <button
                  type="button"
                  className="me-add-item-btn"
                  onClick={() => addItem(sec.id)}
                >
                  <Plus size={14} />
                  {t('menuEditor.addItem')}
                </button>
              </div>
            </div>
          ))}

          <button type="button" className="me-add-section-btn" onClick={addSection}>
            <Plus size={16} />
            {t('menuEditor.addSection')}
          </button>
          </>}
        </div>

        {/* Footer */}
        <div className="me-footer">
          {saveError && <div className="form-error" role="alert">{saveError}</div>}
          {saveSuccess && <div className="form-success" role="status">{t('menuEditor.saved')}</div>}
          <div className="me-footer-actions">
            <button type="button" className="btn btn--outline-dark me-sort-toggle" disabled={loading} onClick={() => { setSorting(v => !v); setSaveError(null); setSaveSuccess(false) }}>
              <ListOrdered size={16} /> {sorting ? t('menuEditor.backToEdit') : t('menuEditor.reorder')}
            </button>
            <button type="button" className="btn btn--outline-dark" onClick={requestClose}>
              {t('common.cancel')}
            </button>
            <button
              type="button"
              className="btn btn--primary"
              style={{ width: 'auto', minWidth: '160px' }}
              onClick={handleSave}
              disabled={loading}
            >
              {loading ? t('menuEditor.saving') : t('menuEditor.save')}
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
