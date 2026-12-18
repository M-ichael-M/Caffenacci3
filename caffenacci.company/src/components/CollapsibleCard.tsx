import { useEffect, useState, type ReactNode } from 'react'
import { ChevronDown, type LucideIcon } from 'lucide-react'
import { useMediaQuery } from '../hooks/useMediaQuery'

interface Props {
  id: string
  icon: LucideIcon
  title: string
  badge?: ReactNode
  defaultOpen?: boolean
  children: ReactNode
}

export default function CollapsibleCard({ id, icon: Icon, title, badge, defaultOpen = false, children }: Props) {
  const isMobile = useMediaQuery('(max-width: 820px)')
  const [open, setOpen] = useState(defaultOpen)
  const expanded = !isMobile || open
  // Treść montujemy dopiero przy pierwszym otwarciu (np. iframe podglądu), potem tylko chowamy.
  const [seen, setSeen] = useState(expanded)
  useEffect(() => { if (expanded) setSeen(true) }, [expanded])

  const head = (
    <>
      <span className="pf-card__icon"><Icon size={18} /></span>
      <span className="pf-card__title">{title}</span>
    </>
  )
  const toggle = () => setOpen(v => !v)

  return (
    <section id={`ws-${id}`} className={`pf-card${isMobile && !expanded ? ' pf-card--collapsed' : ''}`}>
      <div className="pf-card__head">
        {isMobile
          ? <button type="button" className="pf-card__toggle" aria-expanded={expanded} aria-controls={`ws-${id}-body`} onClick={toggle}>{head}</button>
          : <div className="pf-card__toggle">{head}</div>}
        <span className="pf-card__spacer" onClick={isMobile ? toggle : undefined} />
        {badge}
        {isMobile && <ChevronDown size={18} className={`pf-card__chev${expanded ? ' pf-card__chev--open' : ''}`} aria-hidden="true" onClick={toggle} />}
      </div>
      {seen && <div id={`ws-${id}-body`} className="pf-card__body" hidden={!expanded}>{children}</div>}
    </section>
  )
}