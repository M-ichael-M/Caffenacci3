import { useState, useRef, useEffect, useId, useLayoutEffect } from 'react'
import { Info } from 'lucide-react'
import { useI18n } from '../i18n'

interface Props {
  text: string
  /** Wskazówka dotyczy rzeczy, które realnie wpływają na SEO — złota ikona i znacznik „SEO”. */
  seo?: boolean
}

export default function InfoTooltip({ text, seo = false }: Props) {
  const { t } = useI18n()
  const [open, setOpen] = useState(false)
  const [dx, setDx] = useState(0)
  const wrapperRef = useRef<HTMLSpanElement>(null)
  const bubbleRef = useRef<HTMLSpanElement>(null)
  const id = useId()

  useEffect(() => {
    if (!open) return
    function handleOutside(e: MouseEvent) {
      if (wrapperRef.current && !wrapperRef.current.contains(e.target as Node)) setOpen(false)
    }
    function handleEscape(e: KeyboardEvent) {
      if (e.key === 'Escape') setOpen(false)
    }
    document.addEventListener('mousedown', handleOutside)
    document.addEventListener('keydown', handleEscape)
    return () => {
      document.removeEventListener('mousedown', handleOutside)
      document.removeEventListener('keydown', handleEscape)
    }
  }, [open])

  // Dymek nie wychodzi poza ekran (ważne na telefonie, gdy ikona jest przy lewej krawędzi).
  useLayoutEffect(() => {
    if (!open || !bubbleRef.current) return
    const r = bubbleRef.current.getBoundingClientRect()
    const naturalLeft = r.left - dx
    const naturalRight = r.right - dx
    const vw = document.documentElement.clientWidth
    let next = 0
    if (naturalLeft < 8) next = 8 - naturalLeft
    else if (naturalRight > vw - 8) next = vw - 8 - naturalRight
    if (Math.abs(next - dx) > 0.5) setDx(next)
  }, [open, dx, text])

  return (
    <span
      ref={wrapperRef}
      className={`info-tooltip${seo ? ' info-tooltip--seo' : ''}`}
      onMouseEnter={() => setOpen(true)}
      onMouseLeave={() => setOpen(false)}
    >
      <button
        type="button"
        className="info-tooltip__trigger"
        onClick={e => { e.stopPropagation(); setOpen(v => !v) }}
        aria-label={seo ? `${t('common.moreInfo')} (${t('info.seo')})` : t('common.moreInfo')}
        aria-expanded={open}
        aria-describedby={open ? id : undefined}
      >
        <Info size={13} />
        {seo && <span className="info-tooltip__tag" aria-hidden="true">SEO</span>}
      </button>
      {open && (
        <span
          ref={bubbleRef}
          id={id}
          className="info-tooltip__bubble"
          role="tooltip"
          style={{ ['--tt-dx' as string]: `${dx}px` }}
        >
          {seo && <strong className="info-tooltip__seo">{t('info.seo')}</strong>}
          {text}
        </span>
      )}
    </span>
  )
}
