"""Warianty produktów w caffenacci.customer.
Uruchom z głównego katalogu repo:  python dodaj_warianty.py
Najpierw sprawdza wszystkie miejsca zmian, dopiero potem zapisuje (albo nie zmienia nic)."""
import sys
from pathlib import Path

SRC = Path("caffenacci.customer/src")
CP = SRC / "components/CafePage"

MENU_ORDERING = r"""import { useState, lazy, Suspense } from 'react'
import { useI18n } from '../../i18n/I18nProvider'
import { formatCurrency } from '../../i18n/localeFormat'
import VariantModal from './VariantModal'

const CheckoutModal = lazy(() => import('./CheckoutModal'))
const prefetchCheckout = () => { void import('./CheckoutModal') }

interface WeeklyHours { day_of_week: number; open_time: string | null; close_time: string | null }
interface HourException { date: string; is_closed: boolean; open_time: string | null; close_time: string | null }

export interface MenuVariant { id: string; name: string; price: number }
export interface MenuItem {
  id: string
  name: string
  description: string | null
  price: number           // przy wariantach: cena najtańszego
  is_vege: boolean
  is_hot: boolean
  is_unavailable: boolean
  allergens?: string[]
  variants?: MenuVariant[]
}
interface MenuSection { id: string; name: string; items: MenuItem[] }
interface CartLine { key: string; item: MenuItem; variant?: MenuVariant; qty: number }
const MAX_ORDER_UNITS = 20

// Klucz pozycji w koszyku: produkt + wariant
const lineKey = (itemId: string, variantId?: string) => `${itemId}:${variantId ?? ''}`

interface Props {
  cafeId: string
  sections: MenuSection[]
  ordersEnabled: boolean
  requireLogin: (action: () => void) => void
  authToken: string | null
  weeklyHours: WeeklyHours[]
  hourExceptions: HourException[]
  previewMode?: boolean
}

/** Lista alergenów pozycji menu — nic nie renderuje, gdy brak deklaracji. */
function AllergenList({ keys }: { keys: string[] }) {
  const { t } = useI18n()
  const known = keys.filter(k => t.has(`allergen.${k}`))
  if (known.length === 0) return null
  return (
    <div className="cp-allergens">
      <span className="cp-allergens__label">{t('menu.allergens')}:</span>
      <ul className="cp-allergens__list">
        {known.map(k => (
          <li key={k} className="cp-allergen">{t(`allergen.${k}`)}</li>
        ))}
      </ul>
    </div>
  )
}

export default function MenuOrdering({
  cafeId, sections, ordersEnabled, requireLogin, authToken, weeklyHours, hourExceptions,
  previewMode = false,
}: Props) {
  const { t, fmt } = useI18n()
  const money = (n: number) => formatCurrency(n, fmt)

  const [cart, setCart] = useState<Record<string, CartLine>>({})
  const [picking, setPicking] = useState<MenuItem | null>(null)
  const [checkoutOpen, setCheckoutOpen] = useState(false)
  const [success, setSuccess] = useState<string | null>(null)

  const addLine = (item: MenuItem, variant?: MenuVariant) => {
    const key = lineKey(item.id, variant?.id)
    setCart(prev => {
      if (Object.values(prev).reduce((sum, line) => sum + line.qty, 0) >= MAX_ORDER_UNITS) return prev
      return { ...prev, [key]: { key, item, variant, qty: (prev[key]?.qty ?? 0) + 1 } }
    })
  }

  // Bez wskazanego wariantu produkt z wariantami najpierw otwiera okno wyboru.
  const addToCart = (item: MenuItem, variant?: MenuVariant) => {
    if (item.is_unavailable || !ordersEnabled || previewMode) return
    prefetchCheckout()
    requireLogin(() => {
      if (!variant && item.variants?.length) setPicking(item)
      else addLine(item, variant)
    })
  }

  const decFromCart = (key: string) => {
    setCart(prev => {
      const existing = prev[key]
      if (!existing) return prev
      if (existing.qty <= 1) {
        const rest = { ...prev }
        delete rest[key]
        return rest
      }
      return { ...prev, [key]: { ...existing, qty: existing.qty - 1 } }
    })
  }

  const lines = Object.values(cart)
  const totalQty = lines.reduce((s, l) => s + l.qty, 0)
  const totalPrice = lines.reduce((s, l) => s + l.qty * (l.variant?.price ?? l.item.price), 0)

  const stepper = (item: MenuItem, qty: number, variant?: MenuVariant) => (
    <div className="cp-qty-stepper">
      <button type="button" onClick={() => decFromCart(lineKey(item.id, variant?.id))}>−</button>
      <span>{qty}</span>
      <button type="button" disabled={totalQty >= MAX_ORDER_UNITS} onClick={() => addToCart(item, variant)}>+</button>
    </div>
  )

  return (
    <div className="cp-menu">
      {sections.map(sec => (
        <div key={sec.id} className="cp-menu-section">
          <h3 className="cp-menu-section__name">{sec.name}</h3>
          <div className="cp-menu-items">
            {sec.items.map(item => {
              const variants = item.variants ?? []
              const hasVariants = variants.length > 0
              const inCart = hasVariants ? 0 : cart[lineKey(item.id)]?.qty ?? 0
              return (
                <div key={item.id} className={`cp-menu-item${item.is_unavailable ? ' cp-menu-item--unavailable' : ''}`}>
                  <div className="cp-menu-item__info">
                    <div className="cp-menu-item__name">
                      {item.name}
                      {item.is_vege && <span className="menu-badge menu-badge--vege">{t('menu.badge.vege')}</span>}
                      {item.is_hot && <span className="menu-badge menu-badge--hot">{t('menu.badge.hot')}</span>}
                      {item.is_unavailable && <span className="menu-badge menu-badge--unavail">{t('menu.badge.unavailable')}</span>}
                    </div>
                    {item.description && <div className="cp-menu-item__desc">{item.description}</div>}
                    {item.allergens && item.allergens.length > 0 && <AllergenList keys={item.allergens} />}
                    <div className="cp-menu-item__price">
                      {hasVariants ? t('menu.price_from', { price: money(item.price) }) : money(item.price)}
                    </div>
                    {hasVariants && (
                      <ul className="cp-variants">
                        {variants.map(v => {
                          const qty = cart[lineKey(item.id, v.id)]?.qty ?? 0
                          return (
                            <li key={v.id} className="cp-variants__row">
                              <span className="cp-variants__name">{v.name}</span>
                              <span className="cp-variants__price">{money(v.price)}</span>
                              {ordersEnabled && !item.is_unavailable && qty > 0 && stepper(item, qty, v)}
                            </li>
                          )
                        })}
                      </ul>
                    )}
                  </div>

                  {ordersEnabled && !item.is_unavailable && (
                    inCart > 0 ? stepper(item, inCart) : (
                      <button
                        type="button"
                        className="cp-add-btn"
                        data-track="menu_add"
                        onClick={() => addToCart(item)}
                        disabled={previewMode || totalQty >= MAX_ORDER_UNITS}
                        title={previewMode ? t('preview.unavailable') : undefined}
                      >
                        {t('menu.add')}
                      </button>
                    )
                  )}
                </div>
              )
            })}
          </div>
        </div>
      ))}

      {!ordersEnabled && (
        <p className="cp-muted-note">{t('menu.orders_disabled')}</p>
      )}

      {success && <div className="form-success" style={{ marginTop: '1rem' }}>{success}</div>}

      {ordersEnabled && totalQty > 0 && (
        <div className="cp-cart-bar">
          <span>{t('menu.cart_summary', { count: totalQty, total: money(totalPrice) })}</span>
          {totalQty >= MAX_ORDER_UNITS && <span role="status">{t('menu.order_limit')}</span>}
          <button type="button" className="btn btn--primary" data-track="checkout_open" style={{ width: 'auto', marginTop: 0 }}
            onMouseEnter={prefetchCheckout}
            onClick={() => requireLogin(() => setCheckoutOpen(true))}>
            {t('menu.order')} <span className="cp-dir-arrow" aria-hidden="true">→</span>
          </button>
        </div>
      )}

      {picking && (
        <VariantModal
          item={picking}
          onClose={() => setPicking(null)}
          onAdd={variant => { addLine(picking, variant); setPicking(null) }}
        />
      )}

      {checkoutOpen && (
        <Suspense fallback={null}>
          <CheckoutModal
            cafeId={cafeId}
            authToken={authToken}
            lines={lines}
            weeklyHours={weeklyHours}
            hourExceptions={hourExceptions}
            previewMode={previewMode}
            onClose={() => setCheckoutOpen(false)}
            onSuccess={() => {
              setCart({})
              setCheckoutOpen(false)
              setSuccess(t('menu.order_success'))
              setTimeout(() => setSuccess(null), 7000)
            }}
          />
        </Suspense>
      )}
    </div>
  )
}
"""

