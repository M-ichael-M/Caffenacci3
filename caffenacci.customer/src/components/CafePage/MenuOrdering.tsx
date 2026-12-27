import { useState, lazy, Suspense } from 'react'
import { useI18n } from '../../i18n/I18nProvider'
import { formatCurrency } from '../../i18n/localeFormat'

const CheckoutModal = lazy(() => import('./CheckoutModal'))
const prefetchCheckout = () => { void import('./CheckoutModal') }

interface WeeklyHours { day_of_week: number; open_time: string | null; close_time: string | null }
interface HourException { date: string; is_closed: boolean; open_time: string | null; close_time: string | null }

interface MenuItem {
  id: string
  name: string
  description: string | null
  price: number
  is_vege: boolean
  is_hot: boolean
  is_unavailable: boolean
  allergens?: string[]
}
interface MenuSection { id: string; name: string; items: MenuItem[] }
interface CartLine { item: MenuItem; qty: number }
const MAX_ORDER_UNITS = 20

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
  const [checkoutOpen, setCheckoutOpen] = useState(false)
  const [success, setSuccess] = useState<string | null>(null)

  const addToCart = (item: MenuItem) => {
    if (item.is_unavailable || !ordersEnabled || previewMode) return
    prefetchCheckout()
    requireLogin(() => {
      setCart(prev => {
        if (Object.values(prev).reduce((sum, line) => sum + line.qty, 0) >= MAX_ORDER_UNITS) return prev
        const existing = prev[item.id]
        return { ...prev, [item.id]: { item, qty: (existing?.qty ?? 0) + 1 } }
      })
    })
  }

  const decFromCart = (itemId: string) => {
    setCart(prev => {
      const existing = prev[itemId]
      if (!existing) return prev
      if (existing.qty <= 1) {
        const rest = { ...prev }
        delete rest[itemId]
        return rest
      }
      return { ...prev, [itemId]: { ...existing, qty: existing.qty - 1 } }
    })
  }

  const lines = Object.values(cart)
  const totalQty = lines.reduce((s, l) => s + l.qty, 0)
  const totalPrice = lines.reduce((s, l) => s + l.qty * l.item.price, 0)

  return (
    <div className="cp-menu">
      {sections.map(sec => (
        <div key={sec.id} className="cp-menu-section">
          <h3 className="cp-menu-section__name">{sec.name}</h3>
          <div className="cp-menu-items">
            {sec.items.map(item => {
              const inCart = cart[item.id]?.qty ?? 0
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
                    <div className="cp-menu-item__price">{money(item.price)}</div>
                  </div>

                  {ordersEnabled && !item.is_unavailable && (
                    inCart > 0 ? (
                      <div className="cp-qty-stepper">
                        <button type="button" onClick={() => decFromCart(item.id)}>−</button>
                        <span>{inCart}</span>
                        <button type="button" disabled={totalQty >= MAX_ORDER_UNITS} onClick={() => addToCart(item)}>+</button>
                      </div>
                    ) : (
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
