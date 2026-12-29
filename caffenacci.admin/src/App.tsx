import { useCallback, useEffect, useState } from 'react'

const TABS = { reports: 'Zgłoszenia', cafes: 'Kawiarnie', clients: 'Użytkownicy', reviews: 'Opinie', promos: 'Kody', audit: 'Dziennik' }
type Tab = keyof typeof TABS
type Row = Record<string, string | number | boolean | null>
const LABEL: Record<string, string> = { block: 'Zablokuj', unblock: 'Odblokuj', block_publish: 'Zablokuj stronę', unblock_publish: 'Odblokuj stronę', delete: 'Usuń', delete_reply: 'Usuń odpowiedź', resolve: 'Zamknij jako zasadne', reject: 'Odrzuć', toggle: 'Włącz/wyłącz' }
const actions = (t: Tab, r: Row) =>
  t === 'cafes' ? [r.blocked ? 'unblock' : 'block', r.publish_blocked ? 'unblock_publish' : 'block_publish', 'delete']
  : t === 'clients' ? [r.blocked ? 'unblock' : 'block', 'delete']
  : t === 'reviews' ? [...(r.owner_reply ? ['delete_reply'] : []), 'delete']
  : t === 'reports' ? (r.status === 'open' ? ['resolve', 'reject'] : [])
  : t === 'promos' ? ['toggle'] : []

export default function App() {
  const [token, setToken] = useState('')
  const [tab, setTab] = useState<Tab>('reports')
  const [q, setQ] = useState('')
  const [page, setPage] = useState(0)
  const [rows, setRows] = useState<Row[]>([])
  const [detail, setDetail] = useState('')
  const [msg, setMsg] = useState('')

  const api = useCallback(async (path: string, body?: object) => {
    const res = await fetch('/api' + path, { method: body ? 'POST' : 'GET', headers: { 'X-Admin-Token': token, 'Content-Type': 'application/json' }, body: body && JSON.stringify(body) })
    if (res.status === 413 || res.status === 429) {
      const retry = Number(res.headers.get('Retry-After'))
      window.dispatchEvent(new CustomEvent('caffenacci:api-limit', { detail: {
        status: res.status, retryAfter: retry > 0 ? retry : null,
      } }))
    }
    if (res.status === 401) {
      setToken(''); setRows([]); setDetail('')
      throw new Error('Sesja wygasła lub token jest nieprawidłowy. Zaloguj się ponownie.')
    }
    const data = await res.json().catch(() => null)
    if (!res.ok) {
      const detail = data?.detail
      const validation = Array.isArray(detail) ? detail.map((item: { loc?: string[]; type?: string; msg?: string }) => {
        if (item.loc?.includes('reason') && item.type === 'string_too_short') return 'Uzasadnienie musi mieć co najmniej 5 znaków.'
        if (item.loc?.includes('reason') && item.type === 'string_too_long') return 'Uzasadnienie może mieć najwyżej 1000 znaków.'
        return `${item.loc?.slice(1).join('.') || 'Dane'}: ${item.msg || 'Nieprawidłowa wartość'}`
      }).join(' ') : ''
      throw new Error(typeof detail === 'string' ? detail : validation || `Błąd ${res.status}`)
    }
    return data
  }, [token])

  const load = useCallback(() => {
    api(`/list/${tab}?q=${encodeURIComponent(q)}&offset=${page * 100}`).then(d => { setRows(d); setMsg('') }).catch(e => { setRows([]); setMsg(e.message) })
  }, [api, tab, q, page])
  useEffect(() => { if (token) load() }, [token, load])

  async function run(action: string, r: Row) {
    const entered = prompt(`${LABEL[action]}: podaj uzasadnienie (5–1000 znaków, trafi do dziennika i e-maila)`)
    if (entered === null) return
    const reason = entered.trim()
    if (reason.length < 5 || reason.length > 1000) {
      setMsg('Uzasadnienie musi mieć od 5 do 1000 znaków.')
      return
    }
    try { await api('/action', { action, kind: tab, id: r.id, reason }); load() } catch (e) { setMsg((e as Error).message) }
  }
  async function addPromo() {
    const code = prompt('Kod'); const days = Number(prompt('Liczba dni'))
    if (code && days) await api('/promos', { code, days }).then(load).catch(e => setMsg(e.message))
  }

  if (!token) return (
    <form className="login" onSubmit={e => { e.preventDefault(); setMsg(''); setToken(new FormData(e.currentTarget).get('t') as string) }}>
      <h1>Caffenacci admin</h1>
      {msg && <p role="alert">{msg}</p>}
      <input name="t" type="password" placeholder="Token administratora" autoFocus required />
      <button>Wejdź</button>
    </form>
  )
  return (
    <div className="shell">
      <nav>
        <b>Caffenacci</b>
        {(Object.keys(TABS) as Tab[]).map(t => <button key={t} aria-current={t === tab} onClick={() => { setTab(t); setRows([]); setQ(''); setPage(0); setDetail('') }}>{TABS[t]}</button>)}
        <button onClick={() => { setToken(''); setRows([]); setDetail(''); setMsg('') }}>Wyloguj</button>
      </nav>
      <main>
        <h1>{TABS[tab]}</h1>
        {['cafes', 'clients', 'reviews'].includes(tab) && <input placeholder="Szukaj" value={q} onChange={e => { setQ(e.target.value); setPage(0) }} />}
        {tab === 'promos' && <button onClick={addPromo}>Dodaj kod</button>}
        {msg && <p role="alert">{msg}</p>}
        {detail && <section><button onClick={() => setDetail('')}>Zamknij szczegóły</button><pre>{detail}</pre></section>}
        {rows.length === 0 ? <p>Brak pozycji.</p> : rows.map((r, i) => (
          <article key={i}>
            <dl>{Object.entries(r).filter(([, v]) => v !== null && v !== false && v !== '').map(([k, v]) => <div key={k}><dt>{k}</dt><dd>{String(v)}</dd></div>)}</dl>
            {(tab === 'cafes' || tab === 'clients') && <button onClick={() => api(`/${tab}/${r.id}`).then(d => { setDetail(JSON.stringify(d, null, 2)); scrollTo(0, 0) }).catch(e => setMsg(e.message))}>Szczegóły i historia</button>}
            {actions(tab, r).map(a => <button key={a} className={a.startsWith('delete') ? 'danger' : ''} onClick={() => run(a, r)}>{LABEL[a]}</button>)}
          </article>
        ))}
        <button disabled={!page} onClick={() => setPage(page - 1)}>Poprzednie</button>
        <button disabled={rows.length < 100} onClick={() => setPage(page + 1)}>Następne</button>
      </main>
    </div>
  )
}
