import { useState, useEffect, useMemo } from 'react'
import { Check, Eye, EyeOff, X } from 'lucide-react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { browserTimeZone, detectCountryCode } from '../utils/regionDefaults'
import PhoneField from './PhoneField'
import { buildPhone, detectRegion } from '../utils/phone'
import {
  PASSWORD_RULES, checkPassword, isPasswordValid, isPasswordTooLong, normalizeSpaces,
  isValidEmail, isValidOwnerName, isValidCafeName, isValidStreet, isValidBuildingNumber,
  isValidPostalCode, isValidCity,
} from '../utils/validation'
import VerifyEmailStep from './VerifyEmailStep'

const COUNTRY_CODES = `AD AE AF AG AI AL AM AO AQ AR AS AT AU AW AX AZ BA BB BD BE BF BG BH BI BJ BL BM BN BO BQ BR BS BT BV BW BY BZ CA CC CD CF CG CH CI CK CL CM CN CO CR CU CV CW CX CY CZ DE DJ DK DM DO DZ EC EE EG EH ER ES ET FI FJ FK FM FO FR GA GB GD GE GF GG GH GI GL GM GN GP GQ GR GS GT GU GW GY HK HM HN HR HT HU ID IE IL IM IN IO IQ IR IS IT JE JM JO JP KE KG KH KI KM KN KP KR KW KY KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MF MG MH MK ML MM MN MO MP MQ MR MS MT MU MV MW MX MY MZ NA NC NE NF NG NI NL NO NP NR NU NZ OM PA PE PF PG PH PK PL PM PN PR PS PT PW PY QA RE RO RS RU RW SA SB SC SD SE SG SH SI SJ SK SL SM SN SO SR SS ST SV SX SY SZ TC TD TF TG TH TJ TK TL TM TN TO TR TT TV TW TZ UA UG UM US UY UZ VA VC VE VG VI VN VU WF WS YE YT ZA ZM ZW`.split(' ')

interface FormData {
  owner_name: string
  cafe_name: string
  email: string
  phone: string
  phone_country: string
  password: string
  country: string
  city: string
  street: string
  building_number: string
  postal_code: string
  terms: boolean
  marketing: boolean
}

type FieldErrors = Partial<Record<keyof FormData | 'confirmPassword', string>>

interface Props {
  onSuccess: () => void
  onSwitchToLogin: () => void
}

const INITIAL: FormData = {
  owner_name: '',
  cafe_name: '',
  email: '',
  phone: '',
  phone_country: 'PL',
  password: '',
  country: '',
  city: '',
  street: '',
  building_number: '',
  postal_code: '',
  terms: false,
  marketing: false,
}

