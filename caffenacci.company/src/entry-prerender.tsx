import { renderToString } from 'react-dom/server'
import { I18nProvider } from './i18n'
import NotFound from './components/NotFound'
import Landing from './landing/Landing'
import { buildHead } from './landing/seo'
import { COMPANY_URL } from './config'
import type { LandingLang } from './landing/landingCopy'

export function render(lang: LandingLang) {
  const html = renderToString(
    <I18nProvider initialLang={lang}><Landing lang={lang} /></I18nProvider>,
  )
  return { html, head: buildHead(lang, COMPANY_URL) }
}

export function renderNotFound(lang: LandingLang = 'pl') {
  return renderToString(
    <I18nProvider initialLang={lang}><NotFound /></I18nProvider>,
  )
}