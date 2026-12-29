"""Zabezpieczenia caffenacci.customer. Uruchom w katalogu głównym repo: python security_patch.py
Najpierw sprawdza wszystkie miejsca; jeśli choć jedno nie pasuje, niczego nie zapisuje."""
import re, sys
from pathlib import Path

ROOT = Path("caffenacci.customer")

NEW = {}
NEW["src/utils/safe.ts"] = r"""export function safeDecode(v: string): string {
  try { return decodeURIComponent(v) } catch { return v }
}

/** Segment ścieżki API z adresu strony: bez „/” i „..”, żeby nie dało się wyjść poza endpoint. */
export const pathId = (v: string) => (v === '.' || v === '..' ? '_' : encodeURIComponent(v))

export function safeHttpUrl(v: string): string | undefined {
  try { return ['http:', 'https:'].includes(new URL(v).protocol) ? v : undefined } catch { return undefined }
}

/** Z własnej palety tylko zmienne CSS z kolorem (bez url(), pozycjonowania itd.). */
export function safeTheme(p: Record<string, string>): Record<string, string> {
  return Object.fromEntries(Object.entries(p).filter(([k, v]) =>
    /^--[a-z0-9-]+$/i.test(k) && /^(#[0-9a-f]{3,8}|(rgb|hsl)a?\([\d\s.,%/]+\))$/i.test(String(v).trim())))
}
"""

NEW["src/utils/loginThrottle.ts"] = r"""// Tylko hamulec w przeglądarce. Właściwy limit musi egzekwować backend.
const KEY = 'caffenacci_login_fail'
const MAX_FAILS = 10
const PAUSE_S = 5 * 60

function read(): { n: number; until: number } {
  try { return { n: 0, until: 0, ...JSON.parse(localStorage.getItem(KEY) ?? '{}') } } catch { return { n: 0, until: 0 } }
}
export const loginWaitSeconds = () => Math.max(0, Math.ceil((read().until - Date.now()) / 1000))
export const resetLoginFailures = () => localStorage.removeItem(KEY)

/** Zwraca liczbę sekund przerwy (0 = można próbować dalej). */
export function noteLoginFailure(res: Response): number {
  let pause = 0
  let n = read().n
  if (res.status === 429) pause = Number(res.headers.get('Retry-After')) || PAUSE_S
  else if (res.status === 400 || res.status === 401) {
    if (++n >= MAX_FAILS) { pause = PAUSE_S; n = 0 }
  } else return 0
  localStorage.setItem(KEY, JSON.stringify({ n, until: pause ? Date.now() + pause * 1000 : 0 }))
  return pause
}
"""

