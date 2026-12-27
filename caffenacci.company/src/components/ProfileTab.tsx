import { useState, useEffect, useCallback, useRef, useMemo, type ReactNode } from 'react'
import {
  AlertTriangle, BadgeCheck, ChevronDown, Clock, Coffee, FileText, Globe, Image as ImageIcon,
  Images, Mail, Map as MapIcon, MapPin, Plus, Save, Send, Share2, Star, Store, Undo2, Users, X,
  type LucideIcon,
} from 'lucide-react'
import LocationPicker from './LocationPicker'
import LogoCropper from './LogoCropper'
import RegionCard, { type RegionHandle } from './RegionCard'
import InfoTooltip from './InfoTooltip'
import { BADGE_CATALOG, MAX_FEATURED_BADGES } from '../badges'
import { API_URL } from '../config'
import { thumbUrl } from '../utils/imageUrl'
import { useI18n } from '../i18n'
import { useCafeSettings } from './CafeSettingsContext'
import { addDays, todayInTz } from '../utils/cafeTime'
import { useToast } from './Toast'
import { useUnsavedChanges } from '../hooks/useUnsavedChanges'
import { useMediaQuery } from '../hooks/useMediaQuery'
import {
  isValidBuildingNumber, isValidCafeName, isValidCity, isValidEmail, isValidPostalCode,
  isValidStreet, normalizeSpaces,
} from '../utils/validation'

// ── Typy serwera ──────────────────────────────────────────────────────────

interface WeeklyHours { day_of_week: number; open_time: string | null; close_time: string | null }
interface HourException { id?: string; date: string; is_closed: boolean; open_time: string | null; close_time: string | null }
interface SocialLink { id?: string; platform: string; url: string; label: string | null; visible: boolean; position: number }
interface Employee {
  id?: string; full_name: string; role: string; bio: string | null; visible: boolean; position: number
  email: string | null; access_enabled?: boolean; invited_at?: string | null
}
interface ProfileBadge { id?: string; key: string; featured: boolean }
interface GalleryImage { id: string; url: string; position: number }

interface CafeProfileData {
  id: string; cafe_id: string; rename_locked_until: string | null
  owner_name: string; email: string; phone: string
  cafe_name: string; country: string; city: string; street: string; building_number: string
  postal_code?: string | null
  contact_email: string | null; contact_email_visible: boolean
  contact_phone: string | null; contact_phone_visible: boolean
  description: string | null; description_visible: boolean
  latitude: number | null; longitude: number | null
  location_visible: boolean; location_show_map: boolean; location_show_gmaps_link: boolean
  logo_url: string | null; logo_complete: boolean
  weekly_hours: WeeklyHours[]; hour_exceptions: HourException[]
  social_links: SocialLink[]; employees: Employee[]; badges: ProfileBadge[]
  gallery_visible: boolean; gallery_images: GalleryImage[]
  profile_complete: boolean; updated_at: string | null
}

// ── Szkic (to, co użytkownik edytuje przyciskiem „Zapisz”) ─────────────────

interface SocialDraft { _uid: string; id?: string; platform: string; url: string; label: string; visible: boolean }
interface EmployeeDraft { _uid: string; id?: string; full_name: string; role: string; bio: string; visible: boolean; email: string }

interface Draft {
  cafe_name: string; street: string; building_number: string; postal_code: string; city: string
  contact_email: string; contact_email_visible: boolean
  contact_phone: string; contact_phone_visible: boolean
  description: string; description_visible: boolean
  latitude: number | null; longitude: number | null
  location_visible: boolean; location_show_map: boolean; location_show_gmaps_link: boolean
  gallery_visible: boolean
  weekly_hours: WeeklyHours[]
  social_links: SocialDraft[]
  employees: EmployeeDraft[]
  badges: { key: string; featured: boolean }[]
}

type Errors = Record<string, string>   // klucz pola → klucz tłumaczenia (lub gotowy tekst z serwera)

const PLATFORM_OPTIONS: { value: string; label?: string; placeholder: string }[] = [
  { value: 'google', label: 'Google Business Profile', placeholder: 'https://g.page/yourcafe' },
  { value: 'instagram', label: 'Instagram', placeholder: 'https://instagram.com/yourcafe' },
  { value: 'facebook', label: 'Facebook', placeholder: 'https://facebook.com/yourcafe' },
  { value: 'x', label: 'X (Twitter)', placeholder: 'https://x.com/yourcafe' },
  { value: 'tiktok', label: 'TikTok', placeholder: 'https://tiktok.com/@yourcafe' },
  { value: 'other', placeholder: 'https://…' },
]
const MAX_EXCEPTION_DAYS_AHEAD = 21
const MAX_GALLERY_IMAGES = 10
const SERVER_FIELDS = ['cafe_name', 'street', 'building_number', 'postal_code', 'city', 'contact_email', 'contact_phone', 'description']
function normalizeSocialUrl(value: string): string {
  const url = value.trim()
  return url.includes('://') ? url : `https://${url}`
}

function isValidSocialUrl(value: string): boolean {
  try {
    const url = new URL(normalizeSocialUrl(value))
    return ['http:', 'https:'].includes(url.protocol) && !!url.hostname && !url.username && !url.password
  } catch {
    return false
  }
}

const uid = () => Math.random().toString(36).slice(2)

function weekdayNames(locale: string): string[] {
  return [0, 1, 2, 3, 4, 5, 6].map(i => {
    const s = new Date(2024, 0, 1 + i).toLocaleDateString(locale, { weekday: 'long' })
    return s.charAt(0).toLocaleUpperCase(locale) + s.slice(1)
  })
}

function defaultWeeklyHours(): WeeklyHours[] {
  return Array.from({ length: 7 }, (_, i) => ({
    day_of_week: i,
    open_time: i < 5 ? '08:00' : i === 5 ? '09:00' : null,
    close_time: i < 5 ? '20:00' : i === 5 ? '21:00' : null,
  }))
}

function initials(name: string): string {
  return name.split(' ').filter(Boolean).slice(0, 2).map(w => w[0]?.toUpperCase()).join('')
}

function draftFromProfile(p: CafeProfileData): Draft {
  return {
    cafe_name: p.cafe_name, street: p.street, building_number: p.building_number,
    postal_code: p.postal_code ?? '', city: p.city,
    contact_email: p.contact_email ?? '', contact_email_visible: p.contact_email_visible,
    contact_phone: p.contact_phone ?? '', contact_phone_visible: p.contact_phone_visible,
    description: p.description ?? '', description_visible: p.description_visible,
    latitude: p.latitude ?? null, longitude: p.longitude ?? null,
    location_visible: p.location_visible, location_show_map: p.location_show_map,
    location_show_gmaps_link: p.location_show_gmaps_link,
    gallery_visible: p.gallery_visible,
    weekly_hours: p.weekly_hours.length === 7
      ? [...p.weekly_hours].sort((a, b) => a.day_of_week - b.day_of_week)
          .map(h => ({ day_of_week: h.day_of_week, open_time: h.open_time, close_time: h.close_time }))
      : defaultWeeklyHours(),
    social_links: p.social_links.map(s => ({
      _uid: uid(), id: s.id, platform: s.platform, url: s.url, label: s.label ?? '', visible: s.visible,
    })),
    employees: (p.employees ?? []).map(e => ({
      _uid: uid(), id: e.id, full_name: e.full_name, role: e.role, bio: e.bio ?? '',
      visible: e.visible, email: e.email ?? '',
    })),
    badges: (p.badges ?? []).map(b => ({ key: b.key, featured: b.featured })),
  }
}

const employeeHasContent = (e: EmployeeDraft) => !!(e.full_name.trim() || e.role.trim() || e.bio.trim() || e.email.trim())
const employeeComplete = (e: EmployeeDraft) => !!(e.full_name.trim() && e.role.trim())

