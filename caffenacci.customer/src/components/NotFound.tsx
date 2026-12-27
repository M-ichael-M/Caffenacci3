import { useEffect } from 'react'
import { ArrowLeft, Coffee } from 'lucide-react'
import logoCircle from '../assets/logo/logo_circle.png'
import { useI18n } from '../i18n/I18nProvider'
import { LanguageToggle } from '../i18n/siteLanguage'
import SeoHandoff from './SeoHandoff'
import './NotFound.css'

export default function NotFound() {
  const { language, t } = useI18n()
  const homeHref = language.code === 'en' ? '/en/' : '/'

  useEffect(() => {
    document.title = t('not_found.meta_title')
    let robots = document.head.querySelector<HTMLMetaElement>('meta[name="robots"]')
    if (!robots) {
      robots = document.createElement('meta')
      robots.name = 'robots'
      document.head.appendChild(robots)
    }
    robots.content = 'noindex, nofollow'
  }, [t])

  return (
    <div className="nf-page">
      <SeoHandoff />
      <div className="nf-rings" aria-hidden="true" />

      <header className="nf-header">
        <a href={homeHref} className="nf-brand" aria-label="Caffenacci">
          <img src={logoCircle} alt="Caffenacci" width={34} height={34} />
          <span translate="no">Caffenacci</span>
        </a>
        <LanguageToggle />
      </header>

      <main className="nf-main">
        <section className="nf-card" aria-labelledby="nf-title">
          <div className="nf-icon" aria-hidden="true">
            <Coffee size={26} />
          </div>
          <p className="nf-eyebrow">{t('not_found.eyebrow')}</p>
          <div className="nf-code" aria-hidden="true">404</div>
          <h1 id="nf-title" className="nf-title">{t('not_found.title')}</h1>
          <div className="nf-rule" aria-hidden="true" />
          <p className="nf-desc">{t('not_found.description')}</p>

          <div className="nf-actions">
            <a href={homeHref} className="nf-btn nf-btn--primary">
              <ArrowLeft size={16} />
              {t('not_found.home')}
            </a>
          </div>
        </section>
      </main>

      <footer className="nf-footer">
        © {new Date().getFullYear()} Caffenacci
      </footer>
    </div>
  )
}