NEW["src/authStorage.ts"] = r"""import { SESSION_EXPIRED_EVENT } from './sessionGuard'

export interface ClientAuthState {
  token: string
  user_id: string
  nick: string
  full_name: string
}

const IDLE_MS = 60 * 60 * 1000        // wylogowanie po godzinie bezczynności
const MAX_MS = 12 * 60 * 60 * 1000    // i najpóźniej 12 h od zalogowania

const STORAGE_KEYS = {
  token:     'caffenacci_client_token',
  user_id:   'caffenacci_client_user_id',
  nick:      'caffenacci_client_nick',
  full_name: 'caffenacci_client_full_name',
  login_at:  'caffenacci_client_login_at',
  seen:      'caffenacci_client_seen',
} as const

function expired() {
  const at = Number(localStorage.getItem(STORAGE_KEYS.login_at))
  const seen = Number(localStorage.getItem(STORAGE_KEYS.seen))
  const now = Date.now()
  return !at || !seen || now - at > MAX_MS || now - seen > IDLE_MS
}

export function saveClientAuth(data: ClientAuthState) {
  // Odświeżenie tokenu nie może przedłużać limitu 12 h.
  if (localStorage.getItem(STORAGE_KEYS.user_id) !== data.user_id || expired()) {
    localStorage.setItem(STORAGE_KEYS.login_at, String(Date.now()))
    localStorage.setItem(STORAGE_KEYS.seen, String(Date.now()))
  }
  localStorage.setItem(STORAGE_KEYS.token,     data.token)
  localStorage.setItem(STORAGE_KEYS.user_id,   data.user_id)
  localStorage.setItem(STORAGE_KEYS.nick,      data.nick)
  localStorage.setItem(STORAGE_KEYS.full_name, data.full_name)
}

export function clearClientAuth() {
  Object.values(STORAGE_KEYS).forEach(k => localStorage.removeItem(k))
}

export function loadClientAuth(): ClientAuthState | null {
  const token     = localStorage.getItem(STORAGE_KEYS.token)
  const user_id   = localStorage.getItem(STORAGE_KEYS.user_id)
  const nick      = localStorage.getItem(STORAGE_KEYS.nick)
  const full_name = localStorage.getItem(STORAGE_KEYS.full_name)
  if (!token || !user_id || !nick || !full_name) return null
  if (expired()) {
    clearClientAuth()
    queueMicrotask(() => window.dispatchEvent(new CustomEvent(SESSION_EXPIRED_EVENT, { detail: {} })))
    return null
  }
  return { token, user_id, nick, full_name }
}

export function startSessionTimeout() {
  const touch = () => {
    // najpierw sprawdzenie wygaśnięcia, dopiero potem zapis aktywności
    if (loadClientAuth()) localStorage.setItem(STORAGE_KEYS.seen, String(Date.now()))
  }
  window.addEventListener('pointerdown', touch, true)
  window.addEventListener('keydown', touch, true)
  window.setInterval(() => { loadClientAuth() }, 30_000)
}
"""

EDITS = []  # (plik, stare, nowe, ile razy musi wystąpić)
def edit(f, old, new, n=1): EDITS.append((f, old, new, n))
def after(f, anchor, add): edit(f, anchor, anchor + "\n" + add)

f = "src/main.tsx"
edit(f, "import { loadClientAuth, saveClientAuth, clearClientAuth } from './authStorage'",
        "import { loadClientAuth, saveClientAuth, clearClientAuth, startSessionTimeout } from './authStorage'")
edit(f, "void loadSystem(SITE_LANGUAGES", "startSessionTimeout()\nvoid loadSystem(SITE_LANGUAGES")

f = "src/components/LoginForm.tsx"
after(f, "import ForgotPasswordForm from './ForgotPasswordForm'",
      "import { useCooldown } from '../hooks/useCooldown'\nimport { loginWaitSeconds, noteLoginFailure, resetLoginFailures } from '../utils/loginThrottle'")
after(f, "const [error, setError] = useState<string | null>(null)", "  const wait = useCooldown(loginWaitSeconds())")
after(f, "e.preventDefault()", "    if (loginWaitSeconds() > 0) return")
edit(f, "setError(apiErrorText(data?.detail, t, 'login.err_credentials'))",
        "const pause = noteLoginFailure(res)\n        if (pause) wait.start(pause)\n        else setError(apiErrorText(data?.detail, t, 'login.err_credentials'))")
edit(f, "onSuccess(data as LoginResponse)", "resetLoginFailures()\n      onSuccess(data as LoginResponse)")
edit(f, "disabled={loading || !email || !password}", "disabled={loading || !email || !password || wait.left > 0}")
edit(f, "{error && (", "{wait.left > 0 && <div className=\"form-error\" role=\"alert\">{t('login.err_locked', { seconds: wait.left })}</div>}\n\n        {error && (")

for lang, text in (("pl", "Zbyt wiele prób logowania. Spróbuj ponownie za {seconds} s."),
                   ("en", "Too many login attempts. Try again in {seconds} s.")):
    edit(f"src/i18n/system/{lang}.json", '"login.session_expired":', f'"login.err_locked": "{text}",\n  "login.session_expired":')

