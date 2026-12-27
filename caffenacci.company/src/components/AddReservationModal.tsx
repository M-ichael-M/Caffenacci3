import { useMemo, useState } from 'react'
import { X } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { useDialog } from '../hooks/useDialogs'
import { useCafeSettings } from './CafeSettingsContext'
import { addDays, todayInTz } from '../utils/cafeTime'

export interface ModalTable {
  id: string
  table_type: 'standard' | 'communal' | 'special'
  seats: number
  label: string | null
}

interface Props {
  token: string
  mode: 'simple' | 'advanced'
  tables?: ModalTable[]          // tylko advanced
  date: string
  dateEditable?: boolean         // simple: true
  minDate?: string
  onClose: () => void
  onAdded: (date: string) => void
}

/** Identyczne stoliki (typ + miejsca + opis) = jedna pozycja na liście. */
function groupTables(tables: ModalTable[]) {
  const m = new Map<string, ModalTable & { count: number }>()
  for (const tb of tables) {
    const key = `${tb.table_type}|${tb.seats}|${(tb.label ?? '').trim()}`
    const g = m.get(key)
    if (g) g.count++
    else m.set(key, { ...tb, count: 1 })
  }
  return [...m.values()]
}

export default function AddReservationModal({
  token, mode, tables = [], date: initialDate, dateEditable = false, minDate, onClose, onAdded,
}: Props) {
  const { t, tApi } = useI18n()
  const { timeZone } = useCafeSettings()
  const maxDate = addDays(todayInTz(timeZone), 30)
  const dlg = useDialog(onClose)
  const groups = useMemo(() => groupTables(tables), [tables])
  const [tableId, setTableId]     = useState(groups[0]?.id ?? '')
  const [date, setDate]           = useState(initialDate)
  const [startTime, setStartTime] = useState('12:00')
  const [guests, setGuests]       = useState(2)
  const [name, setName]           = useState('')
  const [phone, setPhone]         = useState('')
  const [email, setEmail]         = useState('')
  const [comment, setComment]     = useState('')
  const [saving, setSaving]       = useState(false)
  const [error, setError]         = useState<string | null>(null)

  const advanced = mode === 'advanced'
  const selected = groups.find(g => g.id === tableId)

  const handleSubmit = async () => {
    setError(null)
    if (!name.trim()) { setError(t('res.modal.err.name')); return }
    if (advanced && !tableId) { setError(t('res.modal.err.table')); return }
    if (!date) { setError(t('res.modal.err.save')); return }
    if (date > maxDate) { setError(t('res.modal.err.maxDate')); return }

    setSaving(true)
    try {
      const res = await fetch(`${API_URL}/reservations`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
        body: JSON.stringify({
          table_id: advanced ? tableId : null,
          date, start_time: startTime, guests,
          guest_name: name.trim(),
          guest_phone: phone.trim() || null,
          guest_email: email.trim() || null,
          comment: comment.trim() || null,
        }),
      })
      if (!res.ok) {
        const e = await res.json().catch(() => null)
        setError(tApi(e?.detail, 'res.modal.err.save'))
        return
      }
      onAdded(date)
    } catch {
      setError(t('common.genericError'))
    } finally { setSaving(false) }
  }

  const typeLabel = (type: string) => t(`res.table.${type}`)

  return (
    <div className="menu-editor-overlay" onClick={e => { if (e.target === e.currentTarget) onClose() }}>
      <div className="menu-editor" {...dlg.props} style={{ maxWidth: 520 }}>
        <div className="me-header">
          <div>
            <div className="me-eyebrow">{t('res.modal.eyebrow')}</div>
            <h2 className="me-title">{t('res.modal.title')}</h2>
          </div>
          <button className="me-close" type="button" onClick={onClose} aria-label={t('common.close')}><X size={16} /></button>
        </div>

        <div className="me-body" style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
          {advanced && (
            <div className="field">
              <label className="me-label">{t('res.modal.table')}</label>
              <select value={tableId} onChange={e => { setTableId(e.target.value); setGuests(1) }}
                className="me-input" style={{ cursor: 'pointer' }}>
                {groups.map(g => (
                  <option key={g.id} value={g.id}>
                    {typeLabel(g.table_type)} · {t('res.seatsShort', { seats: g.seats })}
                    {g.label ? ` (${g.label})` : ''}{g.count > 1 ? ` ×${g.count}` : ''}
                  </option>
                ))}
              </select>
            </div>
          )}

          <div style={{ display: 'flex', gap: '1rem' }}>
            <div className="field" style={{ flex: 1 }}>
              <label className="me-label">{t('res.modal.date')}</label>
              <input type="date" className="me-input" value={date} min={minDate} max={maxDate}
                disabled={!dateEditable} onChange={e => setDate(e.target.value)} />
            </div>
            <div className="field" style={{ flex: 1 }}>
              <label className="me-label">{t('res.modal.time')}</label>
              <input type="time" className="me-input" value={startTime}
                onChange={e => setStartTime(e.target.value)} />
            </div>
          </div>

          <div className="field" style={{ maxWidth: 200 }}>
            <label className="me-label">
              {selected ? t('res.modal.guestsMax', { max: selected.seats }) : t('res.modal.guests')}
            </label>
            <input type="number" className="me-input" min={1} max={selected?.seats ?? 50}
              value={guests} onChange={e => setGuests(Number(e.target.value))} />
          </div>

          <div className="field">
            <label className="me-label">{t('res.modal.name')}</label>
            <input type="text" className="me-input" value={name}
              onChange={e => setName(e.target.value)} placeholder="Jan Kowalski" />
          </div>
          <div style={{ display: 'flex', gap: '1rem' }}>
            <div className="field" style={{ flex: 1 }}>
              <label className="me-label">{t('res.modal.phone')}</label>
              <input type="tel" className="me-input" value={phone}
                onChange={e => setPhone(e.target.value)} placeholder="+48 123 456 789" />
            </div>
            <div className="field" style={{ flex: 1 }}>
              <label className="me-label">{t('res.modal.email')}</label>
              <input type="email" className="me-input" value={email}
                onChange={e => setEmail(e.target.value)} placeholder="jan@example.com" />
            </div>
          </div>
          <div className="field">
            <label className="me-label">{t('res.modal.comment')}</label>
            <input type="text" className="me-input" value={comment}
              onChange={e => setComment(e.target.value)} placeholder={t('res.modal.commentPlaceholder')} />
          </div>

          {error && <div className="form-error" role="alert">{error}</div>}
        </div>

        <div className="me-footer">
          <div className="me-footer-actions">
            <button type="button" className="btn btn--outline-dark" onClick={onClose}>{t('common.cancel')}</button>
            <button type="button" className="btn btn--primary" style={{ width: 'auto', minWidth: 160 }}
              onClick={handleSubmit} disabled={saving}>
              {saving ? t('common.saving') : t('res.modal.save')}
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
