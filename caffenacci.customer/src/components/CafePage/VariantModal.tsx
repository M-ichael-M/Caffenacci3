import { useState } from 'react'
import { X } from 'lucide-react'
import { useI18n } from '../../i18n/I18nProvider'
import { formatCurrency } from '../../i18n/localeFormat'
import { useDialog } from '../../hooks/useDialogs'
import type { MenuItem, MenuVariant } from './MenuOrdering'

interface Props {
  item: MenuItem
  onClose: () => void
  onAdd: (variant: MenuVariant) => void
}

export default function VariantModal({ item, onClose, onAdd }: Props) {
  const { t, fmt } = useI18n()
  const dlg = useDialog(onClose)
  const [selectedId, setSelectedId] = useState<string | null>(null)
  const selected = item.variants?.find(v => v.id === selectedId)
  const money = (n: number) => formatCurrency(n, fmt)

  return (
    <div className="menu-editor-overlay" onClick={e => { if (e.target === e.currentTarget) onClose() }}>
      <div className="menu-editor" {...dlg.props} aria-labelledby={dlg.titleId} style={{ maxWidth: 420, height: 'auto' }}>
        <div className="me-header">
          <div>
            <div className="me-eyebrow">{t('variant.choose')}</div>
            <h2 className="me-title" id={dlg.titleId}>{item.name}</h2>
          </div>
          <button className="me-close" type="button" onClick={onClose} aria-label={t('common.close')}><X size={16} /></button>
        </div>

        <div className="me-body">
          <fieldset className="cp-variant-picker">
            {item.variants?.map(v => (
              <label key={v.id} className="cp-variant-picker__option">
                <input type="radio" name={`variant-${item.id}`} checked={selectedId === v.id}
                  onChange={() => setSelectedId(v.id)} />
                <span className="cp-variants__name">{v.name}</span>
                <span className="cp-variants__price">{money(v.price)}</span>
              </label>
            ))}
          </fieldset>
        </div>

        <div className="me-footer">
          <div className="me-footer-actions">
            <button type="button" className="btn btn--outline-dark" onClick={onClose}>{t('common.cancel')}</button>
            <button type="button" className="btn btn--primary" style={{ width: 'auto' }}
              disabled={!selected} onClick={() => selected && onAdd(selected)}>
              {t('variant.add', {
                price: selected ? money(selected.price) : t('menu.price_from', { price: money(item.price) }),
              })}
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
