// Uruchom w katalogu caffenacci.company:  node apply-security.mjs
// Najpierw wylicza wszystkie zmiany, zapisuje dopiero gdy każda pasuje.
import { readFileSync, writeFileSync, existsSync } from 'node:fs'

const out = new Map()
const errors = []

function edit(file, find, replace) {
  if (!out.has(file)) {
    const raw = readFileSync(file, 'utf8')
    out.set(file, { text: raw.replace(/\r\n/g, '\n'), crlf: raw.includes('\r\n') })
  }
  const f = out.get(file)
  const n = f.text.split(find).length - 1
  if (n !== 1) errors.push(`${file}: oczekiwano 1 dopasowania, jest ${n}: ${find.slice(0, 70)}`)
  else f.text = f.text.replace(find, () => replace)
}

// ── 1. Sesja: limit bezczynności i maksymalny czas życia ────────────────
edit('src/authStorage.ts', `export function saveAuth(data: AuthState) {`,
`// Limity po stronie przeglądarki. Twardy limit musi też egzekwować backend.
const SESSION_STARTED = 'caffenacci_session_started'
const LAST_ACTIVITY = 'caffenacci_last_activity'
const IDLE_LIMIT_MS = 2 * 60 * 60 * 1000
const MAX_SESSION_MS = 12 * 60 * 60 * 1000

export function startSession() {
  const now = String(Date.now())
  localStorage.setItem(SESSION_STARTED, now)
  localStorage.setItem(LAST_ACTIVITY, now)
}

export function touchSession() {
  const now = Date.now()
  if (now - Number(localStorage.getItem(LAST_ACTIVITY)) > 30_000) {
    localStorage.setItem(LAST_ACTIVITY, String(now))
  }
}

export function isSessionExpired() {
  const now = Date.now()
  const started = Number(localStorage.getItem(SESSION_STARTED))
  const seen = Number(localStorage.getItem(LAST_ACTIVITY))
  return !started || !seen || now - seen > IDLE_LIMIT_MS || now - started > MAX_SESSION_MS
}

export function saveAuth(data: AuthState) {`)
edit('src/authStorage.ts',
  `Object.values(STORAGE_KEYS).forEach(key => localStorage.removeItem(key))`,
  `;[...Object.values(STORAGE_KEYS), SESSION_STARTED, LAST_ACTIVITY].forEach(key => localStorage.removeItem(key))`)

edit('src/sessionGuard.ts', `  clear: () => void
}`, `  clear: () => void
  isExpired: () => boolean
  touch: () => void
}`)
edit('src/sessionGuard.ts', `const CHECK_EVERY_MS = 5 * 60 * 1000`, `const CHECK_EVERY_MS = 60 * 1000`)
edit('src/sessionGuard.ts', `  const maybeRefresh = async () => {
    if (refreshInFlight) return refreshInFlight
    const stored = adapter.load()
    if (!stored) return
`, `  const maybeRefresh = async () => {
    const stored = adapter.load()
    if (!stored) return
    if (adapter.isExpired()) {
      expire()
      return
    }
    if (refreshInFlight) return refreshInFlight
`)
edit('src/sessionGuard.ts', `  void maybeRefresh()
  window.addEventListener('storage'`, `  // Kliknięcie po długiej przerwie nie może "ożywić" wygasłej sesji.
  const onActivity = () => {
    if (!adapter.load()) return
    if (adapter.isExpired()) expire()
    else adapter.touch()
  }
  window.addEventListener('pointerdown', onActivity, true)
  window.addEventListener('keydown', onActivity, true)

  void maybeRefresh()
  window.addEventListener('storage'`)

edit('src/main.tsx', `import { loadAuth, saveAuth, clearAuth } from './authStorage'`,
  `import { loadAuth, saveAuth, clearAuth, isSessionExpired, touchSession } from './authStorage'`)
edit('src/main.tsx', `  clear: clearAuth,
})`, `  clear: clearAuth,
  isExpired: isSessionExpired,
  touch: touchSession,
})`)

edit('src/App.tsx', `import { loadAuth, saveAuth, clearAuth, type AuthState } from './authStorage'`,
  `import { loadAuth, saveAuth, clearAuth, startSession, type AuthState } from './authStorage'`)
edit('src/App.tsx', `    saveAuth(state)
`, `    saveAuth(state)
    startSession()
`)

// ── 2. Brute force: obsługa 429 i odliczanie ────────────────────────────
const LF = 'src/components/LoginForm.tsx'
edit(LF, `import { useI18n } from '../i18n'`, `import { useI18n } from '../i18n'
import { useCountdown } from '../hooks/useCountdown'`)
edit(LF, `  const [error, setError] = useState<string | null>(null)
`, `  const [error, setError] = useState<string | null>(null)
  const [wait, setWait] = useCountdown(0)
`)
edit(LF, `      const data = await res.json()
`, `      if (res.status === 429) {
        setWait(Number(res.headers.get('Retry-After')) || 60)
        setError(t('login.tooMany'))
        return
      }
      const data = await res.json()
`)
edit(LF, `disabled={loading || !email || !password}`, `disabled={loading || wait > 0 || !email || !password}`)
edit(LF, `{loading ? t('login.submitting') : t('login.submit')}`,
  `{wait > 0 ? t('login.wait', { s: wait }) : loading ? t('login.submitting') : t('login.submit')}`)
