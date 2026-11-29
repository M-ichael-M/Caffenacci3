import { X } from 'lucide-react'
import LoginForm from '../LoginForm'
import RegisterForm from '../RegisterForm'
import { useI18n } from '../../i18n/I18nProvider'
import { useDialog } from '../../hooks/useDialogs'

interface Props {
  mode: 'login' | 'register'
  onClose: () => void
  onSwitch: (m: 'login' | 'register') => void
  onLoginSuccess: (d: { access_token: string; user_id: string; nick: string; full_name: string }) => void
}

export default function AuthModal({ mode, onClose, onSwitch, onLoginSuccess }: Props) {
  const { t } = useI18n()
  const dlg = useDialog<HTMLDivElement>(onClose)

  return (
    <div className="menu-editor-overlay" onClick={e => { if (e.target === e.currentTarget) onClose() }}>
      <div className="menu-editor" {...dlg.props} aria-labelledby={dlg.titleId} style={{ maxWidth: 460, height: 'auto', maxHeight: '90vh' }}>
        <div className="me-header">
          <div>
            <div className="me-eyebrow">{t('auth.eyebrow')}</div>
            <h2 className="me-title" id={dlg.titleId}>{mode === 'login' ? t('auth.title_login') : t('auth.title_register')}</h2>
          </div>
          <button className="me-close" type="button" onClick={onClose} aria-label={t('common.close')}><X size={16} /></button>
        </div>
        <div className="me-body">
          <p style={{ fontSize: '0.8125rem', color: 'var(--text-muted)', marginBottom: '1.25rem' }}>
            {t('auth.note')}
          </p>
          {mode === 'login'
            ? <LoginForm onSuccess={onLoginSuccess} onSwitchToRegister={() => onSwitch('register')} />
            : <RegisterForm onSuccess={() => onSwitch('login')} onSwitchToLogin={() => onSwitch('login')} />}
        </div>
      </div>
    </div>
  )
}
