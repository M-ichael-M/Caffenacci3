import { Save, Undo2 } from 'lucide-react'
import { useI18n } from '../i18n'

export default function SaveBar({ saving, onSave, onDiscard }: { saving: boolean; onSave: () => void; onDiscard: () => void }) {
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