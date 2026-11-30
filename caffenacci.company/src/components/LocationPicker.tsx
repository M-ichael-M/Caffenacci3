import { useState, useRef, useEffect } from 'react'
import * as maplibregl from 'maplibre-gl'
import 'maplibre-gl/dist/maplibre-gl.css'
import { ExternalLink, X } from 'lucide-react'
import { useI18n } from '../i18n'

// Styl mapy: OpenFreeMap „Liberty" — darmowe, bez klucza API, komercyjnie OK
// (dane © OpenStreetMap contributors, atrybucję dodaje MapLibre).
const MAP_STYLE = 'https://tiles.openfreemap.org/styles/liberty'

// Publiczny Nominatim: max 1 zapytanie/s, bez autouzupełniania, z cache.
// Przy większej skali zmień ten adres na własny Nominatim/Photon.
const NOMINATIM_URL = 'https://nominatim.openstreetmap.org/search'
const MIN_INTERVAL_MS = 1100
const MIN_QUERY_LEN = 3

let lastRequestAt = 0
const searchCache = new Map<string, NominatimResult[]>()
const sleep = (ms: number) => new Promise(r => setTimeout(r, ms))

interface NominatimResult {
  place_id: number
  display_name: string
  lat: string
  lon: string
}

interface Props {
  latitude:  number | null
  longitude: number | null
  onPositionChange: (lat: number, lng: number) => void

  locationVisible: boolean
  onLocationVisibleChange: (v: boolean) => void
  showMap: boolean
  onShowMapChange: (v: boolean) => void
  showGmapsLink: boolean
  onShowGmapsLinkChange: (v: boolean) => void
}

const DEFAULT_CENTER: [number, number] = [19.0, 52.0] // środek Polski (lng, lat)
const DEFAULT_ZOOM = 6
const PIN_ZOOM = 16

function Toggle({ checked, onChange, disabled = false }: {
  checked: boolean; onChange: (v: boolean) => void; disabled?: boolean
}) {
  return (
    <button
      type="button" role="switch" aria-checked={checked}
      disabled={disabled}
      onClick={() => onChange(!checked)}
      style={{
        width: 40, height: 22, borderRadius: 11, border: 'none',
        cursor: disabled ? 'not-allowed' : 'pointer',
        background: checked ? 'var(--espresso)' : 'var(--border)',
        opacity: disabled ? 0.45 : 1,
        position: 'relative', flexShrink: 0, transition: 'background 0.2s',
      }}
    >
      <span style={{
        position: 'absolute', top: 3, left: checked ? 20 : 3,
        width: 16, height: 16, borderRadius: '50%',
        background: checked ? 'var(--gold-soft)' : '#fff',
        transition: 'left 0.2s, background 0.2s',
        boxShadow: '0 1px 3px rgba(0,0,0,0.2)',
      }} />
    </button>
  )
}