export default function RegisterForm({ onSuccess, onSwitchToLogin }: Props) {
  const { t, tApi, lang, locale } = useI18n()
  const [form, setForm] = useState<FormData>(() => {
    const detected = detectCountryCode()
    const country = COUNTRY_CODES.includes(detected) ? detected : ''
    return { ...INITIAL, country, phone_country: country || detectRegion() }
  })
  const [phoneCountryTouched, setPhoneCountryTouched] = useState(false)
  const [showPassword, setShowPassword] = useState(false)
  const [showConfirmPassword, setShowConfirmPassword] = useState(false)
  const [confirmPassword, setConfirmPassword] = useState('')
  const [emailStatus, setEmailStatus] = useState<'idle' | 'checking' | 'available' | 'taken' | 'error'>('idle')
  const pwChecks = checkPassword(form.password)
  const timeZone = browserTimeZone()
  const countryOptions = useMemo(() => {
    const names = new Intl.DisplayNames([locale], { type: 'region' })
    const collator = new Intl.Collator(locale)
    return COUNTRY_CODES
      .map(code => ({ code, label: names.of(code) ?? code }))
      .sort((a, b) => collator.compare(a.label, b.label))
  }, [locale])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [fieldErrors, setFieldErrors] = useState<FieldErrors>({})
  const [pending, setPending] = useState<{ email: string; resendAfter: number } | null>(null)

  useEffect(() => {
    const email = form.email.trim().toLowerCase()
    if (!isValidEmail(email)) { setEmailStatus('idle'); return }
    setEmailStatus('checking')
    const ctrl = new AbortController()
    const timer = setTimeout(async () => {
      try {
        const res = await fetch(`${API_URL}/auth/email-available?email=${encodeURIComponent(email)}`, { signal: ctrl.signal })
        if (!res.ok) throw new Error()
        setEmailStatus((await res.json()).available ? 'available' : 'taken')
      } catch (err) { if ((err as Error).name !== 'AbortError') setEmailStatus('error') }
    }, 450)
    return () => { clearTimeout(timer); ctrl.abort() }
  }, [form.email])

  function set<K extends keyof FormData>(key: K, value: FormData[K]) {
    setForm(prev => ({ ...prev, [key]: value }))
    setFieldErrors(prev => ({ ...prev, [key]: undefined, ...(key === 'password' ? { confirmPassword: undefined } : {}) }))
  }

  // Błędy trzymamy jako klucze tłumaczeń, a tłumaczymy dopiero przy renderze —
  // dzięki temu zmiana języka od razu zmienia też widoczne błędy.
  const validate = (): boolean => {
    const e: FieldErrors = {}
    const n = normalizeSpaces
    if (!isValidOwnerName(n(form.owner_name))) e.owner_name = 'register.err.ownerName'
    if (!isValidCafeName(n(form.cafe_name))) e.cafe_name = 'register.err.cafeName'
    if (!isValidEmail(form.email.trim())) e.email = 'register.err.email'
    else if (emailStatus === 'taken') e.email = 'register.err.emailTaken'
    if (!form.phone) e.phone = 'register.err.phone'
    else if (!buildPhone(form.phone_country, form.phone)) e.phone = 'register.err.phoneInvalid'
    if (isPasswordTooLong(form.password)) e.password = 'register.err.passwordLong'
    else if (!isPasswordValid(form.password)) e.password = 'register.err.passwordWeak'
    if (form.password !== confirmPassword) e.confirmPassword = 'register.err.passwordMismatch'
    if (!isValidStreet(n(form.street))) e.street = 'register.err.streetInvalid'
    if (!isValidBuildingNumber(n(form.building_number))) e.building_number = 'register.err.numberInvalid'
    const postalCode = n(form.postal_code)
    if (postalCode && !isValidPostalCode(postalCode)) e.postal_code = 'register.err.postalInvalid'
    if (!isValidCity(n(form.city))) e.city = 'register.err.cityInvalid'
    if (!COUNTRY_CODES.includes(form.country)) e.country = 'register.err.country'
    if (!form.terms) e.terms = 'register.err.terms'
    setFieldErrors(e)
    return Object.keys(e).length === 0
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setError(null)
    if (!validate()) return
    setLoading(true)

    try {
      const n = normalizeSpaces
      const res = await fetch(`${API_URL}/auth/register`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          owner_name: n(form.owner_name),
          cafe_name: n(form.cafe_name),
          email: form.email.trim().toLowerCase(),
          phone: buildPhone(form.phone_country, form.phone),
          password: form.password,
          address: {
            country_code: form.country,
            city: n(form.city),
            street: n(form.street),
            building_number: n(form.building_number),
            postal_code: n(form.postal_code) || null,
          },
          time_zone: timeZone || null,
        }),
      })
      const data = await res.json().catch(() => null)
      if (!res.ok) {
        setError(tApi(data?.detail, 'register.err.generic'))
        return
      }
      setPending({
        email: data?.email ?? form.email.trim().toLowerCase(),
        resendAfter: data?.resend_after_seconds ?? 60,
      })
    } catch {
      setError(t('common.genericError'))
    } finally {
      setLoading(false)
    }
  }

  const fe = fieldErrors
  const err = (k: keyof FormData | 'confirmPassword') => fe[k] && <span className="field__error">{t(fe[k]!)}</span>
  const requiredLabel = (label: string) => <>{label} <span className="required-mark" aria-hidden="true">*</span></>

  if (pending) {
    return (
      <VerifyEmailStep
        email={pending.email}
        resendAfterSeconds={pending.resendAfter}
        onVerified={onSuccess}
        onBack={() => setPending(null)}
      />
    )
  }

  return (
    <div className="form-wrapper">
      <div className="form-header">
        <h2 className="form-title">{t('register.title')}</h2>
        <p className="form-subtitle">{t('register.subtitle')}</p>
      </div>

      <form onSubmit={handleSubmit} className="form" noValidate>

        {/* ── Właściciel ── */}
        <div className="form-section">
          <span className="form-section__label">{t('register.section.owner')}</span>

          <div className="field">
            <label className="field__label" htmlFor="reg-owner_name">{requiredLabel(t('register.ownerName'))}</label>
            <input
              id="reg-owner_name"
              type="text"
              className={`field__input${fe.owner_name ? ' field__input--error' : ''}`}
              value={form.owner_name}
              onChange={e => set('owner_name', e.target.value)}
              placeholder={t('register.ownerNamePlaceholder')}
              autoComplete="name"
              maxLength={100}
            />
            {err('owner_name')}
          </div>

          <div className="field">
            <label className="field__label" htmlFor="reg-email">{requiredLabel(t('register.email'))}</label>
            <input
              id="reg-email"
              type="email"
              className={`field__input${fe.email ? ' field__input--error' : ''}`}
              value={form.email}
              onChange={e => set('email', e.target.value)}
              placeholder={t('register.emailPlaceholder')}
              autoComplete="email"
              maxLength={254}
            />
            {fe.email ? err('email')
              : emailStatus === 'checking' ? <span className="field__hint">{t('register.emailChecking')}</span>
              : emailStatus === 'available' ? <span className="field__hint field__hint--ok"><Check size={13} /> {t('register.emailOk')}</span>
              : emailStatus === 'taken' ? <span className="field__error">{t('register.err.emailTaken')}</span>
              : null}
          </div>

          <PhoneField
            id="reg-phone"
            label={t('register.phone') + ' *'}
            country={form.phone_country}
            national={form.phone}
            locale={locale}
            labels={{ country: t('register.phone.country'), search: t('register.phone.search'), noResults: t('register.phone.none') }}
            placeholder={t('register.phone.placeholder')}
            error={fe.phone ? t(fe.phone) : undefined}
            onChange={(country, national) => {
              if (country !== form.phone_country) setPhoneCountryTouched(true)
              setForm(prev => ({ ...prev, phone_country: country, phone: national }))
              setFieldErrors(prev => ({ ...prev, phone: undefined }))
            }}
          />

          <div className="field">
            <label className="field__label" htmlFor="reg-password">{requiredLabel(t('register.password'))}</label>
            <div className="password-input-wrap">
              <input id="reg-password" type={showPassword ? 'text' : 'password'} className={`field__input${fe.password ? ' field__input--error' : ''}`} value={form.password} onChange={e => set('password', e.target.value)} placeholder={t('register.passwordPlaceholder')} autoComplete="new-password" />
              <button type="button" className="password-toggle" onClick={() => setShowPassword(v => !v)} aria-label={showPassword ? t('password.hide') : t('password.show')} aria-pressed={showPassword}>{showPassword ? <EyeOff size={18} /> : <Eye size={18} />}</button>
            </div>
            {err('password')}
            <ul className="pw-rules" aria-live="polite">
              {PASSWORD_RULES.map(r => (
                <li key={r} className={`pw-rules__item${pwChecks[r] ? ' pw-rules__item--ok' : ''}`}>
                  {pwChecks[r] ? <Check size={12} /> : <X size={12} />} {t(`register.pw.${r}`)}
                </li>
              ))}
            </ul>
          </div>

          <div className="field">
            <label className="field__label" htmlFor="reg-confirm-password">{requiredLabel(t('register.confirmPassword'))}</label>
            <div className="password-input-wrap">
              <input id="reg-confirm-password" type={showConfirmPassword ? 'text' : 'password'} className={`field__input${fe.confirmPassword ? ' field__input--error' : ''}`} value={confirmPassword} onChange={e => { setConfirmPassword(e.target.value); setFieldErrors(prev => ({ ...prev, confirmPassword: undefined })) }} placeholder={t('register.passwordPlaceholder')} autoComplete="new-password" />
              <button type="button" className="password-toggle" onClick={() => setShowConfirmPassword(v => !v)} aria-label={showConfirmPassword ? t('password.hide') : t('password.show')} aria-pressed={showConfirmPassword}>{showConfirmPassword ? <EyeOff size={18} /> : <Eye size={18} />}</button>
            </div>
            {err('confirmPassword')}
          </div>
        </div>

        {/* ── Kawiarnia ── */}
        <div className="form-section">
          <span className="form-section__label">{t('register.section.cafe')}</span>

          <div className="field">
            <label className="field__label" htmlFor="reg-cafe_name">{requiredLabel(t('register.cafeName'))}</label>
            <input
              id="reg-cafe_name"
              type="text"
              className={`field__input${fe.cafe_name ? ' field__input--error' : ''}`}
              value={form.cafe_name}
              onChange={e => set('cafe_name', e.target.value)}
              placeholder={t('register.cafeNamePlaceholder')}
              maxLength={150}
            />
            {err('cafe_name')}
          </div>
        </div>

        {/* ── Adres ── */}
        <div className="form-section">
          <span className="form-section__label">{t('register.section.address')}</span>

          <div className="field-row">
            <div className="field field--grow">
              <label className="field__label" htmlFor="reg-street">{requiredLabel(t('register.street'))}</label>
              <input
                id="reg-street"
                type="text"
                className={`field__input${fe.street ? ' field__input--error' : ''}`}
                value={form.street}
                onChange={e => set('street', e.target.value)}
                placeholder="Marszałkowska"
                autoComplete="street-address"
                maxLength={150}
              />
              {err('street')}
            </div>

            <div className="field field--small">
              <label className="field__label" htmlFor="reg-building_number">{requiredLabel(t('register.number'))}</label>
              <input
                id="reg-building_number"
                type="text"
                className={`field__input${fe.building_number ? ' field__input--error' : ''}`}
                value={form.building_number}
                onChange={e => set('building_number', e.target.value)}
                placeholder="12A"
                maxLength={20}
              />
              {err('building_number')}
            </div>
          </div>

          <div className="field-row">
            <div className="field field--small">
              <label className="field__label" htmlFor="reg-postal_code">{t('register.postalCode')}</label>
              <input
                id="reg-postal_code"
                type="text"
                className={`field__input${fe.postal_code ? ' field__input--error' : ''}`}
                value={form.postal_code}
                onChange={e => set('postal_code', e.target.value)}
                placeholder="00-001"
                autoComplete="postal-code"
                maxLength={20}
              />
              {err('postal_code')}
            </div>

            <div className="field field--grow">
              <label className="field__label" htmlFor="reg-city">{requiredLabel(t('register.city'))}</label>
              <input
                id="reg-city"
                type="text"
                className={`field__input${fe.city ? ' field__input--error' : ''}`}
                value={form.city}
                onChange={e => set('city', e.target.value)}
                placeholder="Warszawa"
                autoComplete="address-level2"
                maxLength={100}
              />
              {err('city')}
            </div>
          </div>

          <div className="field">
            <label className="field__label" htmlFor="reg-country">{requiredLabel(t('register.country'))}</label>
            <select
              id="reg-country"
              className={`field__input${fe.country ? ' field__input--error' : ''}`}
              value={form.country}
              onChange={e => {
                const code = e.target.value
                set('country', code)
                if (!phoneCountryTouched && code) set('phone_country', code)
              }}
              autoComplete="country-name"
            >
              <option value="">{lang === 'pl' ? 'Wybierz kraj' : 'Select a country'}</option>
              {countryOptions.map(o => <option key={o.code} value={o.code}>{o.label}</option>)}
            </select>
            {err('country')}
            {timeZone && (
              <span className="field__hint" translate="no">
                {t('register.timeZoneHint', { tz: timeZone })}
              </span>
            )}
          </div>
        </div>

        {/* ── Zgody ── */}
        <div className="form-section">
          <span className="form-section__label">{t('register.section.consents')}</span>

          <div>
            <div className="checkbox-field">
              <input
                type="checkbox"
                id="reg-terms"
                className="checkbox-field__input"
                checked={form.terms}
                onChange={e => set('terms', e.target.checked)}
              />
              <label htmlFor="reg-terms" className="checkbox-field__label">
                {t('register.terms.prefix')}{' '}
                <a href="/regulamin" className="link" onClick={e => e.preventDefault()}>
                  {t('register.terms.link')}
                </a>
                {' '}<span className="required-mark">*</span>
              </label>
            </div>
            {fe.terms && <p className="checkbox-error">{t(fe.terms)}</p>}
          </div>

          <div className="checkbox-field">
            <input
              type="checkbox"
              id="reg-marketing"
              className="checkbox-field__input"
              checked={form.marketing}
              onChange={e => set('marketing', e.target.checked)}
            />
            <label htmlFor="reg-marketing" className="checkbox-field__label">
              {t('register.marketing.prefix')}{' '}
              <a href="/zgoda-marketingowa" className="link" onClick={e => e.preventDefault()}>
                {t('register.marketing.link')}
              </a>
            </label>
          </div>
        </div>

        {error && (
          <div className="form-error" role="alert">{error}</div>
        )}

        <button type="submit" className="btn btn--primary" disabled={loading}>
          {loading ? t('register.submitting') : t('register.submit')}
        </button>

        <p className="form-note">
          {t('register.note.before')} <span className="required-mark">*</span> {t('register.note.after')}
        </p>
      </form>

      <div className="form-switch">
        <p>
          {t('register.haveAccount')}{' '}
          <button type="button" className="link-btn" onClick={onSwitchToLogin}>
            {t('register.loginLink')}
          </button>
        </p>
      </div>
    </div>
  )
}
