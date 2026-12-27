import appShot from '../assets/sc_app.webp'
import panelShot from '../assets/sc_panel.webp'
import type { LandingLang } from './landingCopy'
import './ProductShowcase.css'

const TEXT = {
  pl: {
    title: 'Ty zarządzasz w panelu, zespół działa z telefonu',
    lead: 'Cennik i godziny poprawisz bez czekania na programistę, a obsługa przyjmie zamówienie bez dostępu do ustawień kawiarni.',
    panelAlt: 'Panel właściciela kawiarni Caffenacci Business',
    appAlt: 'Aplikacja Caffenacci Business dla pracowników',
    zoom: 'Powiększ zrzut panelu',
    panelTitle: 'Panel właściciela',
    panelText: 'Menu, ceny, godziny, rezerwacje i statystyki w jednym miejscu.',
    appTitle: 'Aplikacja dla zespołu',
    appText: 'Zamówienia, rezerwacje i dostępność produktów pod ręką, także poza kasą.',
    cta: 'Załóż profil kawiarni',
  },
  en: {
    title: 'You run it from the panel, your team from a phone',
    lead: 'Update prices and hours without waiting for a developer, while staff handle orders with no access to your café settings.',
    panelAlt: 'Caffenacci Business owner panel',
    appAlt: 'Caffenacci Business staff app',
    zoom: 'Enlarge the panel screenshot',
    panelTitle: 'Owner panel',
    panelText: 'Menu, prices, hours, bookings and analytics in one place.',
    appTitle: 'Staff app',
    appText: 'Orders, bookings and product availability at hand, away from the till too.',
    cta: 'Create your café profile',
  },
}

export default function ProductShowcase({ lang }: { lang: LandingLang }) {
  const c = TEXT[lang]
  return (
    <section className="lp-product" aria-labelledby="lp-product-h">
      <div className="lp-wrap">
        <h2 id="lp-product-h" className="lp-h2">{c.title}</h2>
        <p className="lp-product__lead">{c.lead}</p>

        <div className="lp-product__stage">
          <a className="lp-product__panel" href={panelShot} target="_blank" rel="noopener" title={c.zoom}>
            <span className="lp-product__bar" aria-hidden="true"><i /><i /><i /></span>
            <img src={panelShot} width={1917} height={906} alt={c.panelAlt} loading="lazy" decoding="async" />
          </a>
          <div className="lp-product__phone">
            <img src={appShot} width={1080} height={2400} alt={c.appAlt} loading="lazy" decoding="async" />
          </div>
        </div>

        <div className="lp-product__captions">
          <div><h3>{c.panelTitle}</h3><p>{c.panelText}</p></div>
          <div><h3>{c.appTitle}</h3><p>{c.appText}</p></div>
          <a href="/rejestracja" className="lp-btn lp-btn--primary">{c.cta}</a>
        </div>
      </div>
    </section>
  )
}