/** Dokładnie to, co trafia do PUT /profile (bez danych właściciela). */
function normalize(d: Draft) {
  const n = normalizeSpaces
  return {
    cafe_name: n(d.cafe_name), city: n(d.city), street: n(d.street), building_number: n(d.building_number),
    postal_code: n(d.postal_code) || null,
    contact_email: d.contact_email.trim() || null, contact_email_visible: d.contact_email_visible,
    contact_phone: d.contact_phone.trim() || null, contact_phone_visible: d.contact_phone_visible,
    description: d.description.trim() || null, description_visible: d.description_visible,
    latitude: d.latitude, longitude: d.longitude,
    location_visible: d.location_visible, location_show_map: d.location_show_map,
    location_show_gmaps_link: d.location_show_gmaps_link,
    gallery_visible: d.gallery_visible,
    weekly_hours: d.weekly_hours,
    social_links: d.social_links.filter(s => s.url.trim()).map((s, i) => ({
      platform: s.platform, url: normalizeSocialUrl(s.url), label: s.label.trim() || null, visible: s.visible, position: i,
    })),
    employees: d.employees.filter(employeeComplete).map((e, i) => ({
      id: e.id, full_name: e.full_name.trim(), role: e.role.trim(), bio: e.bio.trim() || null,
      visible: e.visible, position: i, email: e.email.trim() || null,
    })),
    badges: d.badges.map((b, i) => ({ key: b.key, featured: b.featured, position: i })),
  }
}

/** Do wykrywania niezapisanych zmian — puste, nowo dodane wiersze nie liczą się jako zmiana. */
const snapshot = (d: Draft) => JSON.stringify([
  normalize(d),
  d.employees.filter(e => employeeHasContent(e) && !employeeComplete(e)).map(e => [e.full_name, e.role, e.bio, e.email]),
])

function validate(d: Draft): Errors {
  const e: Errors = {}
  const n = normalizeSpaces
  if (!isValidCafeName(n(d.cafe_name))) e.cafe_name = 'register.err.cafeName'
  if (!isValidStreet(n(d.street))) e.street = 'register.err.streetInvalid'
  if (!isValidBuildingNumber(n(d.building_number))) e.building_number = 'register.err.numberInvalid'
  const pc = n(d.postal_code)
  if (pc && !isValidPostalCode(pc)) e.postal_code = 'register.err.postalInvalid'
  if (!isValidCity(n(d.city))) e.city = 'register.err.cityInvalid'
  if (d.contact_email.trim() && !isValidEmail(d.contact_email.trim())) e.contact_email = 'register.err.email'
  d.weekly_hours.forEach(h => {
    if ((h.open_time !== null || h.close_time !== null) && (!h.open_time || !h.close_time)) e[`hours.${h.day_of_week}`] = 'profile.err.time'
  })
  if (!d.weekly_hours.some(h => h.open_time && h.close_time)) e['hours.weekly'] = 'profile.err.openDay'
  d.social_links.forEach(s => {
    if (s.url.trim() && !isValidSocialUrl(s.url)) e[`social.${s._uid}`] = 'profile.err.url'
  })
  d.employees.forEach(emp => {
    if (!employeeHasContent(emp)) return
    if (!emp.full_name.trim()) e[`employee.${emp._uid}.name`] = 'profile.err.required'
    if (!emp.role.trim()) e[`employee.${emp._uid}.role`] = 'profile.err.required'
    if (emp.email.trim() && !isValidEmail(emp.email.trim())) e[`employee.${emp._uid}.email`] = 'register.err.email'
  })
  return e
}

function cardOfError(key: string): string {
  if (key === 'cafe_name') return 'cafe'
  if (['street', 'building_number', 'postal_code', 'city'].includes(key)) return 'address'
  if (key.startsWith('contact_')) return 'contact'
  if (key === 'description') return 'description'
  if (key.startsWith('hours.')) return 'hours'
  if (key.startsWith('social.')) return 'social'
  if (key.startsWith('employee.')) return 'team'
  return 'cafe'
}

// ═════════════════════════════════════════════════════════════════════════════
// MAŁE KOMPONENTY UI
// ═════════════════════════════════════════════════════════════════════════════

