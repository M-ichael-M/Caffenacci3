import { ArrowLeft, Coffee, LogIn } from 'lucide-react'
import logoCircle from '../assets/logo/logo_circle.png'
import { useI18n } from '../i18n'
import LanguageSwitcher from './LanguageSwitcher'
import './NotFound.css'

interface NotFoundProps {
  onGoHome?: () => void
  onGoLogin?: () => void
}

export default function NotFound({ onGoHome, onGoLogin }: NotFoundProps) {
  const { lang, t } = useI18n()
  const homeHref = lang === 'en' ? '/en' : '/'

  return (
    <div className="nf-page">
      <div className="nf-rings" aria-hidden="true" />

      <header className="nf-header">
        <a
          href={homeHref}
          className="nf-brand"
          aria-label="Caffenacci"
          onClick={onGoHome ? (e) => { e.preventDefault(); onGoHome() } : undefined}
        >
          <img src={logoCircle} alt="Caffenacci" width={34} height={34} />
          <span translate="no">Caffenacci</span>
        </a>
        <LanguageSwitcher />
      </header>

      <main className="nf-main">
        <section className="nf-card" aria-labelledby="nf-title">
          <div className="nf-icon" aria-hidden="true">
            <Coffee size={26} />
          </div>
          <p className="nf-eyebrow">{t('notFound.eyebrow')}</p>
          <div className="nf-code" aria-hidden="true">404</div>
          <h1 id="nf-title" className="nf-title">{t('notFound.title')}</h1>
          <div className="nf-rule" aria-hidden="true" />
          <p className="nf-desc">{t('notFound.description')}</p>

          <div className="nf-actions">
            <a
              href={homeHref}
              className="nf-btn nf-btn--primary"
              onClick={onGoHome ? (e) => { e.preventDefault(); onGoHome() } : undefined}
            >
              <ArrowLeft size={16} />
              {t('notFound.home')}
            </a>
            <a
              href="/logowanie"
              className="nf-btn nf-btn--ghost"
              onClick={onGoLogin ? (e) => { e.preventDefault(); onGoLogin() } : undefined}
            >
              <LogIn size={16} />
              {t('notFound.login')}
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
