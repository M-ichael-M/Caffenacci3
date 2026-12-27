import { useState, type FormEvent } from 'react'
import { API_URL } from '../config'
import type { LandingLang } from './landingCopy'

const copy = {
  pl: {
    title: 'Kontakt', intro: 'Masz pytanie? Napisz do nas przez formularz.',
    subject: 'Tytuł', email: 'Twój email', phone: 'Telefon (opcjonalnie)',
    message: 'Treść wiadomości', send: 'Wyślij wiadomość', sending: 'Wysyłanie…',
    success: 'Wiadomość została wysłana. Dziękujemy za kontakt.',
    error: 'Nie udało się wysłać wiadomości. Spróbuj ponownie później.',
    limited: 'Wysłano zbyt wiele wiadomości. Spróbuj ponownie później.',
  },
  en: {
    title: 'Contact', intro: 'Have a question? Send us a message using the form.',
    subject: 'Subject', email: 'Your email', phone: 'Phone (optional)',
    message: 'Message', send: 'Send message', sending: 'Sending…',
    success: 'Your message has been sent. Thank you for getting in touch.',
    error: 'Could not send your message. Please try again later.',
    limited: 'Too many messages sent. Please try again later.',
  },
}

export default function ContactForm({ lang }: { lang: LandingLang }) {
  const c = copy[lang]
  const [busy, setBusy] = useState(false)
  const [status, setStatus] = useState<'success' | 'error' | 'limited' | null>(null)

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (busy) return
    const form = event.currentTarget
    const data = new FormData(form)
    setBusy(true)
    setStatus(null)
    try {
      const response = await fetch(`${API_URL}/public/contact`, {
        method: 'POST',
        credentials: 'omit',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          subject: String(data.get('subject') ?? '').trim(),
          email: String(data.get('email') ?? '').trim(),
          phone: String(data.get('phone') ?? '').trim() || null,
          message: String(data.get('message') ?? '').trim(),
          website: String(data.get('website') ?? ''),
        }),
      })
      if (!response.ok) {
        setStatus(response.status === 429 ? 'limited' : 'error')
        return
      }
      form.reset()
      setStatus('success')
    } catch {
      setStatus('error')
    } finally {
      setBusy(false)
    }
  }

  return (
    <section id="contact" className="lp-section" aria-labelledby="lp-contact">
      <div className="lp-wrap lp-narrow">
        <h2 id="lp-contact" className="lp-h2">{c.title}</h2>
        <p className="lp-sub">{c.intro}</p>
        <form className="lp-contact-form" onSubmit={submit}>
          <label>{c.subject}<input name="subject" required maxLength={150} /></label>
          <label>{c.email}<input name="email" type="email" autoComplete="email" required maxLength={254} /></label>
          <label>{c.phone}<input name="phone" type="tel" autoComplete="tel" maxLength={30} /></label>
          <label>{c.message}<textarea name="message" required maxLength={5000} rows={6} /></label>
          <div className="lp-contact-trap" aria-hidden="true">
            <label>Website<input name="website" tabIndex={-1} autoComplete="off" /></label>
          </div>
          <button type="submit" className="lp-btn lp-btn--primary" disabled={busy}>{busy ? c.sending : c.send}</button>
          {status && <p role={status === 'success' ? 'status' : 'alert'} className={`lp-contact-${status}`}>{c[status]}</p>}
        </form>
      </div>
    </section>
  )
}