# Sprawdzanie e-maila na żywo zdradzało, kto ma konto
f = "src/components/RegisterForm.tsx"
edit(f, "const [emailStatus, setEmailStatus] =", "const [emailStatus] =")
edit(f, re.compile(r"  useEffect\(\(\) => \{\n    const email = .*?\}, \[form\.email\]\)\n", re.S), "")

f = "src/components/CafePage/CafePage.tsx"
after(f, "import { useThemeStyles } from './themeStyles'", "import { pathId, safeHttpUrl, safeTheme } from '../../utils/safe'")
edit(f, "${identifier}", "${pathId(identifier)}", 4)
edit(f, "(data.custom_palette as CSSProperties)", "(safeTheme(data.custom_palette) as CSSProperties)")
edit(f, "href={s.url}", "href={safeHttpUrl(s.url)}")

# Błędny %xx w adresie wywracał całą aplikację
f = "src/App.tsx"
after(f, "import './utils/sitePaths'", "import { safeDecode } from './utils/safe'")
edit(f, "decodeURIComponent(m[1])", "safeDecode(m[1])", 2)
f = "src/utils/sitePaths.ts"
edit(f, "decodeURIComponent(m[1])", "safeDecode(m[1])")
edit(f, "declare global {", "import { safeDecode } from './safe'\n\ndeclare global {")
f = "src/utils/slugUrl.ts"
edit(f, "decodeURIComponent(m[2])", "safeDecode(m[2])")
edit(f, "export function syncCafeSlugInUrl", "import { safeDecode } from './safe'\n\nexport function syncCafeSlugInUrl")

edit("src/components/ResponsiveImage.tsx", "const full = `${API_URL}${path}`",
     "const full = `${API_URL}${path.startsWith('/') ? path : `/${path}`}`")

for name in ("SimpleReservationForm", "AdvancedReservationForm"):
    edit(f"src/components/CafePage/{name}.tsx", "placeholder={t('res.comment_ph')}", "placeholder={t('res.comment_ph')} maxLength={1000}")

# CSP
f = "vite-security.ts"
edit(f, "`img-src 'self' data: blob: https: ${api}`", "`img-src 'self' data: blob: ${api} https://tiles.openfreemap.org`")
edit(f, "\"font-src 'self' data: https:\"", "\"font-src 'self' data:\"")
edit(f, "`frame-src 'self' blob: ${customer}`", "\"frame-src 'none'\", \"script-src-attr 'none'\"")

edit("nginx.conf", "location / {", "server_tokens off;\nclient_max_body_size 1m;\n\nlocation ~ /\\.(?!well-known) {\n    deny all;\n}\n\nlocation / {")

def main():
    if not ROOT.is_dir():
        sys.exit("Uruchom w katalogu głównym repo (tam, gdzie jest caffenacci.customer).")
    if (ROOT / "src/utils/safe.ts").exists():
        sys.exit("Patch wygląda na już zastosowany.")
    files, crlf, errors = {}, {}, []
    for rel, old, new, n in EDITS:
        if rel not in files:
            raw = (ROOT / rel).read_bytes().decode("utf-8")
            crlf[rel] = "\r\n" in raw
            files[rel] = raw.replace("\r\n", "\n")
        if isinstance(old, str):
            found = files[rel].count(old)
            result = files[rel].replace(old, new)
        else:
            result, found = old.subn(new, files[rel])
        if found != n:
            errors.append(f"{rel}: oczekiwano {n}, znaleziono {found}: {getattr(old, 'pattern', old)!r}")
        files[rel] = result
    if errors:
        sys.exit("Nic nie zmieniono:\n" + "\n".join(errors))
    files.update(NEW)
    for rel, text in files.items():
        if crlf.get(rel): text = text.replace("\n", "\r\n")
        (ROOT / rel).write_bytes(text.encode("utf-8"))
        print("OK", rel)

main()
