import { useEffect, useRef, useState } from 'react'
import { ExternalLink, Monitor, Smartphone } from 'lucide-react'
import { CUSTOMER_URL } from '../config'
import { useI18n } from '../i18n'
import { PALETTES } from '../palettes'
import type { LandingLang } from './landingCopy'

// Musi odpowiadać ALLOWED_TEMPLATES w backend/app/schemas/site.py
const TEMPLATES = ['atelier', 'classic', 'modern', 'magic', 'usa80s', 'expressive',
  'premium', 'industrial', 'glass', 'futuristic', 'tiles', 'bookworm'] as const

const TEXT = {
  pl: {
    title: 'Przymierz wygląd do swojej kawiarni',
    lead: 'To przykładowa kawiarnia Andromeda Cafe. Kliknij styl i kolory, a potem przewiń stronę w oknie tak, jak zrobiłby to Twój gość.',
    style: 'Styl strony', colors: 'Kolory', phone: 'Telefon', desktop: 'Komputer',
    open: 'Otwórz na całym ekranie', loading: 'Wczytywanie podglądu…', frame: 'Przykładowa strona kawiarni',
    note: 'Dane są fikcyjne. Zamówienia i rezerwacje nie są tu przyjmowane.', cta: 'Chcę taką stronę',
  },
  en: {
    title: 'Try a look on for your café',
    lead: 'This is Andromeda Cafe, a sample café. Pick a style and colours, then scroll the page in the window just like your guest would.',
    style: 'Page style', colors: 'Colours', phone: 'Phone', desktop: 'Desktop',
    open: 'Open full screen', loading: 'Loading preview…', frame: 'Sample café website',
    note: 'The data is fictional. Orders and bookings are not accepted here.', cta: 'I want a site like this',
  },
}

export default function DemoShowcase({ lang }: { lang: LandingLang }) {
  const c = TEXT[lang]
  const { t } = useI18n()
  const [template, setTemplate] = useState<string>('atelier')
  const [palette, setPalette] = useState('graphite-steel')
  const [device, setDevice] = useState<'phone' | 'desktop'>('desktop')
  const [visible, setVisible] = useState(false)
  const [loadedSrc, setLoadedSrc] = useState('')
  const [width, setWidth] = useState(0)
  const sectionRef = useRef<HTMLElement>(null)
  const stageRef = useRef<HTMLDivElement>(null)

  // iframe dopiero w pobliżu ekranu: szybki start strony i brak linku w prerenderze
  useEffect(() => {
    if (window.matchMedia('(max-width: 700px)').matches) setDevice('phone')
    const io = new IntersectionObserver(([e]) => {
      if (e.isIntersecting) { setVisible(true); io.disconnect() }
    }, { rootMargin: '400px' })
    const ro = new ResizeObserver(([e]) => setWidth(e.contentRect.width))
    if (sectionRef.current) io.observe(sectionRef.current)
    if (stageRef.current) ro.observe(stageRef.current)
    return () => { io.disconnect(); ro.disconnect() }
  }, [])

  const src = `${CUSTOMER_URL}/preview/demo--${template}--${palette}`
  const virtualW = device === 'phone' ? 390 : 1280
  const height = device === 'phone' ? 700 : 640
  const scale = width ? Math.min(1, width / virtualW) : 1
  const tint = PALETTES.find(p => p.key === palette)?.vars['--gold']

  return (
    <section id="demo" ref={sectionRef} className="lp-demo" aria-labelledby="lp-demo-h"
      style={{ '--demo-tint': tint } as React.CSSProperties}>
      <div className="lp-wrap">
        <h2 id="lp-demo-h" className="lp-h2">{c.title}</h2>
        <p className="lp-sub">{c.lead}</p>

        <div className="lp-demo__grid">
          <div className="lp-demo__controls">
            <fieldset>
              <legend>{c.style}</legend>
              <div className="lp-demo__styles">
                {TEMPLATES.map(k => (
                  <button key={k} type="button" aria-pressed={template === k} onClick={() => setTemplate(k)}>
                    {t(`website.tpl.${k}`)}
                  </button>
                ))}
              </div>
            </fieldset>
            <fieldset>
              <legend>{c.colors}: {t(`palette.${palette}`)}</legend>
              <div className="lp-demo__palettes">
                {PALETTES.map(p => (
                  <button key={p.key} type="button" aria-pressed={palette === p.key}
                    aria-label={t(`palette.${p.key}`)} title={t(`palette.${p.key}`)}
                    onClick={() => setPalette(p.key)}
                    style={{ background: `linear-gradient(135deg, ${p.vars['--espresso']} 0 40%, ${p.vars['--gold']} 40% 72%, ${p.vars['--parchment']} 72%)` }} />
                ))}
              </div>
            </fieldset>
            <a href="/rejestracja" className="lp-btn lp-btn--primary">{c.cta}</a>
          </div>

          <div className="lp-demo__view">
            <div className="lp-demo__bar">
              {(['phone', 'desktop'] as const).map(d => (
                <button key={d} type="button" aria-pressed={device === d} onClick={() => setDevice(d)}>
                  {d === 'phone' ? <Smartphone size={16} /> : <Monitor size={16} />} {c[d]}
                </button>
              ))}
              <button type="button" className="lp-demo__open" onClick={() => window.open(src, '_blank', 'noopener')}>
                <ExternalLink size={16} /> {c.open}
              </button>
            </div>
            <div ref={stageRef} className="lp-demo__stage">
              <div className={`lp-demo__frame lp-demo__frame--${device}`}
                style={{ width: virtualW * scale, height }}>
                {loadedSrc !== src && <span className="lp-demo__loading" role="status">{c.loading}</span>}
                {visible && (
                  <iframe key={src} src={src} title={c.frame} onLoad={() => setLoadedSrc(src)}
                    sandbox="allow-scripts allow-same-origin allow-popups"
                    style={{ width: virtualW, height: height / scale, transform: `scale(${scale})` }} />
                )}
              </div>
            </div>
            <p className="lp-demo__note">{c.note}</p>
          </div>
        </div>
      </div>
    </section>
  )
}
