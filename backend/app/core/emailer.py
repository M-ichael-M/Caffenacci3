from __future__ import annotations

import logging
import ssl
import smtplib
from email.message import EmailMessage
from typing import Protocol

from app.core.billing_prices import _POLAND, _norm
from app.core.config import settings
from app.core.email_layout import render_email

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


# ── Zaproszenie pracownika ──────────────────────────────────────────────────

_INVITE_TXT = {
    "pl": {
        "subject": "Zaproszenie do aplikacji Caffenacci Business — {cafe}",
        "heading": "Dołącz do zespołu {cafe}",
        "eyebrow": "Zaproszenie do aplikacji pracowniczej",
        "intro": "Zostałeś/aś zaproszony/a do aplikacji Caffenacci Business. Dzięki niej obsłużysz "
                 "zamówienia, rezerwacje i program lojalnościowy kawiarni „{cafe}”.",
        "steps": [
            "Pobierz aplikację Caffenacci Business.",
            "Przy pierwszym logowaniu wpisz swój osobisty kod z tej wiadomości.",
            "Poproś właściciela kawiarni o stały kod kawiarni — będzie potrzebny razem z Twoim kodem.",
        ],
        "code_label": "Twój kod logowania",
        "note": "Kod jest ważny {ttl} minut od otrzymania tej wiadomości. Jeśli wygaśnie, poproś właściciela o nowe zaproszenie.",
        "cta": "Pobierz aplikację",
        "preheader": "Twój kod logowania do aplikacji Caffenacci Business",
    },
    "en": {
        "subject": "Invitation to the Caffenacci Business app — {cafe}",
        "heading": "Join the {cafe} team",
        "eyebrow": "Staff app invitation",
        "intro": "You have been invited to the Caffenacci Business app. Use it to handle orders, "
                 "reservations and the loyalty programme of the café \"{cafe}\".",
        "steps": [
            "Download the Caffenacci Business app.",
            "Enter your personal code from this message the first time you log in.",
            "Ask the café owner for the permanent café code — you will need it along with your code.",
        ],
        "code_label": "Your login code",
        "note": "The code is valid for {ttl} minutes after you receive this message. If it expires, ask the owner for a new invitation.",
        "cta": "Download the app",
        "preheader": "Your login code for the Caffenacci Business app",
    },
}


def send_employee_invite_email(to_email: str, cafe_name: str, invite_code: str,
                               lang: str = "pl", ttl_minutes: int = 30) -> None:
    x = _INVITE_TXT.get(lang) or _INVITE_TXT["en"]
    lang = lang if lang in _INVITE_TXT else "en"
    subject = x["subject"].format(cafe=cafe_name)
    text, html = render_email(
        heading=x["heading"].format(cafe=cafe_name),
        paragraphs=[x["intro"].format(cafe=cafe_name)],
        lang=lang, tone="info", eyebrow=x["eyebrow"], preheader=x["preheader"],
        code=invite_code, code_label=x["code_label"], steps=x["steps"],
        note=x["note"].format(ttl=ttl_minutes),
        cta=(x["cta"], settings.PLAY_STORE_URL) if settings.PLAY_STORE_URL else None,
        title=subject,
    )
    try:
        get_email_provider().send(to_email, subject, text, html)
    except Exception:
        log.exception("Employee invitation email failed for %s", to_email)


# ── Kod weryfikacyjny i reset hasła ─────────────────────────────────────────