VARIANT_MODAL = r"""import { useState } from 'react'
import { X } from 'lucide-react'
import { useI18n } from '../../i18n/I18nProvider'
import { formatCurrency } from '../../i18n/localeFormat'
import { useDialog } from '../../hooks/useDialogs'
import type { MenuItem, MenuVariant } from './MenuOrdering'

interface Props {
  item: MenuItem
  onClose: () => void
  onAdd: (variant: MenuVariant) => void
}

export default function VariantModal({ item, onClose, onAdd }: Props) {
  const { t, fmt } = useI18n()
  const dlg = useDialog(onClose)
  const [selectedId, setSelectedId] = useState<string | null>(null)
  const selected = item.variants?.find(v => v.id === selectedId)
  const money = (n: number) => formatCurrency(n, fmt)

  return (
    <div className="menu-editor-overlay" onClick={e => { if (e.target === e.currentTarget) onClose() }}>
      <div className="menu-editor" {...dlg.props} aria-labelledby={dlg.titleId} style={{ maxWidth: 420, height: 'auto' }}>
        <div className="me-header">
          <div>
            <div className="me-eyebrow">{t('variant.choose')}</div>
            <h2 className="me-title" id={dlg.titleId}>{item.name}</h2>
          </div>
          <button className="me-close" type="button" onClick={onClose} aria-label={t('common.close')}><X size={16} /></button>
        </div>

        <div className="me-body">
          <fieldset className="cp-variant-picker">
            {item.variants?.map(v => (
              <label key={v.id} className="cp-variant-picker__option">
                <input type="radio" name={`variant-${item.id}`} checked={selectedId === v.id}
                  onChange={() => setSelectedId(v.id)} />
                <span className="cp-variants__name">{v.name}</span>
                <span className="cp-variants__price">{money(v.price)}</span>
              </label>
            ))}
          </fieldset>
        </div>

        <div className="me-footer">
          <div className="me-footer-actions">
            <button type="button" className="btn btn--outline-dark" onClick={onClose}>{t('common.cancel')}</button>
            <button type="button" className="btn btn--primary" style={{ width: 'auto' }}
              disabled={!selected} onClick={() => selected && onAdd(selected)}>
              {t('variant.add', {
                price: selected ? money(selected.price) : t('menu.price_from', { price: money(item.price) }),
              })}
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
"""

