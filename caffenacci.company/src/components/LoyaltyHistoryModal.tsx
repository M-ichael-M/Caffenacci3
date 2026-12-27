import { useEffect, useState } from 'react'
import { X } from 'lucide-react'
import { API_URL } from '../config'
import { useDialog } from '../hooks/useDialogs'
import { useI18n } from '../i18n'

interface Transaction {
  id: string
  client_nick: string | null
  kind: string
  description: string | null
  points_delta: number
  stamps_delta: number
  currency: string
  created_at: string
}

interface HistoryPage { total: number; items: Transaction[] }

const PAGE_SIZE = 50
const KNOWN_KINDS = new Set([
  'earn_points', 'redeem_points', 'add_stamp', 'reset_stamps', 'mode_change', 'program_disabled',
])

export default function LoyaltyHistoryModal({ token, onClose }: { token: string; onClose: () => void }) {
  const { t, locale } = useI18n()
  const dialog = useDialog(onClose)
  const [offset, setOffset] = useState(0)
  const [attempt, setAttempt] = useState(0)
  const [result, setResult] = useState<{ key: string; page?: HistoryPage; error?: boolean } | null>(null)
  const requestKey = `${token}:${offset}:${attempt}`
  const page = result?.key === requestKey ? result.page : null
  const error = result?.key === requestKey && result.error

  useEffect(() => {
    const controller = new AbortController()
    fetch(`${API_URL}/loyalty/history?offset=${offset}&limit=${PAGE_SIZE}`, {
      headers: { Authorization: `Bearer ${token}` },
      signal: controller.signal,
      cache: 'no-store',
    }).then(async res => {
      if (!res.ok) throw new Error('History request failed')
      return await res.json() as HistoryPage
    }).then(data => {
      if (!controller.signal.aborted) setResult({ key: requestKey, page: data })
    }).catch(() => {
      if (!controller.signal.aborted) setResult({ key: requestKey, error: true })
    })
    return () => controller.abort()
  }, [token, offset, requestKey])

  const date = new Intl.DateTimeFormat(locale, { dateStyle: 'medium', timeStyle: 'short' })
  const signed = (n: number) => `${n > 0 ? '+' : ''}${n}`

  return (
    <div className="menu-editor-overlay loyalty-history-overlay" onClick={e => { if (e.target === e.currentTarget) onClose() }}>
      <div className="menu-editor" {...dialog.props} aria-labelledby={dialog.titleId}
        style={{ maxWidth: 850, height: 'auto', maxHeight: '85vh' }}>
        <div className="me-header">
          <h2 className="me-title" id={dialog.titleId}>{t('loyalty.history.title')}</h2>
          <button type="button" className="me-close" onClick={onClose} aria-label={t('common.close')}><X size={16} /></button>
        </div>
        <div className="me-body" style={{ overflowY: 'auto', minHeight: 0 }}>
          {error ? (
            <div role="alert">
              <p>{t('loyalty.history.error')}</p>
              <button type="button" className="btn btn--outline-dark" onClick={() => setAttempt(n => n + 1)}>{t('loyalty.history.retry')}</button>
            </div>
          ) : !page ? <p role="status">{t('loyalty.history.loading')}</p>
            : page.items.length === 0 ? <p>{t('loyalty.history.empty')}</p> : (
              <div style={{ overflowX: 'auto' }}>
                <table className="loyalty-history-table">
                  <thead><tr>
                    <th>{t('loyalty.history.date')}</th><th>{t('loyalty.history.client')}</th>
                    <th>{t('loyalty.history.kind')}</th><th>{t('loyalty.history.change')}</th>
                    <th>{t('loyalty.history.details')}</th>
                  </tr></thead>
                  <tbody>{page.items.map(tx => (
                    <tr key={tx.id}>
                      <td>{date.format(new Date(tx.created_at))}</td>
                      <td>{tx.client_nick ? `@${tx.client_nick}` : '—'}</td>
                      <td>{KNOWN_KINDS.has(tx.kind) ? t(`loyalty.history.${tx.kind}`) : tx.kind}</td>
                      <td>
                        {tx.points_delta !== 0 && <div>{signed(tx.points_delta)} {t('loyalty.history.pointsUnit')}</div>}
                        {tx.stamps_delta !== 0 && <div>{signed(tx.stamps_delta)} {t('loyalty.history.stampsUnit')}</div>}
                        {tx.points_delta === 0 && tx.stamps_delta === 0 && '—'}
                      </td>
                      <td>{tx.description || '—'}</td>
                    </tr>
                  ))}</tbody>
                </table>
              </div>
            )}
        </div>
        {page && page.total > 0 && <div className="me-footer">
          <div className="loyalty-history-pagination">
            <span>{t('loyalty.history.range', { from: offset + 1, to: Math.min(offset + PAGE_SIZE, page.total), total: page.total })}</span>
            <div className="me-footer-actions">
              <button type="button" className="btn btn--outline-dark" disabled={offset === 0} onClick={() => setOffset(n => Math.max(0, n - PAGE_SIZE))}>{t('loyalty.history.prev')}</button>
              <button type="button" className="btn btn--outline-dark" disabled={offset + PAGE_SIZE >= page.total} onClick={() => setOffset(n => n + PAGE_SIZE)}>{t('loyalty.history.next')}</button>
            </div>
          </div>
        </div>}
      </div>
    </div>
  )
}
