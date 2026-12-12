import { readFile, writeFile, rm, mkdir } from 'node:fs/promises'
import { fileURLToPath, pathToFileURL } from 'node:url'
import path from 'node:path'

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const dist = path.join(root, 'dist')
const ssr = path.join(root, 'dist-ssr')

const { render, renderNotFound } = await import(pathToFileURL(path.join(ssr, 'entry-prerender.js')).href)
const template = await readFile(path.join(dist, 'index.html'), 'utf8')

const HEAD_RE = /<!--SEO_HEAD_START-->[\s\S]*?<!--SEO_HEAD_END-->/
const ROOT = '<div id="root"></div>'
if (!HEAD_RE.test(template) || !template.includes(ROOT)) {
  throw new Error('index.html: brak znaczników SEO_HEAD lub pustego #root')
}

function build(lang) {
  const { html, head } = render(lang)
  return template
    .replace(HEAD_RE, () => head)
    .replace('<html lang="pl">', `<html lang="${lang}">`)
    .replace(ROOT, () => `<div id="root">${html}</div>`)
}

await writeFile(path.join(dist, 'index.html'), build('pl'))
await writeFile(path.join(dist, 'en.html'), build('en'))
const authTemplate = template
  .replace(HEAD_RE, `<title>Caffenacci Business – logowanie i rejestracja</title>\n    <meta name="robots" content="noindex, nofollow" />`)
  .replace('<html lang="pl">', '<html lang="pl">')
for (const route of ['logowanie', 'rejestracja']) {
  const routeDir = path.join(dist, route)
  await mkdir(routeDir, { recursive: true })
  await writeFile(path.join(routeDir, 'index.html'), authTemplate)
}
const notFoundHtml = template
  .replace(HEAD_RE, `<title>404 – Nie znaleziono strony | Caffenacci</title>\n    <meta name="robots" content="noindex, nofollow" />`)
  .replace(ROOT, () => `<div id="root">${renderNotFound('pl')}</div>`)
await writeFile(path.join(dist, '404.html'), notFoundHtml)
await rm(ssr, { recursive: true, force: true })
console.log('Prerender OK: landing PL/EN, auth URLs (noindex), and 404.html')
