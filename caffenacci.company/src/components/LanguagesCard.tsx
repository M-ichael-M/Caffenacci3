import { forwardRef, useState, useEffect, useCallback, useImperativeHandle, useMemo, useRef } from 'react'
import { Languages, Download, Upload, Loader2, FileText, CheckCircle2 } from 'lucide-react'
import { API_URL } from '../config'
import { makeCollator } from '../utils/localeFormat'
import { useI18n } from '../i18n'
import { Combobox as SearchableSelect } from './Combobox'
import CollapsibleCard from './CollapsibleCard'
import { useToast } from './Toast'
export { SearchableSelect }

// ── Types (zgodne z backend/app/schemas/translation.py) ───────────────────

type TrState = 'disabled' | 'not_generated' | 'awaiting_upload' | 'current' | 'stale'

interface LanguageInfo {
  code: string
  name_en: string
  native_name: string
  dir: 'ltr' | 'rtl'
  locale: string
  collator_locale: string
}

interface PackageInfo {
  id: string
  version: number
  language: string
  source_language: string
  created_at: string
  units_count: number
  is_current: boolean
}

interface PackageFile extends PackageInfo {
  filename: string
  content: string
}

interface Overview {
  settings: {
    primary_language: string
    secondary_language: string | null
    currency: string
    time_zone: string
  }
  status: {
    state: TrState
    secondary_language: string | null
    units_count: number
    translation: { language: string; package_version: number; uploaded_at: string; units_count: number } | null
    latest_package: PackageInfo | null
    changes: { added: number; removed: number } | null
  }
}

export interface LanguagesHandle {
  /** true = nic do zapisania albo zapis się udał */
  save: () => Promise<boolean>
  discard: () => void
}

interface Props {
  token: string
  onDirtyChange?: (dirty: boolean) => void
}

// ── Helpers ──────────────────────────────────────────────────────────────

class ApiError extends Error {
  detail: unknown
  constructor(detail: unknown) { super('api'); this.detail = detail }
}

async function api<T>(token: string, path: string, init: RequestInit = {}): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, {
    ...init,
    headers: { ...(init.headers as Record<string, string> | undefined), Authorization: `Bearer ${token}` },
  })
  const data = await res.json().catch(() => null)
  if (!res.ok) throw new ApiError(data?.detail)
  return data as T
}

function triggerDownload(p: { filename: string; content: string }) {
  const url = URL.createObjectURL(new Blob([p.content], { type: 'text/plain;charset=utf-8' }))
  const a = document.createElement('a')
  a.href = url
  a.download = p.filename
  document.body.appendChild(a)
  a.click()
  a.remove()
  setTimeout(() => URL.revokeObjectURL(url), 1000)
}

export function timeZones(): string[] {
  try {
    const intl = Intl as unknown as { supportedValuesOf?: (k: string) => string[] }
    const list = intl.supportedValuesOf?.('timeZone')
    if (list && list.length) return list.includes('UTC') ? list : ['UTC', ...list]
  } catch { /* fallback poniżej */ }
  return ['Europe/Warsaw', 'UTC']
}

const STATE_BADGE: Record<TrState, string> = {
  disabled:        'pf-badge--private',
  not_generated:   'pf-badge--private',
  awaiting_upload: 'pf-badge--warn',
  current:         'pf-badge--public',
  stale:           'pf-badge--warn',
}

// ═════════════════════════════════════════════════════════════════════════════

