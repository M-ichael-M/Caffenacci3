// Dekoracje motywu „Magic”: świece, mikstury, dym, pieczęć wokół logo i iskry.
// Wszystko jest aria-hidden i nie przechwytuje kliknięć. Style: themes/magic.css
import { useEffect, useRef, type CSSProperties, type ReactNode } from 'react'

const reducedMotion = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches

/** Kolor mikstury z palety kawiarni (--gold), rozjaśniony pod ciemne tło. */
function potionRgb(el: Element): [number, number, number] {
  const hex = getComputedStyle(el).getPropertyValue('--gold').trim().replace('#', '')
  const n = /^[0-9a-f]{6}$/i.test(hex) ? parseInt(hex, 16) : 0x9b6bd6
  return [16, 8, 0].map(s => Math.round(((n >> s) & 255) * 0.55 + 255 * 0.45)) as [number, number, number]
}

/** Dym na canvasie: jeden przygotowany „kłąb” rysowany wiele razy (~30 kl./s, pauza poza ekranem). */
function Smoke() {
  const ref = useRef<HTMLCanvasElement>(null)

  useEffect(() => {
    const canvas = ref.current
    const ctx = canvas?.getContext('2d')
    if (!canvas || !ctx) return

    const [r, g, b] = potionRgb(canvas)
    const sprite = document.createElement('canvas')
    sprite.width = sprite.height = 128
    const s = sprite.getContext('2d')!
    // kilka przesuniętych gradientów daje nieregularny kształt zamiast kółka
    for (const [x, y, rad] of [[64, 64, 60], [44, 52, 38], [84, 74, 40], [70, 42, 30]]) {
      const grad = s.createRadialGradient(x, y, 0, x, y, rad)
      grad.addColorStop(0, `rgba(${r},${g},${b},.09)`)
      grad.addColorStop(1, `rgba(${r},${g},${b},0)`)
      s.fillStyle = grad
      s.fillRect(0, 0, 128, 128)
    }

    let w = 0, h = 0
    const resize = () => { w = canvas.width = canvas.clientWidth; h = canvas.height = canvas.clientHeight }
    resize()

    const spawn = (age = 0) => {
      const side = Math.random() < 0.5 ? 0.12 : 0.88     // dym unosi się głównie znad półek
      return {
        x: (side + (Math.random() - 0.5) * 0.3) * w,
        drift: (Math.random() - 0.5) * 0.35,
        speed: 0.35 + Math.random() * 0.45,
        size: 160 + Math.random() * 180,
        phase: Math.random() * 6.28,
        age,
      }
    }
    const puffs = Array.from({ length: w < 700 ? 22 : 44 }, () => spawn(Math.random()))

    const draw = () => {
      ctx.clearRect(0, 0, w, h)
      puffs.forEach((p, i) => {
        p.age += p.speed / 260
        if (p.age >= 1) puffs[i] = p = spawn()
        const size = p.size * (0.5 + p.age)
        const x = p.x + p.drift * p.age * 260 + Math.sin(p.age * 5 + p.phase) * 26
        const y = h + 20 - p.age * h * 0.95
        ctx.globalAlpha = Math.sin(p.age * Math.PI)
        ctx.drawImage(sprite, x - size / 2, y - size / 2, size, size)
      })
    }

    const ro = new ResizeObserver(() => { resize(); draw() })
    ro.observe(canvas)

    if (reducedMotion()) { draw(); return () => ro.disconnect() }

    let frame = 0, last = 0, visible = true
    const loop = (t: number) => {
      frame = requestAnimationFrame(loop)
      if (!visible || t - last < 33) return
      last = t
      draw()
    }
    frame = requestAnimationFrame(loop)
    const io = new IntersectionObserver(([e]) => { visible = e.isIntersecting })
    io.observe(canvas)
    return () => { cancelAnimationFrame(frame); io.disconnect(); ro.disconnect() }
  }, [])

  return <canvas ref={ref} className="mg-smoke" />
}

// left %, top px, skala, opóźnienie s
const CANDLES = [
  [5, 34, 1, 0], [15, 118, 0.7, 1.4], [27, 18, 0.55, 2.1], [38, 62, 0.4, 0.8],
  [63, 46, 0.4, 2.6], [73, 14, 0.6, 0.4], [85, 104, 0.75, 1.9], [94, 28, 1, 1.1],
]