function Toggle({ checked, onChange, disabled = false, label }: {
  checked: boolean; onChange: (v: boolean) => void; disabled?: boolean; label?: string
}) {
  return (
    <button
      type="button" role="switch" aria-checked={checked} aria-label={label}
      disabled={disabled}
      onClick={() => onChange(!checked)}
      style={{
        width: 40, height: 22, borderRadius: 11, border: 'none',
        cursor: disabled ? 'not-allowed' : 'pointer',
        background: checked ? 'var(--espresso)' : 'var(--border)',
        opacity: disabled ? 0.5 : 1,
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

/** Przełącznik z podpisem „Publiczne / Prywatne” — jedna kontrolka zamiast plakietki + suwaka. */
function VisibilityToggle({ checked, onChange, disabled, label }: {
  checked: boolean; onChange: (v: boolean) => void; disabled?: boolean; label: string
}) {
  const { t } = useI18n()
  return (
    <span className="pf-vis">
      <span className={`pf-vis__text${checked ? ' pf-vis__text--on' : ''}`}>
        {checked ? t('profile.vis.public') : t('profile.vis.private')}
      </span>
      <Toggle checked={checked} onChange={onChange} disabled={disabled} label={`${label}: ${t('profile.vis.public')}`} />
    </span>
  )
}

function VisibilityPill({ visible, always = false }: { visible: boolean; always?: boolean }) {
  const { t } = useI18n()
  if (always) return <span className="pf-badge pf-badge--public">{t('profile.vis.always')}</span>
  return <span className={`pf-badge ${visible ? 'pf-badge--public' : 'pf-badge--private'}`}>{visible ? t('profile.vis.public') : t('profile.vis.private')}</span>
}

function Field({ id, label, tip, seo, error, hint, right, children }: {
  id: string; label: string; tip?: string; seo?: boolean; error?: string; hint?: string
  right?: ReactNode; children: ReactNode
}) {
  const { t } = useI18n()
  return (
    <div className="field">
      <div className="pf-label-row">
        <label className="field__label" htmlFor={id}>{label}</label>
        {tip && <InfoTooltip text={tip} seo={seo} />}
        {right && <span className="pf-label-row__right">{right}</span>}
      </div>
      {children}
      {error
        ? <span className="field__error" id={`${id}-err`} role="alert">{t(error)}</span>
        : hint && <span className="field__hint">{hint}</span>}
    </div>
  )
}

function SectionCard({
  id, icon: Icon, title, tip, seo, badge, hasError, wide, collapsible, open, onToggle, children,
}: {
  id: string; icon: LucideIcon; title: string; tip?: string; seo?: boolean
  badge?: ReactNode; hasError?: boolean; wide?: boolean
  collapsible: boolean; open: boolean; onToggle: () => void; children: ReactNode
}) {
  const { t } = useI18n()
  const expanded = !collapsible || open
  // Treść montujemy przy pierwszym otwarciu (np. mapa nie ładuje się w zwiniętej karcie), potem tylko chowamy.
  const [seen, setSeen] = useState(expanded)
  useEffect(() => { if (expanded) setSeen(true) }, [expanded])

  const head = (
    <>
      <span className="pf-card__icon"><Icon size={18} /></span>
      <span className="pf-card__title">{title}</span>
    </>
  )

  return (
    <section
      id={`pf-${id}`}
      className={`pf-card${wide ? ' pf-card--wide' : ''}${hasError ? ' pf-card--error' : ''}${collapsible && !expanded ? ' pf-card--collapsed' : ''}`}
    >
      <div className="pf-card__head">
        {collapsible
          ? <button type="button" className="pf-card__toggle" aria-expanded={expanded} aria-controls={`pf-${id}-body`} onClick={onToggle}>{head}</button>
          : <div className="pf-card__toggle">{head}</div>}
        {tip && <InfoTooltip text={tip} seo={seo} />}
        <span className="pf-card__spacer" onClick={collapsible ? onToggle : undefined} />
        {hasError && <AlertTriangle size={16} className="pf-card__warn" aria-label={t('profile.errors.fix')} />}
        {badge}
        {collapsible && (
          <ChevronDown size={18} className={`pf-card__chev${expanded ? ' pf-card__chev--open' : ''}`} aria-hidden="true" onClick={onToggle} />
        )}
      </div>
      {seen && <div id={`pf-${id}-body`} className="pf-card__body" hidden={!expanded}>{children}</div>}
    </section>
  )
}

function SaveBar({ saving, onSave, onDiscard }: { saving: boolean; onSave: () => void; onDiscard: () => void }) {
  const { t } = useI18n()
  return (
    <div className="pf-savebar" role="region" aria-label={t('profile.unsaved')}>
      <span className="pf-savebar__msg"><span className="pf-savebar__dot" aria-hidden="true" />{t('profile.unsaved')}</span>
      <div className="pf-savebar__actions">
        <button type="button" className="btn btn--outline-dark btn--sm" onClick={onDiscard} disabled={saving}>
          <Undo2 size={15} /> {t('profile.discard')}
        </button>
        <button type="button" className="btn btn--primary btn--sm" onClick={onSave} disabled={saving}>
          <Save size={15} /> {saving ? t('common.saving') : t('profile.saveShort')}
        </button>
      </div>
    </div>
  )
}

// ── Plakietka (chip) ────────────────────────────────────────────────────────

function BadgeChip({
  label, icon: Icon, info, selected, featured, canFeature, onToggle, onToggleFeatured,
}: {
  label: string
  icon: React.ComponentType<{ size?: number; className?: string }>
  info?: string
  selected: boolean; featured: boolean; canFeature: boolean
  onToggle: () => void; onToggleFeatured: () => void
}) {
  const { t } = useI18n()
  return (
    <div className={`pf-chip${featured ? ' pf-chip--featured' : selected ? ' pf-chip--on' : ''}`}>
      <button type="button" className="pf-chip__main" onClick={onToggle} aria-pressed={selected}>
        <Icon size={15} />
        {label}
      </button>
      {info && <InfoTooltip text={info} />}
      {selected && (
        <button
          type="button" className="pf-chip__star" onClick={onToggleFeatured} disabled={!canFeature}
          title={featured ? t('profile.badges.unfeature') : t('profile.badges.feature')}
          aria-label={featured ? t('profile.badges.unfeature') : t('profile.badges.feature')}
          aria-pressed={featured}
        >
          <Star size={14} fill={featured ? 'currentColor' : 'none'} />
        </button>
      )}
    </div>
  )
}

// ═════════════════════════════════════════════════════════════════════════════
// GŁÓWNY KOMPONENT
// ═════════════════════════════════════════════════════════════════════════════

export default function ProfileTab({ token }: { token: string }) {
  const { t, tApi, locale } = useI18n()
  const toast = useToast()
  const { timeZone } = useCafeSettings()
  const isMobile = useMediaQuery('(max-width: 820px)')
  const minExceptionDate = todayInTz(timeZone)
  const maxExceptionDate = addDays(minExceptionDate, MAX_EXCEPTION_DAYS_AHEAD)
  const dayNames = useMemo(() => weekdayNames(locale), [locale])

  const rootRef = useRef<HTMLDivElement>(null)
  const regionRef = useRef<RegionHandle>(null)

  const [profile, setProfile] = useState<CafeProfileData | null>(null)
  const [saved, setSaved] = useState<Draft | null>(null)
  const [draft, setDraft] = useState<Draft | null>(null)
  const [errors, setErrors] = useState<Errors>({})
  const [loading, setLoading] = useState(true)
  const [saving, setSaving] = useState(false)
  const [regionDirty, setRegionDirty] = useState(false)
  const [loadError, setLoadError] = useState<{ key: string; params?: Record<string, string | number> } | null>(null)
  const [openMap, setOpenMap] = useState<Record<string, boolean>>({ cafe: true })

  // Elementy zapisywane od razu (osobne endpointy) — poza szkicem
  const [logoUrl, setLogoUrl] = useState<string | null>(null)
  const [logoUploading, setLogoUploading] = useState(false)
  const [logoError, setLogoError] = useState<string | null>(null)
  const [logoCropFile, setLogoCropFile] = useState<File | null>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)
  const [exceptions, setExceptions] = useState<HourException[]>([])
  const [exceptionsLoading, setExceptionsLoading] = useState(false)
  const [galleryImages, setGalleryImages] = useState<GalleryImage[]>([])
  const [galleryUploading, setGalleryUploading] = useState(false)
  const [galleryError, setGalleryError] = useState<string | null>(null)
  const galleryFileInputRef = useRef<HTMLInputElement>(null)
  const [inviteBusy, setInviteBusy] = useState<string | null>(null)

  const auth = { Authorization: `Bearer ${token}` }

  // ── Niezapisane zmiany ───────────────────────────────────────────────────

  const profileDirty = useMemo(
    () => !!draft && !!saved && snapshot(draft) !== snapshot(saved),
    [draft, saved],
  )
  const dirty = profileDirty || regionDirty
  useUnsavedChanges(dirty)

  // ── Pobieranie ───────────────────────────────────────────────────────────

  const applyServer = useCallback((data: CafeProfileData) => {
    const d = draftFromProfile(data)
    setProfile(data)
    setSaved(d)
    setDraft(d)
    setErrors({})
    setLogoUrl(data.logo_url)
    setExceptions(data.hour_exceptions)
    setGalleryImages(data.gallery_images ?? [])
  }, [])

  const fetchProfile = useCallback(async () => {
    setLoading(true)
    setLoadError(null)
    try {
      const res = await fetch(`${API_URL}/profile`, { headers: { Authorization: `Bearer ${token}` } })
      if (res.ok) applyServer(await res.json())
      else setLoadError({ key: 'profile.err.load', params: { status: res.status } })
    } catch {
      setLoadError({ key: 'profile.err.network' })
    } finally { setLoading(false) }
  }, [token, applyServer])

  useEffect(() => { void fetchProfile() }, [fetchProfile])

  // ── Edycja szkicu ────────────────────────────────────────────────────────

  const clearErrors = (match: (k: string) => boolean) =>
    setErrors(prev => {
      if (!Object.keys(prev).some(match)) return prev
      return Object.fromEntries(Object.entries(prev).filter(([k]) => !match(k)))
    })

  const set = <K extends keyof Draft>(key: K, value: Draft[K]) => {
    setDraft(p => (p ? { ...p, [key]: value } : p))
    clearErrors(k => k === key)
  }

  const setPublicText = (
    key: 'contact_email' | 'contact_phone' | 'description',
    visibleKey: 'contact_email_visible' | 'contact_phone_visible' | 'description_visible',
    value: string,
  ) => {
    setDraft(p => p && ({
      ...p,
      [key]: value,
      [visibleKey]: !value.trim() ? false : !p[key].trim() ? true : p[visibleKey],
    }))
    clearErrors(k => k === key)
  }

  const updateHours = (day: number, patch: Partial<WeeklyHours>) => {
    setDraft(p => p && ({ ...p, weekly_hours: p.weekly_hours.map(h => h.day_of_week === day ? { ...h, ...patch } : h) }))
    clearErrors(k => k === `hours.${day}` || k === 'hours.weekly')
  }
  const toggleDay = (day: number, open: boolean) =>
    updateHours(day, { open_time: open ? '08:00' : null, close_time: open ? '20:00' : null })

  const addSocial = () => setDraft(p => p && ({
    ...p, social_links: [...p.social_links, { _uid: uid(), platform: 'instagram', url: '', label: '', visible: true }],
  }))
  const updateSocial = (id: string, patch: Partial<SocialDraft>) => {
    setDraft(p => p && ({ ...p, social_links: p.social_links.map(s => s._uid === id ? { ...s, ...patch } : s) }))
    clearErrors(k => k === `social.${id}`)
  }
  const removeSocial = (id: string) => {
    setDraft(p => p && ({ ...p, social_links: p.social_links.filter(s => s._uid !== id) }))
    clearErrors(k => k === `social.${id}`)
  }

  const addEmployee = () => setDraft(p => p && ({
    ...p, employees: [...p.employees, { _uid: uid(), full_name: '', role: '', bio: '', visible: true, email: '' }],
  }))
  const updateEmployee = (id: string, patch: Partial<EmployeeDraft>) => {
    setDraft(p => p && ({ ...p, employees: p.employees.map(e => e._uid === id ? { ...e, ...patch } : e) }))
    clearErrors(k => k.startsWith(`employee.${id}.`))
  }
  const removeEmployee = (id: string) => {
    setDraft(p => p && ({ ...p, employees: p.employees.filter(e => e._uid !== id) }))
    clearErrors(k => k.startsWith(`employee.${id}.`))
  }

  const toggleBadge = (key: string) => setDraft(p => p && ({
    ...p,
    badges: p.badges.some(b => b.key === key) ? p.badges.filter(b => b.key !== key) : [...p.badges, { key, featured: false }],
  }))
  const toggleBadgeFeatured = (key: string) => setDraft(p => {
    if (!p) return p
    const cur = p.badges.find(b => b.key === key)
    if (!cur) return p
    if (!cur.featured && p.badges.filter(b => b.featured).length >= MAX_FEATURED_BADGES) return p
    return { ...p, badges: p.badges.map(b => b.key === key ? { ...b, featured: !b.featured } : b) }
  })

  const handlePositionChange = (lat: number, lng: number) => {
    if (Number.isNaN(lat) || Number.isNaN(lng)) {
      setDraft(p => p && ({ ...p, latitude: null, longitude: null, location_visible: false }))
      return
    }
    setDraft(p => p && ({ ...p, latitude: lat, longitude: lng }))
  }

  // ── Zapis ────────────────────────────────────────────────────────────────

  const showErrors = (errs: Errors) => {
    setErrors(errs)
    const cards = new Set(Object.keys(errs).map(cardOfError))
    setOpenMap(m => ({ ...m, ...Object.fromEntries([...cards].map(c => [c, true])) }))
    window.setTimeout(() => {
      const el = rootRef.current?.querySelector<HTMLElement>('[aria-invalid="true"]')
      el?.scrollIntoView({ block: 'center', behavior: 'smooth' })
      el?.focus({ preventScroll: true })
    }, 80)
  }

  const handleSave = async (): Promise<boolean> => {
    if (!profile || !draft || !saved || saving) return false
    setSaving(true)
    try {
      if (profileDirty) {
        const errs = validate(draft)
        if (Object.keys(errs).length) {
          showErrors(errs)
          toast.error(t('profile.errors.fix'))
          return false
        }
        const res = await fetch(`${API_URL}/profile`, {
          method: 'PUT',
          headers: { 'Content-Type': 'application/json', ...auth },
          body: JSON.stringify({ owner_name: profile.owner_name, phone: profile.phone, ...normalize(draft) }),
        })
        if (!res.ok) {
          const e = await res.json().catch(() => null)
          const detail = e?.detail
          const fields: Errors = {}
          const general: string[] = []
          if (Array.isArray(detail)) {
            for (const raw of detail as { loc?: unknown[]; msg?: string }[]) {
              const field = String(raw.loc?.[raw.loc.length - 1] ?? '')
              const msg = tApi((raw.msg ?? '').replace(/^Value error, /, ''), 'profile.err.save')
              if (SERVER_FIELDS.includes(field)) fields[field] = msg
              else general.push(msg)
            }
          } else {
            const msg = tApi(detail, 'profile.err.save')
            if (typeof detail === 'string' && detail.startsWith('Nazwę lub miasto')) {
              fields[normalizeSpaces(draft.cafe_name) !== normalizeSpaces(saved.cafe_name) ? 'cafe_name' : 'city'] = msg
            } else general.push(msg)
          }
          if (Object.keys(fields).length) showErrors(fields)
          if (general.length || !Object.keys(fields).length) toast.error(general.join(' ') || t('profile.err.save'))
          return false
        }
        applyServer(await res.json())
        toast.success(t('profile.saved'))
        window.dispatchEvent(new Event('caffenacci:profile-saved'))
      }
      if (regionDirty) {
        const ok = (await regionRef.current?.save()) ?? true
        if (!ok) return false
      }
      return true
    } catch {
      toast.error(t('common.genericError'))
      return false
    } finally { setSaving(false) }
  }

  const saveRef = useRef(handleSave)
  saveRef.current = handleSave

  // Ctrl/Cmd + S
  useEffect(() => {
    if (!dirty) return
    const onKey = (e: KeyboardEvent) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's') { e.preventDefault(); void saveRef.current() }
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [dirty])

  const handleDiscard = () => {
    if (saved) setDraft(saved)
    setErrors({})
    regionRef.current?.discard()
    toast.success(t('profile.discarded'))
  }

  // ── Logo ─────────────────────────────────────────────────────────────────

  const handleLogoSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (fileInputRef.current) fileInputRef.current.value = ''
    if (!file) return
    setLogoError(null)
    if (!['image/png', 'image/jpeg', 'image/webp'].includes(file.type)) {
      setLogoError(tApi('Dozwolone formaty: PNG, JPEG, WEBP.'))
      return
    }
    setLogoCropFile(file)
  }

  const uploadCroppedLogo = async (blob: Blob) => {
    setLogoError(null)
    setLogoUploading(true)
    try {
      const fd = new FormData()
      fd.append('file', new File([blob], 'logo.png', { type: 'image/png' }))
      const res = await fetch(`${API_URL}/profile/logo`, { method: 'POST', headers: auth, body: fd })
      if (!res.ok) {
        const err = await res.json().catch(() => null)
        throw new Error(tApi(err?.detail, 'profile.err.logoUpload'))
      }
      const data: CafeProfileData = await res.json()
      setLogoUrl(data.logo_url)
      setProfile(data)
      toast.success(t('profile.logo.saved'))
      setLogoCropFile(null)
    } catch (err: unknown) {
      setLogoError(err instanceof Error ? err.message : t('common.genericError'))
      setLogoCropFile(null)
    } finally { setLogoUploading(false) }
  }

  const handleLogoDelete = async () => {
    if (!confirm(t('profile.logo.confirmDelete'))) return
    try {
      const res = await fetch(`${API_URL}/profile/logo`, { method: 'DELETE', headers: auth })
      if (res.ok) {
        const data: CafeProfileData = await res.json()
        setLogoUrl(null)
        setProfile(data)
        toast.success(t('profile.logo.removed'))
      }
    } catch { toast.error(t('common.genericError')) }
  }

  // ── Galeria (zapisywana od razu) ────────────────────────────────────────

  /** Serwer może sam wyłączyć widoczność galerii (np. po usunięciu ostatniego zdjęcia). */
  const syncGalleryVisible = (v: boolean) => {
    setSaved(s => s && ({ ...s, gallery_visible: v }))
    setDraft(d => d && ({ ...d, gallery_visible: v }))
  }

  const handleGallerySelect = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files
    if (!files || files.length === 0) return
    setGalleryError(null)
    setGalleryUploading(true)
    const slotsLeft = MAX_GALLERY_IMAGES - galleryImages.length
    const selected = Array.from(files)
    const toUpload = selected.slice(0, Math.max(slotsLeft, 0))
    if (toUpload.length < selected.length) setGalleryError(t('profile.gallery.errTooMany', { max: MAX_GALLERY_IMAGES }))
    try {
      for (const file of toUpload) {
        const fd = new FormData()
        fd.append('file', file)
        const res = await fetch(`${API_URL}/profile/gallery`, { method: 'POST', headers: auth, body: fd })
        if (!res.ok) {
          const err = await res.json().catch(() => null)
          throw new Error(tApi(err?.detail, 'profile.err.galleryUpload'))
        }
        const data: CafeProfileData = await res.json()
        setGalleryImages(data.gallery_images)
        syncGalleryVisible(data.gallery_visible)
        if (galleryImages.length === 0) {
          setDraft(d => d && ({ ...d, gallery_visible: true }))
        }
        setProfile(data)
      }
      if (toUpload.length) toast.success(t('profile.gallery.added'))
    } catch (err: unknown) {
      setGalleryError(err instanceof Error ? err.message : t('common.genericError'))
    } finally {
      setGalleryUploading(false)
      if (galleryFileInputRef.current) galleryFileInputRef.current.value = ''
    }
  }

  const handleGalleryDelete = async (imageId: string) => {
    if (!confirm(t('profile.gallery.confirmDelete'))) return
    setGalleryError(null)
    try {
      const res = await fetch(`${API_URL}/profile/gallery/${imageId}`, { method: 'DELETE', headers: auth })
      if (!res.ok) {
        const err = await res.json().catch(() => null)
        throw new Error(tApi(err?.detail, 'profile.err.galleryDelete'))
      }
      const data: CafeProfileData = await res.json()
      setGalleryImages(data.gallery_images)
      syncGalleryVisible(data.gallery_visible)
      setProfile(data)
      toast.success(t('profile.gallery.removed'))
    } catch (err: unknown) {
      setGalleryError(err instanceof Error ? err.message : t('profile.err.galleryDelete'))
    }
  }

  // ── Wyjątki godzin (zapisywane od razu) ─────────────────────────────────

  const saveException = async (exc: HourException) => {
    setExceptionsLoading(true)
    try {
      const res = await fetch(`${API_URL}/profile/hour-exceptions/${exc.date}`, {
        method: 'PUT', headers: { 'Content-Type': 'application/json', ...auth }, body: JSON.stringify(exc),
      })
      if (!res.ok) {
        const e = await res.json().catch(() => null)
        throw new Error(tApi(e?.detail, 'profile.err.exceptionSave'))
      }
      const savedExc: HourException = await res.json()
      setExceptions(prev => prev.some(x => x.date === savedExc.date)
        ? prev.map(x => x.date === savedExc.date ? savedExc : x)
        : [...prev, savedExc])
      toast.success(t('profile.exc.saved'))
    } catch (err: unknown) {
      toast.error(err instanceof Error ? err.message : t('profile.err.exceptionSave'))
    } finally { setExceptionsLoading(false) }
  }

  const deleteException = async (date: string) => {
    setExceptionsLoading(true)
    try {
      await fetch(`${API_URL}/profile/hour-exceptions/${date}`, { method: 'DELETE', headers: auth })
      setExceptions(prev => prev.filter(x => x.date !== date))
      toast.success(t('profile.exc.removed'))
    } catch { toast.error(t('common.genericError')) }
    finally { setExceptionsLoading(false) }
  }

  // ── Zaproszenia pracowników ─────────────────────────────────────────────

  const savedEmployee = (id?: string) => (id ? profile?.employees.find(e => e.id === id) : undefined)

  const handleInvite = async (emp: EmployeeDraft) => {
    const stored = savedEmployee(emp.id)
    if (!emp.id || !stored) { toast.error(t('profile.team.errSaveFirst')); return }
    if (!emp.email.trim()) { toast.error(t('profile.team.errEmail')); return }
    if ((stored.email ?? '') !== emp.email.trim()) { toast.error(t('profile.team.errSaveFirst')); return }
    setInviteBusy(emp.id)
    try {
      const res = await fetch(`${API_URL}/employee-auth/employees/${emp.id}/invite`, { method: 'POST', headers: auth })
      if (!res.ok) {
        const e = await res.json().catch(() => null)
        throw new Error(tApi(e?.detail, 'profile.err.invite'))
      }
      toast.success(t('profile.team.inviteSent'))
    } catch (err: unknown) {
      toast.error(err instanceof Error ? err.message : t('common.genericError'))
    } finally { setInviteBusy(null) }
  }

  const handleRevoke = async (emp: EmployeeDraft) => {
    if (!emp.id) return
    if (!confirm(t('profile.team.confirmRevoke', { name: emp.full_name }))) return
    setInviteBusy(emp.id)
    try {
      const res = await fetch(`${API_URL}/employee-auth/employees/${emp.id}/access`, { method: 'DELETE', headers: auth })
      if (!res.ok) throw new Error()
      setProfile(p => p && ({ ...p, employees: p.employees.map(e => e.id === emp.id ? { ...e, access_enabled: false, invited_at: null } : e) }))
      toast.success(t('profile.team.revoked'))
    } catch { toast.error(t('common.genericError')) }
    finally { setInviteBusy(null) }
  }

  // ── Render ───────────────────────────────────────────────────────────────

  if (loading) {
    return (
      <div className="loading-state">
        <div className="loading-spinner" />
        <p>{t('profile.loading')}</p>
      </div>
    )
  }

  if (!profile || !draft) {
    return (
      <div className="form-error" role="alert">
        {loadError ? t(loadError.key, loadError.params) : t('common.genericError')}{' '}
        <button type="button" className="link-btn" onClick={fetchProfile}>{t('profile.retry')}</button>
      </div>
    )
  }

  const err = (k: string) => errors[k]
  const invalid = (k: string) => (errors[k] ? { 'aria-invalid': true as const, 'aria-describedby': undefined } : {})
  const inputCls = (k: string) => `field__input${errors[k] ? ' field__input--error' : ''}`

  const cardsWithErrors = new Set(Object.keys(errors).map(cardOfError))
  const card = (id: string) => ({
    id,
    collapsible: isMobile,
    open: !!openMap[id],
    onToggle: () => setOpenMap(m => ({ ...m, [id]: !m[id] })),
    hasError: cardsWithErrors.has(id),
  })

  const featuredCount = draft.badges.filter(b => b.featured).length
  const hasPin = draft.latitude !== null && draft.longitude !== null
  const platformPlaceholder = (p: string) => PLATFORM_OPTIONS.find(o => o.value === p)?.placeholder ?? 'https://…'

  return (
    <div className="pf-root" ref={rootRef}>

      <header className="pf-head">
        <div>
          <div className="page-header__eyebrow" style={{ marginBottom: '0.25rem' }}>{t('common.management')}</div>
          <h2 className="pf-title">{t('profile.title')}</h2>
        </div>
        {!profile.profile_complete && (
          <span className="pf-badge pf-badge--warn" style={{ display: 'inline-flex', alignItems: 'center', gap: '0.375rem' }}>
            <AlertTriangle size={14} />
            {t('profile.incomplete')}
          </span>
        )}
      </header>

      <div className="pf-grid">

        {/* ── Nazwa ───────────────────────────────────────────────────────── */}
        <SectionCard {...card('cafe')} icon={Store} title={t('profile.cafe.title')} badge={<VisibilityPill visible always />}>
          <Field id="pf-cafe-name" label={t('profile.cafe.name')} tip={t('profile.tip.cafeName')} seo
            error={err('cafe_name')}
            hint={profile.rename_locked_until
              ? t('profile.cafe.locked', { date: new Date(profile.rename_locked_until + 'Z').toLocaleString(locale) })
              : undefined}>
            <input id="pf-cafe-name" className={inputCls('cafe_name')} {...invalid('cafe_name')}
              value={draft.cafe_name} maxLength={150} autoComplete="organization"
              onChange={e => set('cafe_name', e.target.value)} />
          </Field>
          <Field id="pf-cafe-id" label={t('profile.cafe.id')} tip={t('profile.cafe.idNote')}>
            <input id="pf-cafe-id" className="field__input info-row__value--mono" value={profile.cafe_id} disabled style={{ opacity: 0.6 }} />
          </Field>
        </SectionCard>

        {/* ── Adres ───────────────────────────────────────────────────────── */}
        <SectionCard {...card('address')} icon={MapPin} title={t('profile.address.title')} badge={<VisibilityPill visible always />}>
          <div className="pf-two pf-two--street">
            <Field id="pf-street" label={t('profile.address.street')} tip={t('profile.tip.address')} seo error={err('street')}>
              <input id="pf-street" className={inputCls('street')} {...invalid('street')}
                value={draft.street} maxLength={150} autoComplete="address-line1"
                onChange={e => set('street', e.target.value)} />
            </Field>
            <Field id="pf-number" label={t('profile.address.number')} error={err('building_number')}>
              <input id="pf-number" className={inputCls('building_number')} {...invalid('building_number')}
                value={draft.building_number} maxLength={20}
                onChange={e => set('building_number', e.target.value)} />
            </Field>
          </div>
          <div className="pf-two pf-two--postal">
            <Field id="pf-postal" label={t('profile.address.postalCode')} error={err('postal_code')}>
              <input id="pf-postal" className={inputCls('postal_code')} {...invalid('postal_code')}
                value={draft.postal_code} maxLength={20} autoComplete="postal-code"
                onChange={e => set('postal_code', e.target.value)} />
            </Field>
            <Field id="pf-city" label={t('profile.address.city')} tip={t('profile.tip.city')} seo error={err('city')}>
              <input id="pf-city" className={inputCls('city')} {...invalid('city')}
                value={draft.city} maxLength={100} autoComplete="address-level2"
                onChange={e => set('city', e.target.value)} />
            </Field>
          </div>
          <Field id="pf-country" label={t('profile.address.country')} tip={t('profile.address.countryLocked')}>
            <input id="pf-country" className="field__input" value={profile.country} disabled style={{ opacity: 0.6 }} translate="no" />
          </Field>
        </SectionCard>

        {/* ── Kontakt ─────────────────────────────────────────────────────── */}
        <SectionCard {...card('contact')} icon={Mail} title={t('profile.contact.title')}>
          <Field id="pf-contact-email" label={t('profile.contact.email')} tip={t('profile.tip.contact')} seo
            error={err('contact_email')}
            right={<VisibilityToggle checked={draft.contact_email_visible} label={t('profile.contact.email')}
              disabled={!draft.contact_email.trim()} onChange={v => set('contact_email_visible', v)} />}>
            <input id="pf-contact-email" type="email" className={inputCls('contact_email')} {...invalid('contact_email')}
              value={draft.contact_email} placeholder={t('profile.contact.emailPlaceholder')} autoComplete="off"
              onChange={e => setPublicText('contact_email', 'contact_email_visible', e.target.value)} />
          </Field>
          <Field id="pf-contact-phone" label={t('profile.contact.phone')} error={err('contact_phone')}
            right={<VisibilityToggle checked={draft.contact_phone_visible} label={t('profile.contact.phone')}
              disabled={!draft.contact_phone.trim()} onChange={v => set('contact_phone_visible', v)} />}>
            <input id="pf-contact-phone" type="tel" className={inputCls('contact_phone')} {...invalid('contact_phone')}
              value={draft.contact_phone} placeholder="+48 123 456 789" autoComplete="off"
              onChange={e => setPublicText('contact_phone', 'contact_phone_visible', e.target.value)} />
          </Field>
        </SectionCard>

        {/* ── Opis ────────────────────────────────────────────────────────── */}
        <SectionCard {...card('description')} icon={FileText} title={t('profile.desc.title')}
          badge={<VisibilityPill visible={draft.description_visible} />}>
          <Field id="pf-desc" label={t('profile.desc.label')} tip={t('profile.tip.description')} seo error={err('description')}
            right={<VisibilityToggle checked={draft.description_visible} label={t('profile.desc.label')}
              disabled={!draft.description.trim()} onChange={v => set('description_visible', v)} />}>
            <textarea id="pf-desc" className={inputCls('description')} {...invalid('description')}
              style={{ resize: 'vertical', minHeight: 110, lineHeight: 1.5 }}
              value={draft.description} maxLength={2000} placeholder={t('profile.desc.placeholder')}
              onChange={e => setPublicText('description', 'description_visible', e.target.value)} />
            <span className="pf-counter">{draft.description.length}/2000</span>
          </Field>
        </SectionCard>

        {/* ── Logo ────────────────────────────────────────────────────────── */}
        <SectionCard {...card('logo')} icon={ImageIcon} title={t('profile.logo.title')} tip={t('profile.tip.logo')}
          badge={<VisibilityPill visible always />}>
          <div className="pf-logo">
            <div className="pf-logo-circle">
              {logoUrl ? <img src={thumbUrl(logoUrl, 256)} alt={t('profile.logo.alt')} />
                : <Coffee size={30} style={{ color: 'var(--text-muted)', opacity: 0.4 }} />}
            </div>
            <div className="pf-logo__actions">
              <div style={{ display: 'flex', gap: '0.5rem' }}>
                <button type="button" className="btn btn--outline-dark btn--sm" style={{ width: 'auto' }}
                  onClick={() => fileInputRef.current?.click()} disabled={logoUploading}>
                  {logoUploading ? t('profile.logo.uploading') : logoUrl ? t('profile.logo.change') : t('profile.logo.upload')}
                </button>
                {logoUrl && (
                  <button type="button" className="me-remove-btn me-remove-item" onClick={handleLogoDelete}
                    title={t('profile.logo.remove')} aria-label={t('profile.logo.remove')}><X size={13} /></button>
                )}
              </div>
              <span className="field__hint">{t('profile.logo.hint')}</span>
              {!logoUrl && <span className="field__error">{t('profile.logo.required')}</span>}
              {logoError && <span className="field__error" role="alert">{logoError}</span>}
            </div>
          </div>
          <input ref={fileInputRef} type="file" accept="image/png,image/jpeg,image/webp" style={{ display: 'none' }} onChange={handleLogoSelect} />
        </SectionCard>

        {/* ── Social media ────────────────────────────────────────────────── */}
        <SectionCard {...card('social')} icon={Share2} title={t('profile.social.title')} tip={t('profile.tip.social')} seo>
          {draft.social_links.length === 0 && <p className="pf-empty">{t('profile.social.none')}</p>}
          {draft.social_links.map(s => {
            const k = `social.${s._uid}`
            return (
              <div key={s._uid} className="pf-row">
                <div className="pf-row__top">
                  <select className="field__input pf-select" value={s.platform} aria-label={t('profile.social.platform')}
                    onChange={e => updateSocial(s._uid, { platform: e.target.value })}>
                    {PLATFORM_OPTIONS.map(p => <option key={p.value} value={p.value}>{p.label ?? t('profile.platform.other')}</option>)}
                  </select>
                  <VisibilityToggle checked={s.visible} label={t('profile.social.link')} onChange={v => updateSocial(s._uid, { visible: v })} />
                  <button type="button" className="me-remove-btn me-remove-item" onClick={() => removeSocial(s._uid)}
                    title={t('profile.remove')} aria-label={t('profile.remove')}><X size={13} /></button>
                </div>
                <Field id={`pf-${k}`} label={t('profile.social.link')} error={err(k)}>
                  <input id={`pf-${k}`} type="text" inputMode="url" className={inputCls(k)} {...invalid(k)} value={s.url}
                    placeholder={platformPlaceholder(s.platform)} onChange={e => updateSocial(s._uid, { url: e.target.value })} />
                </Field>
                {s.platform === 'other' && (
                  <Field id={`pf-${k}-label`} label={t('profile.social.label')}>
                    <input id={`pf-${k}-label`} className="field__input" value={s.label}
                      placeholder={t('profile.social.labelPlaceholder')} onChange={e => updateSocial(s._uid, { label: e.target.value })} />
                  </Field>
                )}
              </div>
            )
          })}
          <button type="button" className="me-add-item-btn" onClick={addSocial}><Plus size={14} /> {t('profile.social.add')}</button>
        </SectionCard>

        {/* ── Region i waluta ─────────────────────────────────────────────── */}
        <SectionCard {...card('region')} wide icon={Globe} title={t('profile.region.title')} tip={t('profile.region.intro')}>
          <RegionCard ref={regionRef} token={token} onDirtyChange={setRegionDirty} />
        </SectionCard>

        {/* ── Godziny otwarcia ────────────────────────────────────────────── */}
        <SectionCard {...card('hours')} wide icon={Clock} title={t('profile.hours.title')} tip={t('profile.tip.hours')} seo
          badge={<VisibilityPill visible always />}>
          <div className="pf-subtitle">{t('profile.hours.weekly')}</div>
          {errors['hours.weekly'] && <span className="field__error" role="alert">{t(errors['hours.weekly'])}</span>}
          <div className="pf-hours">
            {draft.weekly_hours.map(h => {
              const isOpen = h.open_time !== null
              const k = `hours.${h.day_of_week}`
              return (
                <div key={h.day_of_week} className={`pf-hours__row${isOpen ? '' : ' pf-hours__row--closed'}`}>
                  <span className="pf-hours__day">{dayNames[h.day_of_week]}</span>
                  <Toggle checked={isOpen} onChange={v => toggleDay(h.day_of_week, v)} label={dayNames[h.day_of_week]} />
                  {isOpen ? (
                    <span className="pf-hours__times">
                      <input type="time" className={`me-input res-time-input${errors[k] && !h.open_time ? ' field__input--error' : ''}`}
                        aria-label={`${dayNames[h.day_of_week]} – ${t('res.modal.time')}`}
                        aria-invalid={errors[k] && !h.open_time ? true : undefined}
                        value={h.open_time ?? ''} onChange={e => updateHours(h.day_of_week, { open_time: e.target.value })} />
                      <span aria-hidden="true">–</span>
                      <input type="time" className={`me-input res-time-input${errors[k] && !h.close_time ? ' field__input--error' : ''}`}
                        aria-label={`${dayNames[h.day_of_week]} – ${t('res.modal.time')}`}
                        aria-invalid={errors[k] && !h.close_time ? true : undefined}
                        value={h.close_time ?? ''} onChange={e => updateHours(h.day_of_week, { close_time: e.target.value })} />
                    </span>
                  ) : <span className="pf-hours__closed">{t('res.closed')}</span>}
                  {errors[k] && <span className="field__error pf-hours__err" role="alert">{t(errors[k])}</span>}
                </div>
              )
            })}
          </div>

          <div className="pf-divider" />
          <div className="pf-subtitle">
            {t('profile.hours.exceptions', { days: MAX_EXCEPTION_DAYS_AHEAD })}
            <InfoTooltip text={t('profile.hours.exceptionsHint')} />
          </div>
          <ExceptionEditor exceptions={exceptions} maxDate={maxExceptionDate} minDate={minExceptionDate}
            loading={exceptionsLoading} onSave={saveException} onDelete={deleteException} />
        </SectionCard>

        {/* ── Plakietki ───────────────────────────────────────────────────── */}
        <SectionCard {...card('badges')} wide icon={BadgeCheck} title={t('profile.badges.title')}
          tip={t('profile.tip.badges', { max: MAX_FEATURED_BADGES })} seo
          badge={<span className="pf-count"><Star size={13} /> {t('profile.badges.featuredCount', { count: featuredCount, max: MAX_FEATURED_BADGES })}</span>}>
          <div className="pf-chips">
            {BADGE_CATALOG.map(def => {
              const b = draft.badges.find(x => x.key === def.key)
              return (
                <BadgeChip key={def.key} label={t(`badge.${def.key}`)} icon={def.icon}
                  info={def.hasInfo ? t(`badge.${def.key}.info`) : undefined}
                  selected={!!b} featured={!!b?.featured}
                  canFeature={!!b?.featured || featuredCount < MAX_FEATURED_BADGES}
                  onToggle={() => toggleBadge(def.key)} onToggleFeatured={() => toggleBadgeFeatured(def.key)} />
              )
            })}
          </div>
        </SectionCard>

        {/* ── Lokalizacja ─────────────────────────────────────────────────── */}
        <SectionCard {...card('location')} wide icon={MapIcon} title={t('profile.location.title')} tip={t('profile.tip.location')} seo
          badge={<VisibilityPill visible={draft.location_visible} />}>
          <LocationPicker
            latitude={draft.latitude} longitude={draft.longitude} onPositionChange={handlePositionChange}
            locationVisible={draft.location_visible && hasPin} onLocationVisibleChange={v => set('location_visible', v)}
            showMap={draft.location_show_map} onShowMapChange={v => set('location_show_map', v)}
            showGmapsLink={draft.location_show_gmaps_link} onShowGmapsLinkChange={v => set('location_show_gmaps_link', v)}
          />
        </SectionCard>

        {/* ── Galeria ─────────────────────────────────────────────────────── */}
        <SectionCard {...card('gallery')} wide icon={Images} title={t('profile.gallery.title')}
          tip={t('profile.gallery.intro', { max: MAX_GALLERY_IMAGES })}
          badge={<VisibilityPill visible={draft.gallery_visible} />}>
          <div className="pf-gallery-head">
            <span className="field__hint">{t('profile.gallery.counter', { count: galleryImages.length, max: MAX_GALLERY_IMAGES })}</span>
            <VisibilityToggle checked={draft.gallery_visible} label={t('profile.gallery.title')}
              disabled={galleryImages.length === 0} onChange={v => set('gallery_visible', v)} />
          </div>
          {galleryError && <span className="field__error" role="alert">{galleryError}</span>}
          <div className="pf-gallery-grid">
            {galleryImages.map((img, idx) => (
              <div key={img.id} className="pf-gallery-item">
                <img src={thumbUrl(img.url, 480)} alt={t('profile.gallery.alt', { n: idx + 1 })} loading="lazy" decoding="async" />
                <div className="pf-gallery-item__actions">
                  <button type="button" className="pf-gallery-item__btn pf-gallery-item__btn--danger"
                    title={t('profile.gallery.remove')} aria-label={t('profile.gallery.remove')}
                    onClick={() => handleGalleryDelete(img.id)}><X size={14} /></button>
                </div>
              </div>
            ))}
            {galleryImages.length < MAX_GALLERY_IMAGES && (
              <button type="button" className="pf-gallery-add-btn" onClick={() => galleryFileInputRef.current?.click()} disabled={galleryUploading}>
                {galleryUploading ? t('profile.logo.uploading') : t('profile.gallery.add')}
              </button>
            )}
          </div>
          <input ref={galleryFileInputRef} type="file" accept="image/png,image/jpeg,image/webp" multiple
            style={{ display: 'none' }} onChange={handleGallerySelect} />
        </SectionCard>

        {/* ── Zespół ──────────────────────────────────────────────────────── */}
        <SectionCard {...card('team')} wide icon={Users} title={t('profile.team.title')} tip={t('profile.tip.team')}>
          {draft.employees.length === 0 && <p className="pf-empty">{t('profile.team.none')}</p>}
          <div className="pf-team">
            {draft.employees.map(emp => {
              const stored = savedEmployee(emp.id)
              const kn = `employee.${emp._uid}.name`
              const kr = `employee.${emp._uid}.role`
              const ke = `employee.${emp._uid}.email`
              return (
                <article key={emp._uid} className={`pf-emp${emp.visible ? '' : ' pf-emp--hidden'}`}>
                  <header className="pf-emp__head">
                    <span className="pf-emp__avatar" aria-hidden="true">{initials(emp.full_name) || <Users size={16} />}</span>
                    <span className="pf-emp__name" translate="no">{emp.full_name.trim() || t('profile.team.new')}</span>
                    <VisibilityToggle checked={emp.visible} label={emp.full_name || t('profile.team.new')}
                      onChange={v => updateEmployee(emp._uid, { visible: v })} />
                    <button type="button" className="me-remove-btn me-remove-item" onClick={() => removeEmployee(emp._uid)}
                      title={t('profile.remove')} aria-label={t('profile.remove')}><X size={13} /></button>
                  </header>

                  <div className="pf-emp__grid">
                    <Field id={`pf-${kn}`} label={t('profile.owner.name')} error={err(kn)}>
                      <input id={`pf-${kn}`} className={inputCls(kn)} {...invalid(kn)} value={emp.full_name}
                        placeholder={t('register.ownerNamePlaceholder')} onChange={e => updateEmployee(emp._uid, { full_name: e.target.value })} />
                    </Field>
                    <Field id={`pf-${kr}`} label={t('profile.team.role')} error={err(kr)}>
                      <input id={`pf-${kr}`} className={inputCls(kr)} {...invalid(kr)} value={emp.role}
                        placeholder={t('profile.team.rolePlaceholder')} onChange={e => updateEmployee(emp._uid, { role: e.target.value })} />
                    </Field>
                    <div className="pf-emp__wide">
                      <Field id={`pf-${kn}-bio`} label={t('profile.team.bio')}>
                        <input id={`pf-${kn}-bio`} className="field__input" value={emp.bio}
                          placeholder={t('profile.team.bioPlaceholder')} onChange={e => updateEmployee(emp._uid, { bio: e.target.value })} />
                      </Field>
                    </div>
                    <div className="pf-emp__wide">
                      <Field id={`pf-${ke}`} label={t('profile.team.email')} error={err(ke)}>
                        <input id={`pf-${ke}`} type="email" className={inputCls(ke)} {...invalid(ke)} value={emp.email}
                          placeholder="employee@example.com" onChange={e => updateEmployee(emp._uid, { email: e.target.value })} />
                      </Field>
                    </div>
                  </div>

                  <footer className="pf-emp__foot">
                    {stored?.access_enabled
                      ? <span className="pf-badge pf-badge--public">{t('profile.team.hasAccess')}</span>
                      : stored?.invited_at
                        ? <span className="pf-badge pf-badge--warn">{t('profile.team.invited')}</span>
                        : <span className="pf-badge pf-badge--private">{t('profile.team.noInvite')}</span>}
                    <span className="pf-emp__spacer" />
                    <button type="button" className="btn btn--outline-dark btn--sm" style={{ width: 'auto' }}
                      onClick={() => handleInvite(emp)} disabled={inviteBusy === emp.id || !stored}>
                      <Send size={14} /> {stored?.invited_at ? t('profile.team.resend') : t('profile.team.invite')}
                    </button>
                    {(stored?.access_enabled || stored?.invited_at) && (
                      <button type="button" className="btn btn--outline-dark btn--sm"
                        style={{ width: 'auto', color: 'var(--error)' }}
                        onClick={() => handleRevoke(emp)} disabled={inviteBusy === emp.id}>
                        {t('profile.team.revoke')}
                      </button>
                    )}
                  </footer>
                </article>
              )
            })}
          </div>
          <button type="button" className="me-add-item-btn" onClick={addEmployee}><Plus size={14} /> {t('profile.team.add')}</button>
        </SectionCard>
      </div>

      {dirty && <SaveBar saving={saving} onSave={() => void handleSave()} onDiscard={handleDiscard} />}

      {logoCropFile && (
        <LogoCropper file={logoCropFile} busy={logoUploading} onCancel={() => setLogoCropFile(null)} onConfirm={uploadCroppedLogo} />
      )}
    </div>
  )
}

// ═════════════════════════════════════════════════════════════════════════════
// WYJĄTKI GODZIN
// ═════════════════════════════════════════════════════════════════════════════

function ExceptionEditor({ exceptions, maxDate, minDate, loading, onSave, onDelete }: {
  exceptions: HourException[]
  maxDate: string; minDate: string
  loading: boolean
  onSave: (exc: HourException) => void
  onDelete: (date: string) => void
}) {
  const { t, locale } = useI18n()
  const [date, setDate] = useState(minDate)
  const [isClosed, setIsClosed] = useState(false)
  const [openTime, setOpenTime] = useState('09:00')
  const [closeTime, setCloseTime] = useState('21:00')
  useEffect(() => { setDate(d => (d < minDate ? minDate : d)) }, [minDate])

  const formatDate = (ds: string) =>
    new Date(ds + 'T00:00:00').toLocaleDateString(locale, { weekday: 'short', day: 'numeric', month: 'long' })

  return (
    <div className="pf-exc">
      {exceptions.length > 0 && (
        <div className="pf-exc__list">
          {exceptions.slice().sort((a, b) => a.date.localeCompare(b.date)).map(exc => (
            <div key={exc.date} className="pf-exception-row">
              <div style={{ display: 'flex', alignItems: 'center', gap: '0.75rem', flexWrap: 'wrap' }}>
                <span style={{ fontSize: '0.875rem', fontWeight: 600, color: 'var(--text-dark)', textTransform: 'capitalize' }}>{formatDate(exc.date)}</span>
                {exc.is_closed
                  ? <span style={{ fontSize: '0.8125rem', color: 'var(--error)' }}>{t('res.closed')}</span>
                  : <span style={{ fontSize: '0.8125rem', color: 'var(--text-muted)' }}>{exc.open_time}–{exc.close_time}</span>}
              </div>
              <button type="button" className="me-remove-btn me-remove-item" onClick={() => onDelete(exc.date)}
                title={t('profile.exc.remove')} aria-label={t('profile.exc.remove')} disabled={loading}><X size={13} /></button>
            </div>
          ))}
        </div>
      )}

      <div className="pf-exc__add">
        <div className="field" style={{ width: 170 }}>
          <label className="field__label" htmlFor="pf-exc-date">{t('profile.exc.date')}</label>
          <input id="pf-exc-date" type="date" className="me-input" value={date} min={minDate} max={maxDate} onChange={e => setDate(e.target.value)} />
        </div>
        <div className="pf-exc__open">
          <Toggle checked={!isClosed} onChange={v => setIsClosed(!v)} label={t('profile.exc.open')} />
          <span>{isClosed ? t('res.closed') : t('profile.exc.open')}</span>
        </div>
        {!isClosed && (
          <span className="pf-hours__times">
            <input type="time" className="me-input res-time-input" value={openTime} aria-label={t('res.modal.time')} onChange={e => setOpenTime(e.target.value)} />
            <span aria-hidden="true">–</span>
            <input type="time" className="me-input res-time-input" value={closeTime} aria-label={t('res.modal.time')} onChange={e => setCloseTime(e.target.value)} />
          </span>
        )}
        <button type="button" className="btn btn--primary btn--sm" style={{ width: 'auto', marginTop: 0 }} disabled={loading || !date}
          onClick={() => onSave({ date, is_closed: isClosed, open_time: isClosed ? null : openTime, close_time: isClosed ? null : closeTime })}>
          {t('profile.exc.set')}
        </button>
      </div>
    </div>
  )
}
