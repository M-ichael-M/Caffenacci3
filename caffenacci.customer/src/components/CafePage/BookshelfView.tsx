import { Children, isValidElement, useRef, useState } from 'react'
import type { CSSProperties, ReactElement, ReactNode } from 'react'
import { flushSync } from 'react-dom'
import { X } from 'lucide-react'
import { useI18n } from '../../i18n/I18nProvider'
import { useDialog } from '../../hooks/useDialogs'
import { CoffeeIcon } from './icons'

// id sekcji → klucz tytułu na grzbiecie
const TITLES: Record<string, string> = {
  'cp-news': 'section.news', 'cp-menu': 'nav.menu', 'cp-reservations': 'nav.reservations',
  'cp-loyalty': 'nav.loyalty', 'cp-gallery': 'nav.gallery', 'cp-amenities': 'nav.amenities',
  'cp-hours': 'section.hours', 'cp-info': 'nav.contact', 'cp-team': 'section.team',
  'cp-social': 'section.social', 'cp-reviews': 'nav.reviews',
}
const TRACKED: Record<string, string> = {
  'cp-menu': 'menu', 'cp-reservations': 'reservations', 'cp-loyalty': 'loyalty', 'cp-gallery': 'gallery',
  'cp-amenities': 'amenities', 'cp-info': 'contact', 'cp-reviews': 'reviews',
}
const CLOTH = ['#6e2430', '#1f4a3a', '#22355c', '#8a5a14', '#4b2a4f', '#17505a', '#7a3b1d']
const HEIGHTS = [238, 216, 248, 226, 242, 210]
const WIDTHS = [62, 54, 70, 58, 66]

interface Props { enabled: boolean; cafeName: string; children: ReactNode }

export default function BookshelfView({ enabled, ...props }: Props) {
  return enabled ? <Shelf {...props} /> : <main className="cp-main">{props.children}</main>
}

