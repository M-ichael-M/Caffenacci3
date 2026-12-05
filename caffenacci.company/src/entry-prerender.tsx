import { renderToString } from 'react-dom/server'
import { I18nProvider } from './i18n'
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