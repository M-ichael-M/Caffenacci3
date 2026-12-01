from __future__ import annotations

import logging
import ssl
import smtplib
from email.message import EmailMessage
from typing import Protocol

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


def send_employee_invite_email(to_email: str, cafe_name: str, invite_code: str) -> None:
    subject = f"Zaproszenie do aplikacji Caffenacci Business — {cafe_name}"
    play_url = settings.PLAY_STORE_URL or ""
    body = (f"Cześć!\n\nZostałeś/aś zaproszony/a do aplikacji Caffenacci Business dla kawiarni „{cafe_name}”.\n\n"
            f"1. Pobierz aplikację: {play_url}\n2. Twój osobisty kod logowania: {invite_code}\n"
            "   (kod jest ważny 30 minut od otrzymania tej wiadomości — poproś właściciela o nowe zaproszenie, jeśli zdąży wygasnąć)\n"
            "3. Poproś właściciela kawiarni o stały kod kawiarni — będzie potrzebny przy pierwszym logowaniu.\n\nDo zobaczenia!")
    try: get_email_provider().send(to_email, subject, body)
    except Exception: log.exception("Employee invitation email failed for %s", to_email)


def _send_safely(to_email: str, subject: str, text: str, html: str | None = None) -> None:
    try:
        get_email_provider().send(to_email, subject, text, html)
    except Exception:
        log.exception("Email '%s' failed for %s", subject, to_email)


def _code_html(title: str, intro: str, code: str, ttl_minutes: int) -> str:
    return (
        '<div style="font-family:Arial,sans-serif;max-width:480px;margin:auto;color:#2b2118">'
        f'<h2 style="margin:0 0 12px">{title}</h2><p>{intro}</p>'
        f'<p style="font-size:32px;letter-spacing:8px;font-weight:bold;margin:24px 0">{code}</p>'
        f'<p style="color:#6b5d50;font-size:13px">Kod jest ważny {ttl_minutes} minut. '
        'Jeśli to nie Ty, zignoruj tę wiadomość.</p></div>'
    )


def send_verification_code_email(to_email: str, code: str, audience: str, ttl_minutes: int) -> None:
    app_name = "Caffenacci Business" if audience == "company" else "Caffenacci"
    subject = f"Kod weryfikacyjny {app_name}: {code}"
    intro = f"Aby dokończyć zakładanie konta w {app_name}, wpisz poniższy kod."
    text = (f"Cześć!\n\n{intro}\n\nKod: {code}\n\n"
            f"Kod jest ważny {ttl_minutes} minut. Jeśli to nie Ty, zignoruj tę wiadomość.")
    _send_safely(to_email, subject, text, _code_html("Potwierdź adres e-mail", intro, code, ttl_minutes))


def send_password_reset_email(to_email: str, code: str, ttl_minutes: int) -> None:
    subject = f"Reset hasła Caffenacci: {code}"
    intro = "Otrzymaliśmy prośbę o zresetowanie hasła. Wpisz poniższy kod w aplikacji."
    text = (f"Cześć!\n\n{intro}\n\nKod: {code}\n\n"
            f"Kod jest ważny {ttl_minutes} minut. Jeśli to nie Ty, zignoruj tę wiadomość "
            "— Twoje hasło pozostanie bez zmian.")
    _send_safely(to_email, subject, text, _code_html("Reset hasła", intro, code, ttl_minutes))