function Shelf({ cafeName, children }: Omit<Props, 'enabled'>) {
  const { t } = useI18n()
  const nodes = Children.toArray(children).filter(isValidElement) as ReactElement<{ id?: string }>[]
  const books = nodes.filter(n => n.props.id && TITLES[n.props.id]).map((node, i) => ({
    id: node.props.id!, node, title: t(TITLES[node.props.id!]),
    color: CLOTH[i % CLOTH.length], h: HEIGHTS[i % HEIGHTS.length], w: WIDTHS[i % WIDTHS.length],
  }))
  const intro = nodes.filter(n => !n.props.id)

  const [active, setActive] = useState<string | null>(null)
  // Otwarte już książki zostają zamontowane, więc koszyk i formularze nie znikają.
  const [visited, setVisited] = useState<string[]>([])
  const flyRef = useRef<HTMLDivElement>(null)
  const flipRef = useRef<HTMLDivElement>(null)
  const rightRef = useRef<HTMLDivElement>(null)
  const scrollRef = useRef<HTMLDivElement>(null)
  const closeRef = useRef<HTMLButtonElement>(null)
  const spineRef = useRef<HTMLButtonElement | null>(null)
  const busy = useRef(false)
  const close = () => { void closeBook() }
  const dlg = useDialog<HTMLDivElement>(close, !!active)
  const current = books.find(b => b.id === active)

  const reduced = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches
  const setStage = (s: '' | 'fly' | 'flip') => { if (dlg.props.ref.current) dlg.props.ref.current.dataset.stage = s }

  // Lot książki: grzbiet na półce → wysunięcie → obrót okładką → środek ekranu
  function fly(reverse: boolean) {
    const el = flyRef.current!, p = rightRef.current!.getBoundingClientRect()
    const s = spineRef.current!.getBoundingClientRect()
    const k = s.height / p.height, d = s.width / k
    Object.assign(el.style, { left: `${p.left}px`, top: `${p.top}px`, width: `${p.width}px`, height: `${p.height}px` })
    el.style.setProperty('--bk-d', `${d}px`)
    const x = s.left + s.width / 2 - p.left - p.width / 2
    const y = s.top + s.height / 2 - p.top - p.height / 2
    const at = (tx: number, ty: number, sc: number, side: number, ry: number) =>
      `perspective(2400px) translate(${tx}px,${ty}px) scale3d(${sc},${sc},${sc}) translate3d(${side * d / 2}px,0,${-side * p.width / 2}px) rotateY(${ry}deg)`
    return el.animate([
      { transform: at(x, y, k, 1, 90) },
      { transform: at(x, y - 34, k * 1.14, 1, 90), offset: 0.25 },
      { transform: at(0, 0, 1, 0, 0) },
    ], { duration: 850, easing: 'cubic-bezier(.45,.05,.25,1)', fill: 'both', direction: reverse ? 'reverse' : 'normal' })
  }

  const flip = (reverse: boolean) => flipRef.current!.animate(
    [{ transform: 'perspective(2400px) rotateY(0deg)' }, { transform: 'perspective(2400px) rotateY(-180deg)' }],
    { duration: 700, easing: 'cubic-bezier(.5,0,.2,1)', fill: 'both', direction: reverse ? 'reverse' : 'normal' })

  async function openBook(id: string, spine: HTMLButtonElement) {
    if (busy.current) return
    busy.current = true
    spineRef.current = spine
    const motion = !reduced()
    if (motion) setStage('fly')
    flushSync(() => { setVisited(v => (v.includes(id) ? v : [...v, id])); setActive(id) })
    scrollRef.current!.scrollTop = 0
    if (motion) {
      const a = fly(false); await a.finished
      setStage('flip'); a.cancel()
      const b = flip(false); await b.finished
      setStage(''); b.cancel()
    }
    closeRef.current?.focus()
    busy.current = false
  }

  async function closeBook() {
    if (busy.current) return
    busy.current = true
    if (!reduced()) {
      setStage('flip')
      const b = flip(true); await b.finished
      setStage('fly')
      const a = fly(true); b.cancel(); await a.finished
    }
    flushSync(() => setActive(null))
    setStage('')
    spineRef.current?.focus()
    busy.current = false
  }

  const cover = (
    <div className="bk-cover">
      <span className="bk-cover__title">{current?.title}</span>
      <CoffeeIcon size={44} />
      <span className="bk-cover__cafe">{cafeName}</span>
    </div>
  )

  return (
    <main className="cp-main bk-main">
      {intro}
      <div className="bk-case">
        <div className="bk-shelves">
          <div className="bk-slot bk-fill" aria-hidden="true"><i /></div>
          {books.map(b => (
            <div className="bk-slot" key={b.id}>
              <button type="button" className="bk-spine" aria-haspopup="dialog"
                data-track={TRACKED[b.id] ? `nav_click:${TRACKED[b.id]}` : undefined}
                style={{ '--bk-c': b.color, height: b.h, width: b.w, visibility: active === b.id ? 'hidden' : undefined } as CSSProperties}
                onClick={e => { void openBook(b.id, e.currentTarget) }}>
                <span>{b.title}</span>
              </button>
            </div>
          ))}
          <div className="bk-slot bk-cup" aria-hidden="true"><CoffeeIcon size={54} /></div>
          <div className="bk-slot bk-fill" aria-hidden="true"><i /></div>
        </div>
      </div>

      <div className="bk-reader" hidden={!active} {...dlg.props} aria-label={current?.title}
        style={{ '--bk-c': current?.color } as CSSProperties}
        onClick={e => { if (e.target === e.currentTarget) close() }}>
        <div className="bk-book">
          <div className="bk-page bk-page--left" aria-hidden="true">
            <p className="bk-page__title">{current?.title}</p>
            <CoffeeIcon size={36} />
            <p>{cafeName}</p>
          </div>
          <div className="bk-page bk-page--right" ref={rightRef}>
            <div className="bk-page__scroll" ref={scrollRef}>
              {books.filter(b => visited.includes(b.id)).map(b => (
                <div key={b.id} hidden={b.id !== active}>{b.node}</div>
              ))}
            </div>
          </div>
          <div className="bk-flip" ref={flipRef} aria-hidden="true">{cover}<div className="bk-flip__back" /></div>
          <button type="button" className="bk-close" ref={closeRef} onClick={close} aria-label={t('common.close')}><X size={20} /></button>
        </div>
        <div className="bk-fly" ref={flyRef} aria-hidden="true">
          {cover}
          <div className="bk-fly__spine"><span>{current?.title}</span></div>
        </div>
      </div>
    </main>
  )
}