export default function LocationPicker({
  latitude, longitude, onPositionChange,
  locationVisible, onLocationVisibleChange,
  showMap, onShowMapChange,
  showGmapsLink, onShowGmapsLinkChange,
}: Props) {
  const { t, lang } = useI18n()
  const [query, setQuery]             = useState('')
  const [results, setResults]         = useState<NominatimResult[]>([])
  const [searching, setSearching]     = useState(false)
  const [showResults, setShowResults] = useState(false)
  const [searchMsg, setSearchMsg]     = useState<string | null>(null)
  const abortRef = useRef<AbortController | null>(null)

  const mapContainerRef = useRef<HTMLDivElement>(null)
  const mapRef = useRef<maplibregl.Map | null>(null)
  const markerRef = useRef<maplibregl.Marker | null>(null)

  const hasPin = latitude !== null && longitude !== null

  const onPositionChangeRef = useRef(onPositionChange)
  onPositionChangeRef.current = onPositionChange

  // ── Inicjalizacja mapy (raz) ─────────────────────────────────────────

  useEffect(() => {
    if (!mapContainerRef.current || mapRef.current) return

    const map = new maplibregl.Map({
      container: mapContainerRef.current,
      style: MAP_STYLE,
      center: hasPin ? [longitude!, latitude!] : DEFAULT_CENTER,
      zoom: hasPin ? PIN_ZOOM : DEFAULT_ZOOM,
    })

    map.addControl(new maplibregl.NavigationControl({ showCompass: false }), 'top-right')

    map.on('click', e => {
      onPositionChangeRef.current(e.lngLat.lat, e.lngLat.lng)
    })

    mapRef.current = map
    return () => {
      markerRef.current?.remove()
      markerRef.current = null
      map.remove()
      mapRef.current = null
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  // ── Marker: dodaj / przesuń / usuń w zależności od pinezki ──────────

  useEffect(() => {
    const map = mapRef.current
    if (!map) return

    if (!hasPin) {
      markerRef.current?.remove()
      markerRef.current = null
      return
    }

    if (!markerRef.current) {
      markerRef.current = new maplibregl.Marker({ draggable: true, color: '#A9722F' })
        .setLngLat([longitude!, latitude!])
        .addTo(map)

      markerRef.current.on('dragend', () => {
        const pos = markerRef.current!.getLngLat()
        onPositionChangeRef.current(pos.lat, pos.lng)
      })
    } else {
      markerRef.current.setLngLat([longitude!, latitude!])
    }
  }, [hasPin, latitude, longitude])

  // Sprzątanie AbortController przy odmontowaniu
  useEffect(() => () => abortRef.current?.abort(), [])

  // ── Wyszukiwanie adresu przez Nominatim (OpenStreetMap) ────────────────
  // Język wyników podąża za językiem panelu. Zapytanie dopiero po Enter / kliknięciu.

  const runSearch = async () => {
    const q = query.trim()
    if (q.length < MIN_QUERY_LEN || searching) return
    setSearchMsg(null)

    const key = `${lang}|${q.toLowerCase()}`
    const cached = searchCache.get(key)
    if (cached) {
      setResults(cached); setShowResults(true)
      if (!cached.length) setSearchMsg(t('loc.noResults'))
      return
    }

    abortRef.current?.abort()
    const ctrl = new AbortController()
    abortRef.current = ctrl
    setSearching(true)
    try {
      const wait = MIN_INTERVAL_MS - (Date.now() - lastRequestAt)
      if (wait > 0) await sleep(wait)
      lastRequestAt = Date.now()

      const url = `${NOMINATIM_URL}?format=json&limit=5&accept-language=${encodeURIComponent(lang)}&q=${encodeURIComponent(q)}`
      const res = await fetch(url, { signal: ctrl.signal })
      if (!res.ok) throw new Error()
      const data: NominatimResult[] = await res.json()
      searchCache.set(key, data)
      setResults(data)
      setShowResults(true)
      if (!data.length) setSearchMsg(t('loc.noResults'))
    } catch (e) {
      if ((e as Error).name !== 'AbortError') setSearchMsg(t('loc.searchError'))
    } finally {
      setSearching(false)
    }
  }

  const selectResult = (r: NominatimResult) => {
    const lat = parseFloat(r.lat)
    const lng = parseFloat(r.lon)
    onPositionChange(lat, lng)
    setQuery(r.display_name)
    setShowResults(false)
    mapRef.current?.flyTo({ center: [lng, lat], zoom: PIN_ZOOM })
  }

  const clearPin = () => {
    onPositionChange(NaN, NaN) // rodzic zamienia NaN na null — patrz ProfileTab
  }

  const gmapsUrl = hasPin
    ? `https://www.google.com/maps?q=${latitude},${longitude}`
    : null

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>

      {/* Wyszukiwarka adresu — zapytanie dopiero po Enter / kliknięciu (polityka Nominatim) */}
      <div style={{ position: 'relative' }}>
        <div style={{ display: 'flex', gap: '0.5rem' }}>
          <input
            type="text"
            className="field__input"
            value={query}
            onChange={e => setQuery(e.target.value)}
            onKeyDown={e => { if (e.key === 'Enter') { e.preventDefault(); runSearch() } }}
            onFocus={() => results.length > 0 && setShowResults(true)}
            placeholder={t('loc.search.placeholder')}
          />
          <button
            type="button"
            className="btn btn--outline-dark"
            style={{ width: 'auto', whiteSpace: 'nowrap' }}
            onClick={runSearch}
            disabled={searching || query.trim().length < MIN_QUERY_LEN}
          >
            {searching ? t('loc.searching') : t('loc.search.button')}
          </button>
        </div>

        {searchMsg && (
          <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)', marginTop: '0.375rem' }}>{searchMsg}</p>
        )}

        {showResults && results.length > 0 && (
          <div style={{
            position: 'absolute', top: '100%', left: 0, right: 0, zIndex: 20,
            background: 'var(--surface)', border: '1px solid var(--border)',
            borderRadius: 'var(--radius-sm)', marginTop: '0.25rem', overflow: 'hidden',
            boxShadow: 'var(--shadow-pop)',
          }}>
            {results.map(r => (
              <button
                key={r.place_id}
                type="button"
                translate="no"
                onClick={() => selectResult(r)}
                style={{
                  display: 'block', width: '100%', textAlign: 'left',
                  padding: '0.625rem 0.875rem', border: 'none', background: 'none',
                  fontSize: '0.8125rem', color: 'var(--text-dark)', cursor: 'pointer',
                  borderBottom: '1px solid var(--border-soft)', fontFamily: 'inherit',
                }}
                onMouseEnter={e => (e.currentTarget.style.background = 'var(--surface-2)')}
                onMouseLeave={e => (e.currentTarget.style.background = 'none')}
              >
                {r.display_name}
              </button>
            ))}
            <div style={{ padding: '0.375rem 0.875rem', fontSize: '0.6875rem', color: 'var(--text-muted)' }}>
              © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noreferrer" className="link">OpenStreetMap contributors</a>
            </div>
          </div>
        )}
      </div>

      {/* Mapa */}
      <div className="loc-map-container" ref={mapContainerRef} />

      <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>
        {t('loc.hint')}
      </p>

      {/* Współrzędne + link + reset */}
      <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', flexWrap: 'wrap' }}>
        {hasPin ? (
          <>
            <span style={{ fontSize: '0.8125rem', color: 'var(--text-dark)', fontFamily: 'monospace' }}>
              {latitude!.toFixed(6)}, {longitude!.toFixed(6)}
            </span>
            {gmapsUrl && (
              <a href={gmapsUrl} target="_blank" rel="noreferrer" className="link" style={{ fontSize: '0.8125rem', display: 'inline-flex', alignItems: 'center', gap: '0.3rem' }}>
                {t('loc.gmapsPreview')} <ExternalLink size={13} />
              </a>
            )}
            <button type="button" className="me-remove-btn me-remove-item" onClick={clearPin}
              title={t('loc.removePin')} aria-label={t('loc.removePin')}>
              <X size={13} />
            </button>
          </>
        ) : (
          <span style={{ fontSize: '0.8125rem', color: 'var(--text-muted)' }}>{t('loc.noPin')}</span>
        )}
      </div>

      {/* Przełączniki widoczności */}
      <div style={{ borderTop: '1px solid var(--border)', paddingTop: '1rem', display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          <div>
            <div style={{ fontSize: '0.875rem', fontWeight: 500, color: 'var(--text-dark)' }}>{t('loc.visible.title')}</div>
            <div style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>{t('loc.visible.hint')}</div>
          </div>
          <Toggle checked={locationVisible} onChange={onLocationVisibleChange} disabled={!hasPin} />
        </div>

        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', opacity: locationVisible ? 1 : 0.45 }}>
          <div style={{ fontSize: '0.875rem', color: 'var(--text-dark)' }}>{t('loc.showMap')}</div>
          <Toggle checked={showMap} onChange={onShowMapChange} disabled={!locationVisible} />
        </div>

        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', opacity: locationVisible ? 1 : 0.45 }}>
          <div style={{ fontSize: '0.875rem', color: 'var(--text-dark)' }}>{t('loc.showGmaps')}</div>
          <Toggle checked={showGmapsLink} onChange={onShowGmapsLinkChange} disabled={!locationVisible} />
        </div>

        {!hasPin && (
          <p style={{ fontSize: '0.75rem', color: 'var(--error)' }}>
            {t('loc.needPin')}
          </p>
        )}
      </div>
    </div>
  )
}