import { useEffect, useState } from 'react'
import { Coffee, Flag, MapPin, User } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import PhoneField from './PhoneField'
import { buildPhone, detectRegion, parseInternational } from '../utils/phone'
import { isValidOwnerName, normalizeSpaces } from '../utils/validation'
import { buildProfileBody, type ProfileData } from '../utils/profileBody'

export interface MeProfile {
  id?: string
  owner_name?: string
  cafe_name?: string
  email?: string
  phone?: string
  country?: string
  city?: string
  street?: string
  building_number?: string
  postal_code?: string | null
}

interface Props {
  token: string
  profile: MeProfile | null
  cafeName: string
  ownerName: string
  cafeId: string
  loading: boolean
}

const icon = { display: 'inline', marginRight: 4, verticalAlign: -1 } as const

/** Kafelki „Kawiarnia”, „Właściciel” (edytowalny) i „Adres”. */
export default function AccountDetails({ token, profile: p, cafeName, ownerName, cafeId, loading }: Props) {
  const { t, tApi, locale } = useI18n()
  const [name, setName] = useState(ownerName)
  const [country, setCountry] = useState(detectRegion())
  const [national, setNational] = useState('')
  const [errors, setErrors] = useState<{ name?: string; phone?: string }>({})
  const [saving, setSaving] = useState(false)
  const [msg, setMsg] = useState<{ type: 'ok' | 'err'; text: string } | null>(null)

  // Synchronizacja z danymi z serwera (także po zapisie i odświeżeniu /me)
  useEffect(() => {
    if (!p) return
    setName(p.owner_name ?? '')
    const parsed = p.phone ? parseInternational(p.phone) : null
    if (parsed) { setCountry(parsed.country); setNational(parsed.national) }
    else setNational((p.phone ?? '').replace(/\D/g, ''))
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [p?.owner_name, p?.phone])

  if (loading && !p) {
    return (
      <div className="loading-state">
        <div className="loading-spinner" />
        <p>{t('dashboard.loadingProfile')}</p>
      </div>
    )
  }

  const cleanName = normalizeSpaces(name)
  const phoneE164 = buildPhone(country, national)
  const dirty = cleanName !== (p?.owner_name ?? '') || (phoneE164 !== null && phoneE164 !== (p?.phone ?? ''))

  const handleSave = async () => {
    const e: typeof errors = {}
    if (!isValidOwnerName(cleanName)) e.name = 'register.err.ownerName'
    if (!national) e.phone = 'register.err.phone'
    else if (!phoneE164) e.phone = 'register.err.phoneInvalid'
    setErrors(e)
    setMsg(null)
    if (e.name || e.phone) return

    setSaving(true)
    try {
      const auth = { Authorization: `Bearer ${token}` }
      const current = await fetch(`${API_URL}/profile`, { headers: auth })
      if (!current.ok) throw new Error(t('profile.err.save'))
      const data: ProfileData = await current.json()
      const res = await fetch(`${API_URL}/profile`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json', ...auth },
        body: JSON.stringify(buildProfileBody(data, { owner_name: cleanName, phone: phoneE164! })),
      })
      if (!res.ok) {
        const err = await res.json().catch(() => null)
        throw new Error(tApi(err?.detail, 'profile.err.save'))
      }
      setMsg({ type: 'ok', text: t('account.owner.saved') })
      window.dispatchEvent(new Event('caffenacci:profile-saved'))   // odświeża /me, pasek boczny i przegląd
    } catch (err) {
      setMsg({ type: 'err', text: err instanceof Error ? err.message : t('common.genericError') })
    } finally { setSaving(false) }
  }

  return (
    <div className="dashboard-grid">
      <div className="info-card">
        <div className="info-card__header">
          <span className="info-card__icon"><Coffee size={20} /></span>
          <h2 className="info-card__title">{t('dashboard.card.cafe')}</h2>
        </div>
        <div className="info-card__body">
          <div className="info-row">
            <span className="info-row__label">{t('dashboard.label.name')}</span>
            <span className="info-row__value" translate="no">{cafeName}</span>
          </div>
          <div className="info-row">
            <span className="info-row__label">{t('dashboard.label.identifier')}</span>
            <span className="info-row__value info-row__value--mono" translate="no">{cafeId}</span>
          </div>
        </div>
      </div>

      {/* Właściciel — edytowalny (przeniesiony z Profilu) */}
      <div className="info-card">
        <div className="info-card__header">
          <span className="info-card__icon"><User size={20} /></span>
          <h2 className="info-card__title">{t('dashboard.card.owner')}</h2>
        </div>
        <div className="info-card__body">
          <div className="field">
            <label className="field__label" htmlFor="acc-owner-name">{t('profile.owner.name')}</label>
            <input id="acc-owner-name" className={`field__input${errors.name ? ' field__input--error' : ''}`}
              value={name} maxLength={100} autoComplete="name"
              onChange={e => { setName(e.target.value); setErrors(v => ({ ...v, name: undefined })) }} />
            {errors.name && <span className="field__error">{t(errors.name)}</span>}
          </div>

          <div className="field">
            <label className="field__label" htmlFor="acc-owner-email">{t('profile.owner.email')}</label>
            <input id="acc-owner-email" className="field__input" value={p?.email ?? ''} disabled style={{ opacity: 0.6 }} />
          </div>

          <PhoneField
            id="acc-owner-phone"
            label={t('profile.owner.phone')}
            country={country}
            national={national}
            locale={locale}
            labels={{ country: t('register.phone.country'), search: t('register.phone.search'), noResults: t('register.phone.none') }}
            placeholder={t('register.phone.placeholder')}
            error={errors.phone ? t(errors.phone) : undefined}
            onChange={(c, n) => { setCountry(c); setNational(n); setErrors(v => ({ ...v, phone: undefined })) }}
          />

          <p style={{ fontSize: '0.75rem', color: 'var(--text-muted)' }}>{t('profile.owner.private')}</p>

          {msg && <div className={msg.type === 'ok' ? 'form-success' : 'form-error'} role={msg.type === 'ok' ? 'status' : 'alert'}>{msg.text}</div>}

          <div>
            <button type="button" className="btn btn--primary" style={{ width: 'auto', marginTop: 0 }}
              onClick={handleSave} disabled={saving || !dirty}>
              {saving ? t('common.saving') : t('account.owner.save')}
            </button>
          </div>
        </div>
      </div>

      {p?.street && (
        <div className="info-card">
          <div className="info-card__header">
            <span className="info-card__icon"><MapPin size={20} /></span>
            <h2 className="info-card__title">{t('dashboard.card.address')}</h2>
          </div>
          <div className="info-card__body">
            <div className="info-row">
              <span className="info-row__label">{t('dashboard.label.street')}</span>
              <span className="info-row__value" translate="no">{p.street} {p.building_number}</span>
            </div>
            <div className="info-row">
              <span className="info-row__label">{t('dashboard.label.locality')}</span>
              <span className="info-row__value" translate="no">{[p.postal_code, p.city].filter(Boolean).join(' ')}</span>
            </div>
            <div className="info-row">
              <span className="info-row__label"><Flag size={12} style={icon} />{t('dashboard.label.country')}</span>
              <span className="info-row__value" translate="no">{p.country}</span>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}