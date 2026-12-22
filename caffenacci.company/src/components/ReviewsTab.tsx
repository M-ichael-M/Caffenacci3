import { useState, useEffect, useCallback } from 'react'
import { BadgeCheck, MessageCircle, Pencil, RefreshCw, Reply, Trash2 } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { useCafeSettings } from './CafeSettingsContext'
import { parseUtc } from '../utils/cafeTime'
import ReportButton from './ReportButton'

// ── Types ─────────────────────────────────────────────────────────────────

interface ReviewOut {
  id:             string
  nick:           string
  rating:         number
  comment:        string | null
  verified_visit?: boolean
  owner_reply?:    string | null
  owner_reply_at?: string | null
  created_at:     string
}

interface ReviewListOut {
  reviews:        ReviewOut[]
  average_rating: number
  count:          number
}

interface Props {
  token:  string
  cafeId: string
}

// ── Helpers ───────────────────────────────────────────────────────────────

function Stars({ rating, size = '1rem' }: { rating: number; size?: string }) {
  return (
    <span style={{ fontSize: size, letterSpacing: '1px', color: 'var(--gold)', whiteSpace: 'nowrap' }}>
      {[1, 2, 3, 4, 5].map(i => (
        <span key={i} style={{ opacity: i <= Math.round(rating) ? 1 : 0.25 }}>★</span>
      ))}
    </span>
  )
}

// ── Review card ──────────────────────────────────────────────────────────

function ReviewCard({
  r,
  token,
  onUpdated,
}: {
  r: ReviewOut
  token: string
  onUpdated: (updated: ReviewOut) => void
}) {
  const { t, locale } = useI18n()
  const { timeZone } = useCafeSettings()
  const [replyOpen, setReplyOpen] = useState(false)
  const [draft, setDraft] = useState(r.owner_reply ?? '')
  const [saving, setSaving] = useState(false)
  const [deleting, setDeleting] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const fmtDate = (iso: string) =>
    parseUtc(iso).toLocaleDateString(locale, { day: 'numeric', month: 'long', year: 'numeric', timeZone })

  const handleSave = async () => {
    const trimmed = draft.trim()
    if (!trimmed) return
    setSaving(true)
    setError(null)
    try {
      const res = await fetch(`${API_URL}/reviews/${r.id}/reply`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({ reply: trimmed }),
      })
      if (!res.ok) {
        const err = await res.json().catch(() => null)
        throw new Error(err?.detail || t('reviews.reply.errSave'))
      }
      const updated: ReviewOut = await res.json()
      onUpdated(updated)
      setReplyOpen(false)
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : t('reviews.reply.errSave'))
    } finally {
      setSaving(false)
    }
  }

  const handleDelete = async () => {
    if (!confirm(t('reviews.reply.confirmDelete'))) return
    setDeleting(true)
    setError(null)
    try {
      const res = await fetch(`${API_URL}/reviews/${r.id}/reply`, {
        method: 'DELETE',
        headers: { Authorization: `Bearer ${token}` },
      })
      if (!res.ok && res.status !== 204) {
        const err = await res.json().catch(() => null)
        throw new Error(err?.detail || t('reviews.reply.errDelete'))
      }
      onUpdated({ ...r, owner_reply: null, owner_reply_at: null })
      setDraft('')
      setReplyOpen(false)
    } catch (e: unknown) {
      setError(e instanceof Error ? e.message : t('reviews.reply.errDelete'))
    } finally {
      setDeleting(false)
    }
  }

  return (
    <div className="rv-card">
      <div className="rv-card__header">
        <div style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', flexWrap: 'wrap' }}>
          {/* Nick i komentarz napisał gość — nie tłumaczymy ich automatycznie */}
          <div className="rv-card__nick" translate="no">{r.nick}</div>
          {r.verified_visit && (
            <span className="rv-verified-badge">
              <BadgeCheck size={13} />
              {t('reviews.verifiedVisit')}
            </span>
          )}
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
          <Stars rating={r.rating} />
          <ReportButton id={r.id} token={token} t={t} />
        </div>
      </div>
      {r.comment && <div className="rv-card__comment" translate="no">„{r.comment}”</div>}
      <div className="rv-card__date">{fmtDate(r.created_at)}</div>

      {r.owner_reply && !replyOpen && (
        <div className="rv-reply">
          <div className="rv-reply__header">
            <span className="rv-reply__label">{t('reviews.reply.label')}</span>
            {r.owner_reply_at && <span className="rv-reply__date">{fmtDate(r.owner_reply_at)}</span>}
          </div>
          <div className="rv-reply__text" translate="no">{r.owner_reply}</div>
          <div className="rv-reply__actions" style={{ marginTop: '0.25rem' }}>
            <button
              type="button"
              className="btn btn--outline-dark"
              style={{ width: 'auto', padding: '0.25rem 0.65rem', fontSize: '0.75rem', display: 'inline-flex', alignItems: 'center', gap: '0.3rem' }}
              onClick={() => { setDraft(r.owner_reply ?? ''); setError(null); setReplyOpen(true) }}
            >
              <Pencil size={12} />
              {t('reviews.reply.edit')}
            </button>
            <button
              type="button"
              className="btn btn--outline-dark"
              style={{ width: 'auto', padding: '0.25rem 0.65rem', fontSize: '0.75rem', display: 'inline-flex', alignItems: 'center', gap: '0.3rem', color: 'var(--error)', borderColor: 'rgba(184,50,50,0.4)' }}
              onClick={handleDelete}
              disabled={deleting}
            >
              <Trash2 size={12} />
              {t('reviews.reply.delete')}
            </button>
          </div>
        </div>
      )}

      {!r.owner_reply && !replyOpen && (
        <div style={{ marginTop: '0.25rem' }}>
          <button
            type="button"
            className="btn btn--outline-dark"
            style={{ width: 'auto', padding: '0.3rem 0.75rem', fontSize: '0.78rem', display: 'inline-flex', alignItems: 'center', gap: '0.35rem' }}
            onClick={() => { setDraft(''); setError(null); setReplyOpen(true) }}
          >
            <Reply size={14} />
            {t('reviews.reply.add')}
          </button>
        </div>
      )}

      {replyOpen && (
        <div className="rv-reply__form">
          <textarea
            className="rv-reply__textarea"
            value={draft}
            onChange={e => setDraft(e.target.value)}
            placeholder={t('reviews.reply.placeholder')}
            maxLength={1000}
            disabled={saving}
          />
          {error && <div className="form-error">{error}</div>}
          <div className="rv-reply__actions">
            <button
              type="button"
              className="btn btn--primary"
              style={{ width: 'auto', padding: '0.4rem 0.9rem', fontSize: '0.8rem' }}
              onClick={handleSave}
              disabled={saving || !draft.trim()}
            >
              {saving ? t('reviews.reply.saving') : t('reviews.reply.save')}
            </button>
            <button
              type="button"
              className="btn btn--outline-dark"
              style={{ width: 'auto', padding: '0.4rem 0.9rem', fontSize: '0.8rem' }}
              onClick={() => { setReplyOpen(false); setError(null) }}
              disabled={saving}
            >
              {t('reviews.reply.cancel')}
            </button>
          </div>
        </div>
      )}

      {error && !replyOpen && <div className="form-error">{error}</div>}
    </div>
  )
}

