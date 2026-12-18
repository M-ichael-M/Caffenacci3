import { forwardRef, useEffect, useImperativeHandle, useMemo, useState } from 'react'
import { API_URL } from '../config'
import { useI18n } from '../i18n'
import { formatMoney } from '../utils/currency'
import { timeZones } from './LanguagesCard'
import { Combobox } from './Combobox'
import { useToast } from './Toast'

export interface RegionHandle {
  /** true = nic do zapisania albo zapis się udał */
  save: () => Promise<boolean>
  discard: () => void
}

interface Props {
  token: string
  onDirtyChange?: (dirty: boolean) => void
}

interface Region { currency: string; time_zone: string; confirmed: boolean }

/** Treść karty „Region i waluta” — ramkę (SectionCard) i przycisk zapisu dostarcza ProfileTab. */
const RegionCard = forwardRef<RegionHandle, Props>(function RegionCard({ token, onDirtyChange }, ref) {
  const { t, tApi, locale } = useI18n()
  const toast = useToast()
  const [currencies, setCurrencies] = useState<string[]>([])
  const [saved, setSaved] = useState<Region | null>(null)
  const [currency, setCurrency] = useState('PLN')
  const [timeZone, setTimeZone] = useState('Europe/Warsaw')
  const [loading, setLoading] = useState(true)
  const [failed, setFailed] = useState(false)
  const [saving, setSaving] = useState(false)

  const zones = useMemo(timeZones, [])
  const auth = { Authorization: `Bearer ${token}` }

  useEffect(() => {
    (async () => {
      try {
        const [o, r] = await Promise.all([
          fetch(`${API_URL}/i18n/options`, { headers: auth }),
          fetch(`${API_URL}/i18n/region`, { headers: auth }),
        ])
        if (!o.ok || !r.ok) throw new Error()
        setCurrencies((await o.json()).currencies)
        const reg: Region = await r.json()
        setSaved(reg); setCurrency(reg.currency); setTimeZone(reg.time_zone)
      } catch { setFailed(true) }
      finally { setLoading(false) }
    })()
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [token])

  const currencyChanged = !!saved && saved.currency !== currency
  const dirty = !!saved && (currencyChanged || saved.time_zone !== timeZone)
  const unconfirmed = !!saved && !saved.confirmed

  useEffect(() => { onDirtyChange?.(dirty) }, [dirty, onDirtyChange])

  const save = async (): Promise<boolean> => {
    if (!saved || (!dirty && saved.confirmed)) return true
    if (currencyChanged && !confirm(t('profile.region.confirmCurrency', { from: saved.currency, to: currency }))) return false
    setSaving(true)
    try {
      const res = await fetch(`${API_URL}/i18n/region`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json', ...auth },
        body: JSON.stringify({ currency, time_zone: timeZone }),
      })
      const data = await res.json().catch(() => null)
      if (!res.ok) {
        const d = data?.detail
        const text = Array.isArray(d)
          ? d.map((x: { msg?: string }) => String(x.msg ?? '').replace(/^Value error, /, '')).join(' ')
          : d
        toast.error(tApi(text, 'profile.region.err.save'))
        return false
      }
      setSaved(data)
      toast.success(t('profile.region.saved'))
      window.dispatchEvent(new Event('caffenacci:profile-saved'))   // CafeSettingsContext, LanguagesCard, BillingTab
      return true
    } catch {
      toast.error(t('common.genericError'))
      return false
    } finally { setSaving(false) }
  }

  useImperativeHandle(ref, () => ({
    save,
    discard: () => { if (saved) { setCurrency(saved.currency); setTimeZone(saved.time_zone) } },
  }))

  if (loading) return <div className="loading-state" style={{ padding: '1rem' }}><div className="loading-spinner" /></div>
  if (failed) return <div className="form-error" role="alert">{t('profile.region.err.load')}</div>

  const now = new Date().toLocaleTimeString(locale, { hour: '2-digit', minute: '2-digit', timeZone })
  return (
    <>
      <div className="language-picker-grid">
        <Combobox
          label={t('languages.currency')} value={currency} onChange={setCurrency}
          placeholder={t('languages.searchCurrency')} options={currencies.map(c => ({ value: c, label: c }))}
        />
        <Combobox
          label={t('languages.timeZone')} value={timeZone} onChange={setTimeZone}
          placeholder={t('languages.searchTimeZone')}
          options={[...new Set([timeZone, ...zones])].map(z => ({ value: z, label: z.replaceAll('_', ' '), searchText: z }))}
        />
      </div>

      <div className="pf-preview">
        <span>{t('profile.region.preview')}</span>
        <strong>{formatMoney(1234.5, locale, currency)}</strong>
        <span aria-hidden="true">·</span>
        <strong>{now}</strong>
      </div>

      {currencyChanged && <div className="pf-note pf-note--warn" role="status">{t('profile.region.warn')}</div>}

      {unconfirmed && (
        <div className="pf-note" role="status">
          <span>{t('profile.region.unconfirmed')}</span>
          {!dirty && (
            <button type="button" className="btn btn--outline-dark btn--sm" style={{ width: 'auto' }}
              onClick={() => void save()} disabled={saving}>
              {saving ? t('common.saving') : t('profile.region.confirm')}
            </button>
          )}
        </div>
      )}
    </>
  )
})

export default RegionCard