type BottleShape = 'round' | 'flask' | 'tall'
const BOTTLES: Record<BottleShape, { glass: string; liquid: string; w: number }> = {
  round: { w: 60, glass: 'M24 8h12v24c13 4 21 15 21 28 0 16-12 29-27 29S3 76 3 60c0-13 8-24 21-28z', liquid: 'M6 56q12-6 24 0t24 0v4c0 15-10 26-24 26S6 75 6 60z' },
  flask: { w: 60, glass: 'M23 6h14v30l20 44q3 9-7 9H10q-10 0-7-9l20-44z', liquid: 'M13 62q9-5 17 0t17 0l7 17q3 7-4 7H10q-7 0-4-7z' },
  tall:  { w: 60, glass: 'M24 4h12v18q11 5 11 17v44q0 6-6 6H19q-6 0-6-6V39q0-12 11-17z', liquid: 'M16 46q7-5 14 0t14 0v36q0 4-4 4H20q-4 0-4-4z' },
}

function Bottle({ shape, size, tone, delay }: { shape: BottleShape; size: number; tone: string; delay: number }) {
  const b = BOTTLES[shape]
  return (
    <svg className="mg-bottle" width={size} viewBox="0 0 60 92"
      style={{ '--tone': tone, '--delay': `${delay}s` } as CSSProperties}>
      <path className="mg-bottle__liquid" d={b.liquid} />
      {[22, 33, 28].map((x, i) => (
        <circle key={x} className="mg-bottle__bubble" cx={x} cy={78} r={1.6 + i * 0.5} style={{ animationDelay: `${delay + i * 0.9}s` }} />
      ))}
      <path className="mg-bottle__glass" d={b.glass} />
      <path className="mg-bottle__shine" d={shape === 'tall' ? 'M19 42v34' : 'M15 52q-5 8-2 18'} />
      <rect x="22" y="0" width="16" height="10" rx="2" fill="#8a5c34" />
    </svg>
  )
}

export function MagicHeroScene() {
  return (
    <div className="mg-scene" aria-hidden="true">
      <Smoke />
      {CANDLES.map(([x, y, scale, delay], i) => (
        <span key={i} className="mg-candle"
          style={{ left: `${x}%`, top: y, '--scale': scale, '--delay': `-${delay}s` } as CSSProperties}>
          <i />
        </span>
      ))}
      <div className="mg-shelf mg-shelf--start">
        <Bottle shape="tall" size={46} tone="#4fd1a1" delay={0.3} />
        <Bottle shape="round" size={72} tone="var(--mg-potion)" delay={0} />
        <Bottle shape="flask" size={52} tone="#e5a84b" delay={1.2} />
      </div>
      <div className="mg-shelf mg-shelf--end">
        <Bottle shape="flask" size={64} tone="#d2607a" delay={0.6} />
        <Bottle shape="tall" size={40} tone="var(--mg-potion)" delay={1.6} />
        <Bottle shape="round" size={56} tone="#5aa9e6" delay={0.9} />
      </div>
    </div>
  )
}

/** Obracający się krąg zaklęć wokół logo. */
export function MagicSeal({ children }: { children: ReactNode }) {
  return (
    <div className="mg-seal">
      <svg viewBox="0 0 200 200" aria-hidden="true">
        <g className="mg-seal__outer">
          <circle cx="100" cy="100" r="96" />
          <circle cx="100" cy="100" r="82" />
          {Array.from({ length: 36 }, (_, i) => (
            <path key={i} transform={`rotate(${i * 10} 100 100)`}
              d={['M100 7v10', 'M97 8l6 4-6 4', 'M100 7l3 5-3 5-3-5z', 'M96 12h8M100 8v8'][i % 4]} />
          ))}
        </g>
        <g className="mg-seal__inner">
          <path d="M100 22L168 139H32Z M100 178L32 61H168Z" />
        </g>
      </svg>
      {children}
    </div>
  )
}

/** Gwiazdy w tle + iskry z różdżki przy kliknięciu. */
export function MagicAtmosphere() {
  const layer = useRef<HTMLDivElement>(null)

  useEffect(() => {
    if (reducedMotion()) return
    const onDown = (e: PointerEvent) => {
      for (let i = 0; i < 9; i++) {
        const spark = document.createElement('span')
        spark.className = 'mg-spark'
        const angle = (i / 9) * Math.PI * 2 + Math.random()
        const dist = 24 + Math.random() * 46
        spark.style.left = `${e.clientX}px`
        spark.style.top = `${e.clientY}px`
        spark.style.setProperty('--dx', `${Math.cos(angle) * dist}px`)
        spark.style.setProperty('--dy', `${Math.sin(angle) * dist + 18}px`)
        spark.addEventListener('animationend', () => spark.remove())
        layer.current?.appendChild(spark)
      }
    }
    window.addEventListener('pointerdown', onDown)
    return () => window.removeEventListener('pointerdown', onDown)
  }, [])

  return (
    <>
      <div className="mg-stars" aria-hidden="true" />
      <div ref={layer} className="mg-sparks" aria-hidden="true" />
    </>
  )
}