edit('src/i18n/pl.ts', `  'login.error': 'Nieprawidłowy e-mail lub hasło.',`,
`  'login.error': 'Nieprawidłowy e-mail lub hasło.',
  'login.tooMany': 'Zbyt wiele prób logowania. Odczekaj chwilę.',
  'login.wait': 'Spróbuj za {s} s',`)
edit('src/i18n/en.ts', `  'login.error': 'Invalid email or password.',`,
`  'login.error': 'Invalid email or password.',
  'login.tooMany': 'Too many login attempts. Please wait.',
  'login.wait': 'Try again in {s} s',`)

// ── 3. Wstrzyknięcia: kolory palety trafiają do <style> wydruku QR ──────
edit('src/utils/qrExport.ts', `  return {
    dark: vars['--espresso'] || vars['--text-dark'] || DEFAULT_QR_COLORS.dark,
    accent: vars['--gold'] || DEFAULT_QR_COLORS.accent,
    light: vars['--parchment'] || DEFAULT_QR_COLORS.light,
  }`, `  const hex = (...values: (string | undefined)[]) => values.find(v => !!v && /^#[0-9a-f]{6}$/i.test(v))
  return {
    dark: hex(vars['--espresso'], vars['--text-dark']) ?? DEFAULT_QR_COLORS.dark,
    accent: hex(vars['--gold']) ?? DEFAULT_QR_COLORS.accent,
    light: hex(vars['--parchment']) ?? DEFAULT_QR_COLORS.light,
  }`)
edit('src/utils/imageUrl.ts', `  const full = `, `  if (!path.startsWith('/')) return ''
  const full = `)
edit('src/components/LoyaltyTab.tsx', `if (code.length !== 8) {`, `if (!/^[A-Z0-9]{8}$/.test(code)) {`)

// ── 4. Sekrety i HTTPS ──────────────────────────────────────────────────
edit('.gitignore', `*.local
`, `*.local
.env
.env.*
!.env.example
`)
edit('vite.config.ts', `  return {
    plugins:`, `  if (command === 'build') {
    for (const key of ['VITE_API_URL', 'VITE_COMPANY_URL', 'VITE_CUSTOMER_URL']) {
      if (!/^(https:\\/\\/|http:\\/\\/(localhost|127\\.0\\.0\\.1)(:|\\/|$))/.test(env[key] ?? '')) {
        throw new Error(\`\${key} musi być adresem https:// (http tylko dla localhost)\`)
      }
    }
  }

  return {
    plugins:`)

// ── 5. Nagłówki bezpieczeństwa ──────────────────────────────────────────
const VS = 'vite-security.ts'
edit(VS, `const ancestors = "'self'"`, `const ancestors = "'none'"`)
edit(VS, "`img-src 'self' data: blob: https: ${api}`", "`img-src 'self' data: blob: ${api}`")
edit(VS, `"font-src 'self' data: https:"`, `"font-src 'self' data:"`)
edit(VS, `'Permissions-Policy': 'camera=(), microphone=(), geolocation=(self)',`,
`'Permissions-Policy': 'camera=(), microphone=(), geolocation=(), payment=()',
        'X-Frame-Options': 'DENY',
        'Cross-Origin-Opener-Policy': 'same-origin',`)

// ── 6. nginx: ograniczenia DoS ──────────────────────────────────────────
edit('nginx.conf', `error_page 404 /404.html;`, `server_tokens off;
client_max_body_size 16k;
client_header_timeout 10s;
client_body_timeout 10s;
send_timeout 30s;
limit_req zone=company_req burst=60 nodelay;
limit_conn company_conn 30;
limit_req_status 429;
limit_conn_status 429;

# serwer statyczny: tylko odczyt
if ($request_method !~ ^(GET|HEAD)$) { return 405; }

# ukryte pliki (.env, .git)
location ~ /\\.(?!well-known) { deny all; }

error_page 404 /404.html;`)

const LIMITS = 'nginx-limits.conf'
const limits = `# Kontekst http {} — skopiuj do /etc/nginx/conf.d/
# Za Cloudflare Tunnel każde żądanie przychodzi od cloudflared, więc bez
# real_ip wszyscy użytkownicy dzieliliby jeden limit. Jeśli cloudflared działa
# w Dockerze, wpisz tu jego adres zamiast 127.0.0.1.
set_real_ip_from 127.0.0.1;
set_real_ip_from ::1;
real_ip_header CF-Connecting-IP;

limit_req_zone $binary_remote_addr zone=company_req:10m rate=20r/s;
limit_conn_zone $binary_remote_addr zone=company_conn:10m;
`

if (existsSync(LIMITS)) errors.push(`${LIMITS} już istnieje (skrypt był już uruchomiony?)`)
if (errors.length) {
  console.error('Nic nie zmieniono:\n' + errors.join('\n'))
  process.exit(1)
}
for (const [file, f] of out) writeFileSync(file, f.crlf ? f.text.replace(/\n/g, '\r\n') : f.text)
writeFileSync(LIMITS, limits)
console.log(`Zmieniono ${out.size} plików, dodano ${LIMITS}.`)
