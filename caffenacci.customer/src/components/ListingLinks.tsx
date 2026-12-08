import { useI18n } from '../i18n/I18nProvider'

export default function ListingLinks() {
  const { language } = useI18n()
  const l = window.__LISTING__
  if (!l?.sections?.length || l.lang !== language.code) return null
  return (
    <>
      {l.sections.map(s => (
        <nav key={s.heading} className="city-links" aria-label={s.heading}>
          <h2 className="city-links__title">{s.heading}</h2>
          <ul className="city-links__list">
            {s.links.map(i => (
              <li key={i.href}>
                <a className="link" href={i.href}>{i.name}</a>
                {i.note && <span className="city-links__count">{i.note}</span>}
              </li>
            ))}
          </ul>
        </nav>
      ))}
    </>
  )
}
