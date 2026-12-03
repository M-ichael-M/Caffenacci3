from __future__ import annotations

import logging
import ssl
import smtplib
from email.message import EmailMessage
from typing import Protocol

from app.core.billing_prices import _POLAND, _norm
from app.core.config import settings

log = logging.getLogger(__name__)


class EmailProvider(Protocol):
    def send(self, to: str, subject: str, text: str, html: str | None = None) -> None: ...


class ConsoleEmailProvider:
    def send(self, to: str, subject: str, text: str, html: str | None = None) -> None:
        log.info("[DEV EMAIL] To: %s\nSubject: %s\n\n%s", to, subject, text)


class SmtpEmailProvider:
    def send(self, to: str, subject: str, text: str, html: str | None = None) -> None:
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = f"{settings.EMAIL_FROM_NAME} <{settings.EMAIL_FROM_ADDRESS}>"
        msg["To"] = to
        msg.set_content(text)
        if html: msg.add_alternative(html, subtype="html")
        with smtplib.SMTP(settings.SMTP_HOST or "smtp.gmail.com", settings.SMTP_PORT, timeout=20) as server:
            if settings.SMTP_STARTTLS: server.starttls(context=ssl.create_default_context())
            if settings.SMTP_USER: server.login(settings.SMTP_USER, settings.SMTP_PASSWORD or "")
            server.send_message(msg)


def get_email_provider() -> EmailProvider:
    return SmtpEmailProvider() if settings.EMAIL_BACKEND == "smtp" else ConsoleEmailProvider()


_INVITE_TXT = {
    "pl": {
        "subject": "Zaproszenie do aplikacji Caffenacci Business — {cafe}",
        "body": (
            "Cześć!\n\n"
            "Zostałeś/aś zaproszony/a do aplikacji Caffenacci Business dla kawiarni „{cafe}”.\n\n"
            "1. Pobierz aplikację: {url}\n"
            "2. Twój osobisty kod logowania: {code}\n"
            "   (kod jest ważny {ttl} minut od otrzymania tej wiadomości — poproś właściciela "
            "o nowe zaproszenie, jeśli zdąży wygasnąć)\n"
            "3. Poproś właściciela kawiarni o stały kod kawiarni — będzie potrzebny przy "
            "pierwszym logowaniu.\n\n"
            "Do zobaczenia!"
        ),
    },
    "en": {
        "subject": "Invitation to the Caffenacci Business app — {cafe}",
        "body": (
            "Hi!\n\n"
            "You have been invited to the Caffenacci Business app for the café \"{cafe}\".\n\n"
            "1. Download the app: {url}\n"
            "2. Your personal login code: {code}\n"
            "   (the code is valid for {ttl} minutes after you receive this message — ask the "
            "owner for a new invitation if it has expired)\n"
            "3. Ask the café owner for the permanent café code — you will need it the first "
            "time you log in.\n\n"
            "See you soon!"
        ),
    },
}


def send_employee_invite_email(to_email: str, cafe_name: str, invite_code: str,
                               lang: str = "pl", ttl_minutes: int = 30) -> None:
    x = _INVITE_TXT.get(lang) or _INVITE_TXT["en"]
    subject = x["subject"].format(cafe=cafe_name)
    body = x["body"].format(
        cafe=cafe_name, url=settings.PLAY_STORE_URL or "", code=invite_code, ttl=ttl_minutes,
    )
    try:
        get_email_provider().send(to_email, subject, body)
    except Exception:
        log.exception("Employee invitation email failed for %s", to_email)


def _send_safely(to_email: str, subject: str, text: str, html: str | None = None) -> None:
    try:
        get_email_provider().send(to_email, subject, text, html)
    except Exception:
        log.exception("Email '%s' failed for %s", subject, to_email)


# ── Język maili systemowych ─────────────────────────────────────────────────

def email_lang_for_country(country: str | None) -> str:
    """Polska -> 'pl', reszta świata -> 'en'."""
    return "pl" if _norm(country) in _POLAND else "en"


def email_lang_for_phone(phone: str | None) -> str:
    """Konto klienta nie ma kraju — używamy prefiksu telefonu (+48 -> pl)."""
    return "pl" if (phone or "").strip().startswith("+48") else "en"


_TXT = {
    "pl": {
        "ttl": "Kod jest ważny {ttl} minut. Jeśli to nie Ty, zignoruj tę wiadomość.",
        "hello": "Cześć!",
        "verify_subject": "Kod weryfikacyjny {app}: {code}",
        "verify_title": "Potwierdź adres e-mail",
        "verify_intro": "Aby dokończyć zakładanie konta w {app}, wpisz poniższy kod.",
        "code_label": "Kod",
        "reset_subject": "Reset hasła Caffenacci: {code}",
        "reset_title": "Reset hasła",
        "reset_intro": "Otrzymaliśmy prośbę o zresetowanie hasła. Wpisz poniższy kod w aplikacji.",
        "reset_ttl": "Kod jest ważny {ttl} minut. Jeśli to nie Ty, zignoruj tę wiadomość "
                     "— Twoje hasło pozostanie bez zmian.",
    },
    "en": {
        "ttl": "The code is valid for {ttl} minutes. If this wasn't you, please ignore this message.",
        "hello": "Hi!",
        "verify_subject": "{app} verification code: {code}",
        "verify_title": "Confirm your email address",
        "verify_intro": "To finish creating your {app} account, enter the code below.",
        "code_label": "Code",
        "reset_subject": "Caffenacci password reset: {code}",
        "reset_title": "Password reset",
        "reset_intro": "We received a request to reset your password. Enter the code below in the app.",
        "reset_ttl": "The code is valid for {ttl} minutes. If this wasn't you, please ignore this message "
                     "— your password will stay unchanged.",
    },
}


def _t(lang: str) -> dict:
    return _TXT.get(lang) or _TXT["en"]


def _code_html(title: str, intro: str, code: str, footer: str) -> str:
    return (
        '<div style="font-family:Arial,sans-serif;max-width:480px;margin:auto;color:#2b2118">'
        f'<h2 style="margin:0 0 12px">{title}</h2><p>{intro}</p>'
        f'<p style="font-size:32px;letter-spacing:8px;font-weight:bold;margin:24px 0">{code}</p>'
        f'<p style="color:#6b5d50;font-size:13px">{footer}</p></div>'
    )


def send_verification_code_email(to_email: str, code: str, audience: str, ttl_minutes: int,
                                 lang: str = "pl") -> None:
    x = _t(lang)
    app_name = "Caffenacci Business" if audience == "company" else "Caffenacci"
    intro = x["verify_intro"].format(app=app_name)
    footer = x["ttl"].format(ttl=ttl_minutes)
    text = f"{x['hello']}\n\n{intro}\n\n{x['code_label']}: {code}\n\n{footer}"
    _send_safely(to_email, x["verify_subject"].format(app=app_name, code=code), text,
                 _code_html(x["verify_title"], intro, code, footer))


def send_password_reset_email(to_email: str, code: str, ttl_minutes: int, lang: str = "pl") -> None:
    x = _t(lang)
    footer = x["reset_ttl"].format(ttl=ttl_minutes)
    text = f"{x['hello']}\n\n{x['reset_intro']}\n\n{x['code_label']}: {code}\n\n{footer}"
    _send_safely(to_email, x["reset_subject"].format(code=code), text,
                 _code_html(x["reset_title"], x["reset_intro"], code, footer))