// ═════════════════════════════════════════════════════════════════════════════
// MAIN COMPONENT
// ═════════════════════════════════════════════════════════════════════════════

const PAGE = 20

export default function ReviewsTab({ token }: Props) {
  const { t, locale } = useI18n()
  const [reviews, setReviews]     = useState<ReviewOut[]>([])
  const [avg, setAvg]             = useState(0)
  const [count, setCount]         = useState(0)
  const [loading, setLoading]     = useState(true)
  const [loadingMore, setLoadingMore] = useState(false)

  const fetchPage = useCallback(async (offset: number) => {
    offset === 0 ? setLoading(true) : setLoadingMore(true)
    try {
      const res = await fetch(`${API_URL}/reviews?offset=${offset}&limit=${PAGE}`, {
        headers: { Authorization: `Bearer ${token}` },
      })
      if (res.ok) {
        const d: ReviewListOut = await res.json()
        setAvg(d.average_rating)
        setCount(d.count)
        setReviews(prev =>
          offset === 0
            ? d.reviews
            : [...prev, ...d.reviews.filter(r => !prev.some(p => p.id === r.id))]
        )
      }
    } catch { /* ignore */ }
    finally {
      setLoading(false)
      setLoadingMore(false)
    }
  }, [token])

  useEffect(() => { fetchPage(0) }, [fetchPage])

  if (loading) {
    return (
      <div className="loading-state">
        <div className="loading-spinner" />
        <p>{t('reviews.loading')}</p>
      </div>
    )
  }

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>

      {/* ── Nagłówek ─────────────────────────────────────────────────────── */}
      <div style={{ display: 'flex', alignItems: 'flex-end', justifyContent: 'space-between', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <div className="page-header__eyebrow" style={{ marginBottom: '0.25rem' }}>
            {t('common.management')}
          </div>
          <h2 style={{ fontFamily: "'Playfair Display', serif", fontSize: '1.625rem', fontWeight: 600, color: 'var(--text-dark)', letterSpacing: '-0.01em' }}>
            {t('reviews.title')}
          </h2>
        </div>
        <button
          className="btn btn--outline-dark"
          style={{ width: 'auto', padding: '0.5rem 1rem', fontSize: '0.8125rem', display: 'inline-flex', alignItems: 'center', gap: '0.4rem' }}
          onClick={() => fetchPage(0)}
        >
          <RefreshCw size={15} />
          {t('common.refresh')}
        </button>
      </div>

      {/* ── Podsumowanie ─────────────────────────────────────────────────── */}
      <div className="rv-summary">
        <div className="rv-summary__score">
          {count > 0 ? avg.toLocaleString(locale, { minimumFractionDigits: 1, maximumFractionDigits: 1 }) : '—'}
        </div>
        <div className="rv-summary__details">
          <Stars rating={avg} size="1.375rem" />
          <div className="rv-summary__count">
            {count === 0 ? t('reviews.count.none') : t('reviews.count', { count })}
          </div>
        </div>
      </div>

      {/* ── Lista opinii ───────────────────────────────────────────────── */}
      {reviews.length === 0 ? (
        <div className="res-empty-card">
          <div className="res-empty-icon"><MessageCircle size={44} strokeWidth={1.4} /></div>
          <div className="res-empty-title">{t('reviews.empty.title')}</div>
          <div className="res-empty-sub">{t('reviews.empty.sub')}</div>
        </div>
      ) : (
        <div style={{ display: 'flex', flexDirection: 'column', gap: '0.875rem' }}>
          {reviews.map(r => (
            <ReviewCard
              key={r.id}
              r={r}
              token={token}
              onUpdated={updated =>
                setReviews(prev => prev.map(item => (item.id === updated.id ? updated : item)))
              }
            />
          ))}
        </div>
      )}

      {/* ── Load more ──────────────────────────────────────────────────── */}
      {reviews.length < count && (
        <button
          type="button"
          className="btn btn--outline-dark"
          style={{ width: 'auto', alignSelf: 'center' }}
          onClick={() => fetchPage(reviews.length)}
          disabled={loadingMore}
        >
          {loadingMore ? t('common.loading') : t('pagination.loadMore')}
        </button>
      )}
    </div>
  )
}