const LanguagesCard = forwardRef<LanguagesHandle, Props>(function LanguagesCard({ token, onDirtyChange }, ref) {
  const { t, tApi } = useI18n()
  const toast = useToast()
  const [languages, setLanguages]   = useState<LanguageInfo[]>([])
  const [overview, setOverview]     = useState<Overview | null>(null)
  const [loading, setLoading]       = useState(true)
  const [loadFailed, setLoadFailed] = useState(false)

  const [primary, setPrimary]     = useState('pl')
  const [secondary, setSecondary] = useState('')

  const [generating, setGenerating] = useState(false)
  const [readyPkg, setReadyPkg]     = useState<PackageFile | null>(null)
  const [genError, setGenError]     = useState<string | null>(null)

  const [file, setFile]           = useState<File | null>(null)
  const [uploading, setUploading] = useState(false)
  const [uploadMsg, setUploadMsg] = useState<{ type: 'ok' | 'err'; text: string } | null>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)

  const errMsg = (e: unknown, fallbackKey: string): string => {
    if (!(e instanceof ApiError)) return t(fallbackKey)
    const d = e.detail
    if (Array.isArray(d)) {
      const msgs = d
        .map(x => String((x as { msg?: string }).msg ?? '').replace(/^Value error, /, ''))
        .filter(Boolean)
      return msgs.length ? msgs.map(m => tApi(m, fallbackKey)).join(' ') : t(fallbackKey)
    }
    return tApi(d, fallbackKey)
  }

  const applyOverview = useCallback((o: Overview) => {
    setOverview(o)
    setPrimary(o.settings.primary_language)
    setSecondary(o.settings.secondary_language ?? '')
  }, [])

  const refresh = useCallback(async () => {
    try { applyOverview(await api<Overview>(token, '/i18n/settings')) } catch { /* zostaw poprzedni stan */ }
  }, [token, applyOverview])

  useEffect(() => {
    (async () => {
      try {
        const [opts, ov] = await Promise.all([
          api<{ languages: LanguageInfo[] }>(token, '/i18n/options'),
          api<Overview>(token, '/i18n/settings'),
        ])
        setLanguages(opts.languages)
        applyOverview(ov)
      } catch { setLoadFailed(true) }
      finally { setLoading(false) }
    })()
  }, [token, applyOverview])

  useEffect(() => {
    window.addEventListener('caffenacci:profile-saved', refresh)
    return () => window.removeEventListener('caffenacci:profile-saved', refresh)
  }, [refresh])

  const labelOf = useMemo(() => {
    const byCode = new Map(languages.map(l => [l.code, l]))
    return (code: string): string => {
      const l = byCode.get(code)
      if (!l) return code
      return l.name_en.toLowerCase() === l.native_name.toLowerCase() ? l.name_en : `${l.name_en} — ${l.native_name}`
    }
  }, [languages])

  const sortedLanguages = useMemo(() => {
    const c = makeCollator('en')
    return languages.slice().sort((a, b) => c.compare(labelOf(a.code), labelOf(b.code)))
  }, [languages, labelOf])

  const saved = overview?.settings
  const dirty = !!saved && (saved.primary_language !== primary || (saved.secondary_language ?? '') !== secondary)

  useEffect(() => { onDirtyChange?.(dirty) }, [dirty, onDirtyChange])

  // ── Zapis (wywoływany wspólnym paskiem w WebsiteTab) ─────────────────────

  useImperativeHandle(ref, () => ({
    save: async () => {
      if (!dirty) return true
      try {
        const ov = await api<Overview>(token, '/i18n/settings', {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ primary_language: primary, secondary_language: secondary || null }),
        })
        applyOverview(ov)
        setReadyPkg(null)
        window.dispatchEvent(new Event('caffenacci:profile-saved'))
        return true
      } catch (e) {
        toast.error(errMsg(e, 'languages.err.save'))
        return false
      }
    },
    discard: () => {
      if (saved) { setPrimary(saved.primary_language); setSecondary(saved.secondary_language ?? '') }
    },
  }))

  const handleGenerate = async () => {
    setGenerating(true); setGenError(null)
    try {
      setReadyPkg(await api<PackageFile>(token, '/i18n/packages', { method: 'POST' }))
      await refresh()
    } catch (e) { setGenError(errMsg(e, 'languages.err.generate')) }
    finally { setGenerating(false) }
  }

  const handleDownloadLatest = async (id: string) => {
    setGenError(null)
    try { triggerDownload(await api<PackageFile>(token, `/i18n/packages/${id}`)) }
    catch (e) { setGenError(errMsg(e, 'languages.err.download')) }
  }

  const handleUpload = async () => {
    if (!file) return
    setUploading(true); setUploadMsg(null)
    try {
      const fd = new FormData()
      fd.append('file', file)
      applyOverview(await api<Overview>(token, '/i18n/upload', { method: 'POST', body: fd }))
      setUploadMsg({ type: 'ok', text: t('languages.uploaded') })
      setFile(null); setReadyPkg(null)
      if (fileInputRef.current) fileInputRef.current.value = ''
    } catch (e) { setUploadMsg({ type: 'err', text: errMsg(e, 'languages.err.upload') }) }
    finally { setUploading(false) }
  }

  // ── Render ───────────────────────────────────────────────────────────────

  if (loading) {
    return <div className="loading-state"><div className="loading-spinner" /><p>{t('languages.loading')}</p></div>
  }
  if (loadFailed || !overview) {
    return <div className="form-error" role="alert">{t('languages.err.load')}</div>
  }

  const st = overview.status
  const hasSecondary = !!saved?.secondary_language
  const secLabel = saved?.secondary_language ? labelOf(saved.secondary_language) : ''
  const readyInfo: { id: string; version: number } | null =
    readyPkg ?? (st.latest_package?.is_current ? st.latest_package : null)
  const changesText = st.changes ? t('languages.stale.changes', { added: st.changes.added, removed: st.changes.removed }) : ''

  const badge = hasSecondary
    ? <span className={`pf-badge ${STATE_BADGE[st.state]}`}>{t(`languages.state.${st.state}`)}</span>
    : undefined

  return (
    <CollapsibleCard id="languages" icon={Languages} title={t('languages.title')} badge={badge}>
      <p className="lg-hint">{t('languages.intro')}</p>

      <div className="lg-pickers">
        <SearchableSelect label={t('languages.primary')} value={primary}
          onChange={value => { setPrimary(value); if (value === secondary) setSecondary('') }}
          placeholder={t('languages.searchLanguage')}
          options={sortedLanguages.map(l => ({ value: l.code, label: labelOf(l.code), searchText: `${l.code} ${l.name_en} ${l.native_name}` }))} />
        <SearchableSelect label={t('languages.secondary')} value={secondary}
          onChange={setSecondary} placeholder={t('languages.searchLanguage')} emptyLabel={t('languages.none')}
          options={sortedLanguages.filter(l => l.code !== primary).map(l => ({ value: l.code, label: labelOf(l.code), searchText: `${l.code} ${l.name_en} ${l.native_name}` }))} />
      </div>

      {hasSecondary && (
        <>
          {dirty && <div className="pf-note pf-note--warn" role="status">{t('languages.dirty')}</div>}

          {!dirty && st.state === 'stale' && (
            <div className="pf-note pf-note--warn" role="status">
              {t('languages.stale', { changes: changesText, lang: secLabel })}
            </div>
          )}
          {!dirty && st.state === 'current' && st.translation && (
            <div className="form-success" style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
              <CheckCircle2 size={16} />
              {t('languages.current', { version: st.translation.package_version, texts: t('languages.texts', { count: st.translation.units_count }) })}
            </div>
          )}

          <ol className="lg-steps">
            {/* 1 — generowanie */}
            <li className="lg-step">
              <span className="lg-step__n" aria-hidden="true">1</span>
              <div className="lg-step__body">
                <div className="lg-step__title">{t('languages.step1')}</div>
                <div className="lg-step__row">
                  <button type="button" className="btn btn--outline-dark btn--sm"
                    style={{ width: 'auto', display: 'inline-flex', alignItems: 'center', gap: '0.5rem' }}
                    onClick={handleGenerate} disabled={generating || dirty}>
                    {generating ? <Loader2 size={15} className="ws-spin" /> : <FileText size={15} />}
                    {t('languages.generate')}
                  </button>
                  {st.units_count > 0 && (
                    <span className="lg-step__meta">{t('languages.toTranslate', { texts: t('languages.texts', { count: st.units_count }) })}</span>
                  )}
                </div>
                {genError && <div className="form-error">{genError}</div>}
                {readyInfo && (
                  <div className="lg-file">
                    <span translate="no">{readyPkg ? readyPkg.filename : t('languages.file.title', { version: readyInfo.version })}</span>
                    <button type="button" className="btn btn--primary btn--sm"
                      style={{ width: 'auto', marginTop: 0, display: 'inline-flex', alignItems: 'center', gap: '0.4rem' }}
                      onClick={() => readyPkg ? triggerDownload(readyPkg) : handleDownloadLatest(readyInfo.id)}>
                      <Download size={14} /> {t('languages.download')}
                    </button>
                  </div>
                )}
              </div>
            </li>

            {/* 2 — tłumaczenie (instrukcja zwinięta) */}
            <li className="lg-step">
              <span className="lg-step__n" aria-hidden="true">2</span>
              <div className="lg-step__body">
                <div className="lg-step__title">{t('languages.step2', { lang: secLabel })}</div>
                <details className="lg-help">
                  <summary>{t('languages.help')}</summary>
                  <p>{t('languages.step2.a')} <code>[[[0001]]]</code> {t('languages.step2.b')}</p>
                </details>
              </div>
            </li>

            {/* 3 — wgranie */}
            <li className="lg-step">
              <span className="lg-step__n" aria-hidden="true">3</span>
              <div className="lg-step__body">
                <div className="lg-step__title">{t('languages.step3')}</div>
                <div className="translation-file-row">
                  <input ref={fileInputRef} className="translation-file-input" type="file" accept=".txt,text/plain"
                    onChange={e => { setFile(e.target.files?.[0] ?? null); setUploadMsg(null) }} />
                  <button type="button" className="btn btn--outline-dark btn--sm translation-file-button"
                    onClick={() => fileInputRef.current?.click()}>
                    <FileText size={15} /> {file ? t('languages.file.change') : t('languages.file.choose')}
                  </button>
                  <span className={`translation-file-name${file ? ' translation-file-name--selected' : ''}`} translate="no">
                    {file?.name ?? t('languages.file.none')}
                  </span>
                </div>
                <div>
                  <button type="button" className="btn btn--primary btn--sm"
                    style={{ width: 'auto', marginTop: 0, display: 'inline-flex', alignItems: 'center', gap: '0.5rem' }}
                    onClick={handleUpload} disabled={!file || uploading || dirty}>
                    {uploading ? <Loader2 size={15} className="ws-spin" /> : <Upload size={15} />}
                    {t('languages.upload')}
                  </button>
                </div>
                {uploadMsg && <div className={uploadMsg.type === 'ok' ? 'form-success' : 'form-error'}>{uploadMsg.text}</div>}
              </div>
            </li>
          </ol>
        </>
      )}
    </CollapsibleCard>
  )
})

export default LanguagesCard