_TXT = {
    "pl": {
        "ttl": "Kod jest ważny {ttl} minut. Jeśli to nie Ty, zignoruj tę wiadomość.",
        "security": "Nigdy nikomu nie podawaj tego kodu — pracownicy Caffenacci nigdy o niego nie poproszą.",
        "code_label": "Twój kod",
        "verify_subject": "Kod weryfikacyjny {app}: {code}",
        "verify_title": "Potwierdź swój adres e-mail",
        "verify_intro": "Cieszymy się, że jesteś z nami! Aby dokończyć zakładanie konta w {app}, wpisz poniższy kod.",
        "verify_pre": "Twój kod weryfikacyjny: {code}",
        "reset_subject": "Reset hasła Caffenacci: {code}",
        "reset_title": "Zresetuj hasło",
        "reset_intro": "Otrzymaliśmy prośbę o zresetowanie hasła do Twojego konta. Wpisz poniższy kod w aplikacji, "
                       "a potem ustaw nowe hasło.",
        "reset_pre": "Twój kod do resetu hasła: {code}",
        "reset_ttl": "Kod jest ważny {ttl} minut. Jeśli to nie Ty, zignoruj tę wiadomość — Twoje hasło pozostanie bez zmian.",
        "change_subject": "Potwierdź nowy adres e-mail: {code}",
        "change_title": "Potwierdź nowy adres e-mail",
        "change_intro": "Poprosiłeś/aś o zmianę adresu e-mail w koncie Caffenacci. Wpisz poniższy kod w aplikacji, aby potwierdzić ten adres.",
        "change_pre": "Twój kod: {code}",
        "change_ttl": "Kod jest ważny {ttl} minut. Jeśli to nie Ty, zignoruj tę wiadomość — adres w koncie pozostanie bez zmian.",
        "delete_subject": "Usunięcie konta Caffenacci: kod {code}",
        "delete_title": "Potwierdź usunięcie konta",
        "delete_badge": "Operacja nieodwracalna",
        "delete_intro": "Otrzymaliśmy prośbę o trwałe usunięcie konta Twojej kawiarni wraz ze stroną, menu, opiniami, "
                        "zamówieniami, rezerwacjami i programem lojalnościowym. Aby potwierdzić, wpisz poniższy kod w panelu.",
        "delete_refund": "Usunięcie konta nie wiąże się ze zwrotem środków za trwającą subskrypcję.",
        "delete_pre": "Kod potwierdzający usunięcie konta: {code}",
        "delete_ttl": "Kod jest ważny {ttl} minut. Jeśli to nie Ty, zignoruj tę wiadomość i zmień hasło — konto pozostanie bez zmian.",
    },
    "en": {
        "ttl": "The code is valid for {ttl} minutes. If this wasn't you, please ignore this message.",
        "security": "Never share this code with anyone — Caffenacci staff will never ask for it.",
        "code_label": "Your code",
        "verify_subject": "{app} verification code: {code}",
        "verify_title": "Confirm your email address",
        "verify_intro": "Great to have you with us! To finish creating your {app} account, enter the code below.",
        "verify_pre": "Your verification code: {code}",
        "reset_subject": "Caffenacci password reset: {code}",
        "reset_title": "Reset your password",
        "reset_intro": "We received a request to reset the password for your account. Enter the code below in the app, "
                       "then choose a new password.",
        "reset_pre": "Your password reset code: {code}",
        "reset_ttl": "The code is valid for {ttl} minutes. If this wasn't you, please ignore this message "
                     "— your password will stay unchanged.",
        "change_subject": "Confirm your new e-mail address: {code}",
        "change_title": "Confirm your new e-mail address",
        "change_intro": "You asked to change the e-mail address of your Caffenacci account. Enter the code below in the app to confirm this address.",
        "change_pre": "Your code: {code}",
        "change_ttl": "The code is valid for {ttl} minutes. If this wasn't you, please ignore this message — the address on the account will stay unchanged.",
        "delete_subject": "Caffenacci account deletion: code {code}",
        "delete_title": "Confirm account deletion",
        "delete_badge": "Irreversible",
        "delete_intro": "We received a request to permanently delete your café account, including its page, menu, reviews, "
                        "orders, reservations and loyalty programme. To confirm, enter the code below in the panel.",
        "delete_refund": "Deleting the account does not entitle you to a refund for an ongoing subscription.",
        "delete_pre": "Your account deletion code: {code}",
        "delete_ttl": "The code is valid for {ttl} minutes. If this wasn't you, ignore this message and change your password — the account will stay unchanged.",
    },
}


def _t(lang: str) -> dict:
    return _TXT.get(lang) or _TXT["en"]


def send_verification_code_email(to_email: str, code: str, audience: str, ttl_minutes: int,
                                 lang: str = "pl") -> None:
    x = _t(lang)
    lang = lang if lang in _TXT else "en"
    app_name = "Caffenacci Business" if audience == "company" else "Caffenacci"
    subject = x["verify_subject"].format(app=app_name, code=code)
    text, html = render_email(
        heading=x["verify_title"], paragraphs=[x["verify_intro"].format(app=app_name)],
        lang=lang, tone="info", preheader=x["verify_pre"].format(code=code),
        code=code, code_label=x["code_label"],
        note=f'{x["ttl"].format(ttl=ttl_minutes)}\n{x["security"]}', title=subject,
    )
    _send_safely(to_email, subject, text, html)


def send_password_reset_email(to_email: str, code: str, ttl_minutes: int, lang: str = "pl") -> None:
    x = _t(lang)
    lang = lang if lang in _TXT else "en"
    subject = x["reset_subject"].format(code=code)
    text, html = render_email(
        heading=x["reset_title"], paragraphs=[x["reset_intro"]],
        lang=lang, tone="info", preheader=x["reset_pre"].format(code=code),
        code=code, code_label=x["code_label"],
        note=f'{x["reset_ttl"].format(ttl=ttl_minutes)}\n{x["security"]}', title=subject,
    )
    _send_safely(to_email, subject, text, html)


def send_email_change_code_email(to_email: str, code: str, ttl_minutes: int, lang: str = "pl") -> None:
    x = _t(lang)
    lang = lang if lang in _TXT else "en"
    subject = x["change_subject"].format(code=code)
    text, html = render_email(
        heading=x["change_title"], paragraphs=[x["change_intro"]],
        lang=lang, tone="info", preheader=x["change_pre"].format(code=code),
        code=code, code_label=x["code_label"],
        note=f'{x["change_ttl"].format(ttl=ttl_minutes)}\n{x["security"]}', title=subject,
    )
    _send_safely(to_email, subject, text, html)


def send_account_deletion_code_email(to_email: str, code: str, ttl_minutes: int, lang: str = "pl") -> None:
    x = _t(lang)
    lang = lang if lang in _TXT else "en"
    subject = x["delete_subject"].format(code=code)
    text, html = render_email(
        heading=x["delete_title"], paragraphs=[x["delete_intro"], x["delete_refund"]],
        lang=lang, tone="danger", badge=x["delete_badge"], preheader=x["delete_pre"].format(code=code),
        code=code, code_label=x["code_label"],
        note=f'{x["delete_ttl"].format(ttl=ttl_minutes)}\n{x["security"]}', title=subject,
    )
    _send_safely(to_email, subject, text, html)
