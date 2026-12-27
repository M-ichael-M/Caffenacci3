import { apiErrorText } from '../../i18n/apiError'
import { useState, useEffect, useCallback } from 'react'
import { ShoppingCart, ClipboardList, RefreshCw } from 'lucide-react'
import { API_URL } from '../../config'
import { useI18n } from '../../i18n/I18nProvider'
import { formatCurrency, formatDate, type LocaleFormat } from '../../i18n/localeFormat'
import type { TFunction } from '../../i18n/system'
import { wallToEpoch } from '../../utils/cafeTime'
import { usePaged } from '../../hooks/usePaged'

type OrderStatusType = 'pending' | 'completed' | 'cancelled'

interface OrderItemOut {
  id: string
  menu_item_id: string | null
  name: string
  price: number
  quantity: number
}

interface ClientOrder {
  id: string
  cafe_id: string
  cafe_name: string
  client_nick: string
  comment?: string | null
  date: string
  start_time: string
  time_zone?: string
  items: OrderItemOut[]
  total_value: number
  currency: string
  status: OrderStatusType
  cancelled_by: string | null
  created_at: string | null
}

interface Props { token: string }

const CANCEL_DEADLINE_MS = 30 * 60 * 1000

function canCancel(o: ClientOrder): boolean {
  if (o.status !== 'pending') return false
  const start = wallToEpoch(o.date, o.start_time, o.time_zone ?? 'Europe/Warsaw')
  return Date.now() <= start - CANCEL_DEADLINE_MS
}

function statusMeta(status: OrderStatusType, t: TFunction): { label: string; cls: string } {
  if (status === 'pending') return { label: t('ord.pending'), cls: 'status-badge--pending' }
  if (status === 'completed') return { label: t('ord.completed'), cls: 'status-badge--completed' }
  return { label: t('ord.cancelled'), cls: 'status-badge--cancelled' }
}

function OrderItemsList({ items, fmt, currency }: { items: OrderItemOut[]; fmt: LocaleFormat; currency: string }) {
  return (
    <div className="ord-items">
      {items.map(it => (
        <div key={it.id} className="ord-item-row">
          <span className="ord-item-row__qty">{it.quantity}×</span>
          <span className="ord-item-row__name">{it.name}</span>
          <span className="ord-item-row__price">{formatCurrency(it.price * it.quantity, fmt, currency)}</span>
        </div>
      ))}
    </div>
  )
}

function OrderCard({ o, onCancel, cancelling }: { o: ClientOrder; onCancel: () => void; cancelling: boolean }) {
  const { t, fmt } = useI18n()
  const meta = statusMeta(o.status, t)
  return (
    <div className="entity-card">
      <div className="entity-card__body">
        <div className="entity-card__date">
          <div className="entity-card__date-day">{o.date.slice(8)}</div>
          <div className="entity-card__date-month">{formatDate(o.date, fmt, { month: 'short' })}</div>
          <div className="entity-card__date-time">{o.start_time}</div>
        </div>

        <div className="entity-card__main">
          <div className="entity-card__header">
            <span className="entity-card__cafe">{o.cafe_name}</span>
            <span className={`status-badge ${meta.cls}`}>{meta.label}</span>
            <span style={{
              background: 'rgba(169,114,47,0.1)', color: 'var(--gold)',
              borderRadius: 100, padding: '1px 8px', fontSize: '0.75rem', fontWeight: 700,
            }}>
              {formatCurrency(o.total_value, fmt, o.currency)}
            </span>
          </div>

          <OrderItemsList items={o.items} fmt={fmt} currency={o.currency} />
          {o.comment && <div className="entity-card__sub" style={{ marginTop: '0.375rem', overflowWrap: 'anywhere' }}>
            {t('res.comment')}: {o.comment}
          </div>}

          {o.status === 'cancelled' && o.cancelled_by && (
            <div className="entity-card__sub" style={{ marginTop: '0.375rem', fontStyle: 'italic' }}>
              {o.cancelled_by === 'system'
                ? t('ord.cancelled_system')
                : o.cancelled_by === 'owner' ? t('ord.cancelled_owner') : t('ord.cancelled_you')}
            </div>
          )}

          {o.status === 'pending' && (
            canCancel(o) ? (
              <div style={{ marginTop: '0.75rem' }}>
                <button
                  type="button"
                  className="btn btn--outline-dark btn--sm"
                  style={{ width: 'auto', color: 'var(--error)', borderColor: 'rgba(184,50,50,0.4)' }}
                  onClick={onCancel}
                  disabled={cancelling}
                >
                  {cancelling ? t('ord.cancelling') : t('ord.cancel')}
                </button>
              </div>
            ) : (
              <div className="entity-card__sub" style={{ marginTop: '0.5rem', fontStyle: 'italic' }}>
                {t('ord.cancel_window')}
              </div>
            )
          )}
        </div>
      </div>
    </div>
  )
}