CSS = """
/* ── Warianty produktów ───────────────────────────── */
.cp-variants { grid-column: 1 / -1; list-style: none; margin: .5rem 0 0; padding: 0; }
.cp-variants__row { display: flex; align-items: center; gap: .75rem; min-height: 1.75rem; font-size: .875rem; }
.cp-variants__name { flex: 1; min-width: 0; overflow-wrap: anywhere; }
.cp-variants__price { white-space: nowrap; font-variant-numeric: tabular-nums; }
.cafe-page .cp-variants .cp-qty-stepper { flex: 0 0 auto; margin: 0; align-self: center; }
.cp-variant-picker { border: 0; margin: 0; padding: 0; min-width: 0; }
.cp-variant-picker__option {
  display: flex; align-items: center; gap: .75rem; min-height: 48px; cursor: pointer;
  border-bottom: 1px solid var(--border); color: var(--text-dark);
}
.cp-variant-picker__option input { accent-color: var(--gold); }
"""

# plik -> [(stary fragment, nowy fragment)]
EDITS = {
    CP / "CheckoutModal.tsx": [
        ("""export interface CheckoutLine {
  item: { id: string; name: string; price: number }
""", """export interface CheckoutLine {
  key: string
  item: { id: string; name: string; price: number }
  variant?: { id: string; name: string; price: number }
"""),
        ("s + l.qty * l.item.price, 0)", "s + l.qty * (l.variant?.price ?? l.item.price), 0)"),
        ("<div key={l.item.id} className=\"ord-item-row\"", "<div key={l.key} className=\"ord-item-row\""),
        ('<span className="ord-item-row__name">{l.item.name}</span>',
         '<span className="ord-item-row__name">{l.variant ? `${l.item.name} (${l.variant.name})` : l.item.name}</span>'),
        ("formatCurrency(l.item.price * l.qty, fmt)",
         "formatCurrency((l.variant?.price ?? l.item.price) * l.qty, fmt)"),
        ("menu_item_id: l.item.id, name: l.item.name, price: l.item.price, quantity: l.qty,",
         "menu_item_id: l.item.id, variant_id: l.variant?.id ?? null,\n"
         "            name: l.item.name, price: l.variant?.price ?? l.item.price, quantity: l.qty,"),
    ],
    CP / "CafePage.tsx": [
        ("  allergens?: string[]\n}\ninterface MenuSection",
         "  allergens?: string[]\n  variants?: { id: string; name: string; price: number }[]\n}\ninterface MenuSection"),
    ],
    SRC / "i18n/localizeSite.ts": [
        ("items: { name: string; description: string | null }[]",
         "items: { name: string; description: string | null; variants?: { name: string }[] }[]"),
        ("items: s.items.map(i => ({ ...i, name: tr(i.name), description: tr(i.description) })),",
         "items: s.items.map(i => ({\n"
         "        ...i, name: tr(i.name), description: tr(i.description),\n"
         "        variants: i.variants?.map(v => ({ ...v, name: tr(v.name) })),\n"
         "      })),"),
    ],
    SRC / "i18n/apiError.tsx": [
        ("  'Ta pozycja jest obecnie niedostępna.': 'api.order_item_unavailable',\n",
         "  'Ta pozycja jest obecnie niedostępna.': 'api.order_item_unavailable',\n"
         "  'Wybrany wariant nie jest już dostępny.': 'api.variant_gone',\n"),
        ("    const patterns: [RegExp, string][] = [\n",
         "    const patterns: [RegExp, string][] = [\n"
         "      [/^Wybierz wariant pozycji „(.+)”\\.$/, 'api.variant_required'],\n"),
    ],
    SRC / "i18n/system/pl.json": [
        ('"menu.order_limit": "Limit zamówienia wynosi 20 sztuk.",',
         '"menu.order_limit": "Limit zamówienia wynosi 20 sztuk.",\n'
         '  "menu.price_from": "od {price}", "variant.choose": "Wybierz wariant", "variant.add": "Dodaj · {price}",\n'
         '  "api.variant_gone": "Wybrany wariant nie jest już dostępny.",\n'
         '  "api.variant_required": "Wybierz wariant pozycji „{value}”.",'),
    ],
    SRC / "i18n/system/en.json": [
        ('"menu.order_limit": "An order can contain up to 20 units.",',
         '"menu.order_limit": "An order can contain up to 20 units.",\n'
         '  "menu.price_from": "from {price}", "variant.choose": "Choose an option", "variant.add": "Add · {price}",\n'
         '  "api.variant_gone": "The selected option is no longer available.",\n'
         '  "api.variant_required": "Choose an option for “{value}”.",'),
    ],
}


