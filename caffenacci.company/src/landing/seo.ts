import { COPY, PRICES, type LandingLang } from './landingCopy'

export const BRAND = 'Caffenacci'
export const PRODUCT = 'Caffenacci Business'

export const pageUrl = (origin: string, l: LandingLang) => `${origin}${l === 'en' ? '/en' : '/'}`

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;')

export function buildHead(lang: LandingLang, origin: string): string {
  const { meta } = COPY[lang]
  const url = pageUrl(origin, lang)
  const image = `${origin}/og-landing.png`
  return [
    `<title>${esc(meta.title)}</title>`,
    `<meta name="description" content="${esc(meta.description)}" />`,
    `<meta name="robots" content="index,follow,max-image-preview:large" />`,
    `<link rel="canonical" href="${url}" />`,
    `<link rel="alternate" hreflang="pl" href="${pageUrl(origin, 'pl')}" />`,
    `<link rel="alternate" hreflang="en" href="${pageUrl(origin, 'en')}" />`,
    `<link rel="alternate" hreflang="x-default" href="${pageUrl(origin, 'pl')}" />`,
    `<meta property="og:type" content="website" />`,
    `<meta property="og:site_name" content="${PRODUCT}" />`,
    `<meta property="og:title" content="${esc(meta.title)}" />`,
    `<meta property="og:description" content="${esc(meta.description)}" />`,
    `<meta property="og:url" content="${url}" />`,
    `<meta property="og:locale" content="${meta.ogLocale}" />`,
    `<meta property="og:image" content="${image}" />`,
    `<meta property="og:image:width" content="1200" />`,
    `<meta property="og:image:height" content="630" />`,
    `<meta name="twitter:card" content="summary_large_image" />`,
    `<meta name="twitter:title" content="${esc(meta.title)}" />`,
    `<meta name="twitter:description" content="${esc(meta.description)}" />`,
    `<meta name="twitter:image" content="${image}" />`,
  ].join('\n    ')
}

export function buildJsonLd(lang: LandingLang, origin: string) {
  const c = COPY[lang]
  const url = pageUrl(origin, lang)
  return {
    '@context': 'https://schema.org',
    '@graph': [
      { '@type': 'Organization', '@id': `${origin}/#org`, name: BRAND, alternateName: PRODUCT,
        url: pageUrl(origin, 'pl'), logo: `${origin}/og-landing.png` },
      { '@type': 'WebSite', '@id': `${origin}/#site`, url, name: BRAND, alternateName: [PRODUCT],
        inLanguage: lang, publisher: { '@id': `${origin}/#org` } },
      {
        '@type': 'SoftwareApplication', name: PRODUCT, alternateName: BRAND,
        applicationCategory: 'BusinessApplication', operatingSystem: 'Web',
        description: c.meta.description, inLanguage: lang, url,
        offers: (Object.keys(PRICES) as (keyof typeof PRICES)[]).map(cur => ({
          '@type': 'Offer', price: PRICES[cur], priceCurrency: cur, url,
        })),
      },
      {
        '@type': 'FAQPage',
        mainEntity: c.faq.items.map(i => ({
          '@type': 'Question', name: i.q, acceptedAnswer: { '@type': 'Answer', text: i.a },
        })),
      },
    ],
  }
}