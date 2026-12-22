import { useEffect, useId, useRef, useState, type FormEvent } from 'react'
import { ArrowLeft, Flag, MessageSquareText, UserRound, X } from 'lucide-react'
import { API_URL } from '../config'
import './ReportButton.css'

const categories = ['illegal', 'abuse', 'spam', 'fake', 'no_show', 'privacy', 'other'] as const
type Target = 'review' | 'review_author'

export default function ReportButton({ id, token, t }: {
  id: string
  token: string
  t: (key: string) => string
}) {
  const [open, setOpen] = useState(false)
  const [target, setTarget] = useState<Target | null>(null)
  const [category, setCategory] = useState<typeof categories[number]>('other')
  const [description, setDescription] = useState('')
  const [error, setError] = useState('')
  const [busy, setBusy] = useState(false)
  const [sent, setSent] = useState(false)
  const dialog = useRef<HTMLDialogElement>(null)
  const categoryInput = useRef<HTMLSelectElement>(null)
  const firstChoice = useRef<HTMLButtonElement>(null)
  const titleId = useId()

  useEffect(() => {
    if (open && !dialog.current?.open) dialog.current?.showModal()
  }, [open])
  useEffect(() => {
    if (target) categoryInput.current?.focus()
    else if (open) firstChoice.current?.focus()
  }, [target, open])

  function start() {
    setTarget(null)
    setCategory('other')
    setDescription('')
    setError('')
    setSent(false)
    setOpen(true)
  }

  async function submit(e: FormEvent) {
    e.preventDefault()
    const text = description.trim()
    if (!target || text.length < 10 || text.length > 2000 || busy) return
    setBusy(true)
    setError('')
    try {
      const res = await fetch(`${API_URL}/reports`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
        body: JSON.stringify({ target, id, category, description: text }),
      })
      if (!res.ok) {
        const data = await res.json().catch(() => null) as { detail?: unknown } | null
        throw new Error(typeof data?.detail === 'string' ? data.detail : t('report.error'))
      }
      setSent(true)
      setOpen(false)
    } catch (e) {
      setError(e instanceof Error ? e.message : t('report.error'))
    } finally { setBusy(false) }
  }

  return (
    <>
      <button type="button" className="review-report-flag" onClick={start}
        title={t('report.flag')} aria-label={t('report.flag')}>
        <Flag size={17} />
      </button>
      {sent && <span className="review-report-status" role="status">{t('report.sent')}</span>}
      {open && <dialog ref={dialog} className="review-report-dialog" aria-labelledby={titleId}
        onCancel={e => { if (busy) e.preventDefault(); else setOpen(false) }}>
        <div className="review-report-dialog__header">
          <div className="review-report-dialog__icon"><Flag size={20} /></div>
          <button type="button" className="review-report-dialog__close" onClick={() => setOpen(false)}
            disabled={busy} aria-label={t('report.close')}><X size={20} /></button>
          <h2 id={titleId}>{target === null ? t('report.choose') : target === 'review' ? t('report.review') : t('report.author')}</h2>
        </div>
        {target === null ? (
          <div className="review-report-dialog__body">
            <p>{t('report.chooseHint')}</p>
            <button ref={firstChoice} type="button" className="review-report-choice" onClick={() => setTarget('review')}>
              <MessageSquareText size={19} /> {t('report.review')}
            </button>
            <button type="button" className="review-report-choice" onClick={() => setTarget('review_author')}>
              <UserRound size={19} /> {t('report.author')}
            </button>
          </div>
        ) : (
          <form className="review-report-dialog__body" onSubmit={submit}>
            <label>{t('report.category')}
              <select ref={categoryInput} value={category} onChange={e => setCategory(e.target.value as typeof category)} disabled={busy}>
                {categories.map(c => <option key={c} value={c}>{t(`report.${c}`)}</option>)}
              </select>
            </label>
            <label>{t('report.description')}
              <textarea required minLength={10} maxLength={2000} rows={5} value={description}
                onChange={e => setDescription(e.target.value)} disabled={busy} />
            </label>
            <div className="review-report-dialog__count">{description.length} / 2000</div>
            {error && <div className="review-report-dialog__error" role="alert">{error}</div>}
            <div className="review-report-dialog__actions">
              <button type="button" className="review-report-back" disabled={busy}
                onClick={() => { setTarget(null); setError('') }}><ArrowLeft size={16} /> {t('report.back')}</button>
              <button type="submit" className="btn btn--primary" style={{ width: 'auto', marginTop: 0 }}
                disabled={busy || description.trim().length < 10}>{busy ? t('report.sending') : t('report.send')}</button>
            </div>
          </form>
        )}
      </dialog>}
    </>
  )
}