def read(path):
    raw = path.read_bytes().decode("utf-8")
    return raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"


def write(path, text, newline):
    path.write_bytes(text.replace("\n", newline).encode("utf-8"))


def main():
    if not SRC.is_dir():
        sys.exit("Uruchom skrypt z głównego katalogu repozytorium.")
    if (CP / "VariantModal.tsx").exists():
        sys.exit("VariantModal.tsx już istnieje - zmiany były już wprowadzone. Nic nie zmieniono.")

    out, problems = {}, []
    for path, edits in EDITS.items():
        text, nl = read(path)
        for old, new in edits:
            if text.count(old) != 1:
                problems.append(f"{path}: fragment występuje {text.count(old)}x: {old.splitlines()[0]!r}")
            else:
                text = text.replace(old, new)
        out[path] = (text, nl)
    if problems:
        sys.exit("Nic nie zmieniono:\n" + "\n".join(problems))

    css, css_nl = read(CP / "cafePage.css")
    out[CP / "cafePage.css"] = (css + CSS, css_nl)
    _, nl = read(CP / "MenuOrdering.tsx")
    out[CP / "MenuOrdering.tsx"] = (MENU_ORDERING, nl)
    out[CP / "VariantModal.tsx"] = (VARIANT_MODAL, nl)

    for path, (text, newline) in out.items():
        write(path, text, newline)
        print("OK", path)


if __name__ == "__main__":
    main()