export default function MyOrdersTab({ token }: Props) {
  const { t } = useI18n()
  const [current, setCurrent] = useState<ClientOrder[]>([])
  const [loadingCurrent, setLoadingCurrent] = useState(true)
  const [activeSub, setActiveSub] = useState<'current' | 'history'>('current')
  const [cancellingId, setCancellingId] = useState<string | null>(null)
  const [cancelError, setCancelError] = useState<string | null>(null)

  // Aktualne: zawsze w całości (jest ich niewiele, wygasają)
  const fetchCurrent = useCallback(async () => {
    setLoadingCurrent(true)
    try {
      const res = await fetch(`${API_URL}/orders/client/mine?status=pending&limit=200`, {
        headers: { Authorization: `Bearer ${token}` },
      })
      if (res.ok) setCurrent((await res.json()).orders ?? [])
    } catch { /* ignore */ }
    finally { setLoadingCurrent(false) }
  }, [token])

  // Historia: porcjami, dopiero po wejściu w zakładkę
  const loadHistory = useCallback(async (offset: number, limit: number) => {
    try {
      const qs = `status=completed&status=cancelled&limit=${limit}&offset=${offset}`
      const res = await fetch(`${API_URL}/orders/client/mine?${qs}`, {
        headers: { Authorization: `Bearer ${token}` },
      })
      if (!res.ok) return null
      const d = await res.json()
      return { items: (d.orders ?? []) as ClientOrder[], hasMore: !!d.has_more }
    } catch { return null }
  }, [token])
  const history = usePaged<ClientOrder>(loadHistory, activeSub === 'history')

  useEffect(() => { fetchCurrent() }, [fetchCurrent])

  const refresh = () => {
    fetchCurrent()
    if (activeSub === 'history') history.reload()
    else history.invalidate()
  }

  const handleCancel = async (o: ClientOrder) => {
    if (!confirm(t('ord.confirm'))) return
    setCancelError(null)
    setCancellingId(o.id)
    try {
      const res = await fetch(`${API_URL}/orders/client/${o.id}/cancel`, {
        method: 'POST',
        headers: { Authorization: `Bearer ${token}` },
      })
      const data = await res.json()
      if (!res.ok) throw new Error(apiErrorText(data?.detail, t, 'ord.err_cancel'))
      setCurrent(prev => prev.filter(x => x.id !== o.id))
      history.invalidate()   // anulowane trafia do historii — pobierze się przy wejściu w zakładkę
    } catch (err: unknown) {
      setCancelError(err instanceof Error ? err.message : t('ord.err_cancel'))
    } finally { setCancellingId(null) }
  }

  const sortedCurrent = current
    .slice()
    .sort((a, b) => a.date.localeCompare(b.date) || a.start_time.localeCompare(b.start_time))

  const list = activeSub === 'current' ? sortedCurrent : history.items
  const spinner = activeSub === 'current'
    ? loadingCurrent && current.length === 0
    : (!history.loaded || history.loading) && history.items.length === 0

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
      <div style={{ display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <div className="page-header__eyebrow">{t('acc.eyebrow')}</div>
          <h1 className="page-header__title" style={{ fontSize: '1.625rem' }}>{t('ord.title')}</h1>
        </div>
        <button
          className="btn btn--outline-dark"
          style={{ width: 'auto', padding: '0.5rem 1rem', fontSize: '0.8125rem', display: 'inline-flex', alignItems: 'center', gap: '0.4rem' }}
          onClick={refresh}
        >
          <RefreshCw size={15} />
          {t('acc.refresh')}
        </button>
      </div>

      <div className="subtab-row">
        <button type="button" className={`subtab-btn${activeSub === 'current' ? ' subtab-btn--active' : ''}`} onClick={() => setActiveSub('current')}>
          {t('ord.tab_current')}
          {current.length > 0 && <span className="subtab-badge">{current.length}</span>}
        </button>
        <button type="button" className={`subtab-btn${activeSub === 'history' ? ' subtab-btn--active' : ''}`} onClick={() => setActiveSub('history')}>
          {t('ord.tab_history')}
        </button>
      </div>

      {cancelError && <div className="form-error" role="alert">{cancelError}</div>}

      {spinner ? (
        <div className="loading-state">
          <div className="loading-spinner" />
          <p>{t('ord.loading')}</p>
        </div>
      ) : list.length === 0 ? (
        <div className="res-empty-card">
          <div className="res-empty-icon">
            {activeSub === 'current'
              ? <ShoppingCart size={44} strokeWidth={1.4} />
              : <ClipboardList size={44} strokeWidth={1.4} />}
          </div>
          <div className="res-empty-title">
            {activeSub === 'current' ? t('ord.empty_current') : t('ord.empty_history')}
          </div>
          <div className="res-empty-sub">
            {activeSub === 'current' ? t('ord.empty_current_sub') : t('ord.empty_history_sub')}
          </div>
        </div>
      ) : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.875rem' }}>
          {list.map(o => (
            <OrderCard key={o.id} o={o} onCancel={() => handleCancel(o)} cancelling={cancellingId === o.id} />
          ))}
          {activeSub === 'history' && history.hasMore && (
            <button type="button" className="btn btn--outline-dark"
              style={{ alignSelf: 'center', width: 'auto' }}
              onClick={history.more} disabled={history.loadingMore}>
              {history.loadingMore ? t('acc.loading_more') : t('acc.load_more')}
            </button>
          )}
        </div>
      )}
    </div>
  )
}