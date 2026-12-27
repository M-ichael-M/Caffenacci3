from __future__ import annotations

import json
from datetime import timedelta
from typing import Any

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Request, Response, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.core import email_challenges as ec
from app.core.auth_rate import check_limit
from app.core.database import get_db
from app.core.emailer import email_lang_for_phone, send_email_change_code_email
from app.core.page_cache import invalidate_cafe
from app.core.review_stats import refresh_review_stats
from app.core.security import hash_password, verify_password
from app.core.time import utcnow
from app.models.cafe import Cafe
from app.models.client import Client
from app.models.email_challenge import EmailChallenge
from app.models.loyalty import ClientLoyalty, LoyaltyTransaction
from app.models.order import Order, OrderStatus
from app.models.reservation import Reservation, ReservationStatus
from app.models.review import Review
from app.routers.client_auth import _email_taken, get_current_client
from app.schemas.client import ClientProfileOut
from app.schemas.client_account import (
    AccountDeleteIn, EmailChangeRequestIn, PasswordChangeIn, PhoneUpdateIn,
)
from app.schemas.email_verification import MessageOut, PendingVerificationOut, VerifyEmailIn

router = APIRouter(prefix="/client-account", tags=["client-account"])

DELETED_NAME = "Usunięty użytkownik"
WRONG_PASSWORD = "Obecne hasło jest nieprawidłowe."


def _require_password(client: Client, password: str) -> None:
    # 400, a NIE 401 — frontendowy sessionGuard traktuje 401 jako wygaśnięcie sesji.
    try:
        ok = verify_password(password, client.password_hash)
    except ValueError:        # bcrypt: hasło > 72 bajtów
        ok = False
    if not ok:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, detail=WRONG_PASSWORD)


# ══════════════════════════════════════════════════════════════════════════════
# TELEFON (dodanie / zmiana / usunięcie)
# ══════════════════════════════════════════════════════════════════════════════

@router.put("/phone", response_model=ClientProfileOut, summary="Ustaw, zmień lub usuń numer telefonu")
def update_phone(payload: PhoneUpdateIn, client: Client = Depends(get_current_client),
                 db: Session = Depends(get_db)):
    client.phone = payload.phone
    db.commit()
    db.refresh(client)
    return client


# ══════════════════════════════════════════════════════════════════════════════
# HASŁO
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/password", response_model=MessageOut, summary="Zmień hasło")
def change_password(payload: PasswordChangeIn, request: Request, client: Client = Depends(get_current_client),
                    db: Session = Depends(get_db)):
    check_limit(db, request, "account_password", f"client:{client.id}")
    _require_password(client, payload.current_password)
    if payload.current_password == payload.new_password:
        raise HTTPException(400, detail="Nowe hasło musi różnić się od obecnego.")
    client.password_hash = hash_password(payload.new_password)
    db.commit()
    return MessageOut(message="Hasło zostało zmienione.")


# ══════════════════════════════════════════════════════════════════════════════
# E-MAIL — krok 1: hasło + nowy adres → kod na NOWY adres
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/email/request", response_model=PendingVerificationOut,
             status_code=status.HTTP_202_ACCEPTED, summary="Zmiana e-maila — krok 1: wyślij kod")
def email_request(payload: EmailChangeRequestIn, background_tasks: BackgroundTasks, request: Request,
                  client: Client = Depends(get_current_client), db: Session = Depends(get_db)):
    check_limit(db, request, "account_password", f"client:{client.id}")
    _require_password(client, payload.password)
    if payload.email == client.email.lower():
        raise HTTPException(400, detail="To jest Twój obecny adres e-mail.")
    if _email_taken(payload.email, db):
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Konto z podanym adresem email już istnieje.")

    check_limit(db, request, "account_email", payload.email, mail=True, actor=f"client:{client.id}")
    code = ec.issue(db, ec.CHANGE_EMAIL_CLIENT, payload.email, {"client_id": client.id})
    background_tasks.add_task(
        send_email_change_code_email, payload.email, code, ec.CODE_TTL_MINUTES,
        email_lang_for_phone(client.phone))
    return ec.pending_response(payload.email)


# ── krok 2: kod → dopiero teraz zmieniamy adres ─────────────────────────────

@router.post("/email/confirm", response_model=ClientProfileOut, summary="Zmiana e-maila — krok 2: potwierdź kod")
def email_confirm(payload: VerifyEmailIn, client: Client = Depends(get_current_client),
                  db: Session = Depends(get_db)):
    row = ec.check(db, ec.CHANGE_EMAIL_CLIENT, payload.email, payload.code)
    if ec.load_payload(row).get("client_id") != client.id:
        raise HTTPException(400, detail=ec.INVALID_CODE)
    if _email_taken(payload.email, db):
        db.delete(row)
        db.commit()
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Konto z podanym adresem email już istnieje.")

    client.email = payload.email
    db.delete(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status.HTTP_409_CONFLICT, detail="Konto z podanym adresem email już istnieje.")
    db.refresh(client)
    return client


# ══════════════════════════════════════════════════════════════════════════════
# EKSPORT DANYCH (RODO art. 15 i 20)
# ══════════════════════════════════════════════════════════════════════════════

def _v(x: Any) -> Any:
    return getattr(x, "value", x)


def _iso(dt) -> str | None:
    return dt.isoformat() + "Z" if dt else None       # created_at w bazie = UTC bez strefy


@router.get("/export", summary="Pobierz wszystkie swoje dane (JSON)")
def export_data(client: Client = Depends(get_current_client), db: Session = Depends(get_db)):
    cid = client.id
    now = utcnow()

    reviews = db.query(Review).filter(Review.client_id == cid).order_by(Review.created_at).all()
    orders = (db.query(Order).options(selectinload(Order.items))
              .filter(Order.client_id == cid).order_by(Order.created_at).all())
    reservations = (db.query(Reservation).options(selectinload(Reservation.table))
                    .filter(Reservation.client_id == cid).order_by(Reservation.created_at).all())
    loyalty = db.query(ClientLoyalty).filter(ClientLoyalty.client_id == cid).all()
    txs = (db.query(LoyaltyTransaction).filter(LoyaltyTransaction.client_id == cid)
           .order_by(LoyaltyTransaction.created_at).all())

    cafe_ids = ({r.cafe_id for r in reviews} | {o.cafe_id for o in orders}
                | {r.cafe_id for r in reservations} | {l.cafe_id for l in loyalty}
                | {t.cafe_id for t in txs})
    names = ({c.id: c.cafe_name for c in db.query(Cafe).filter(Cafe.id.in_(cafe_ids)).all()}
             if cafe_ids else {})
    cafe = lambda cid_: names.get(cid_, "Nieznana kawiarnia")  # noqa: E731

    data = {
        "meta": {
            "service": "Caffenacci",
            "exported_at": _iso(now),
            "format": "JSON (UTF-8). Daty w UTC, chyba że zaznaczono inaczej.",
            "note": "Plik zawiera dane osobowe powiązane z Twoim kontem. Nie zawiera skrótu hasła.",
        },
        "account": {
            "id": client.id,
            "full_name": client.full_name,
            "nick": client.nick,
            "email": client.email,
            "phone": client.phone,
            "loyalty_code": client.loyalty_code,
            "country_code": client.country_code,
            "accepted_terms": client.accepted_terms,
            "accepted_privacy": client.accepted_privacy,
            "created_at": _iso(client.created_at),
        },
        "reviews": [
            {"cafe": cafe(r.cafe_id), "nick": r.nick, "rating": r.rating,
             "comment": r.comment, "created_at": _iso(r.created_at)} for r in reviews
        ],
        "orders": [
            {"cafe": cafe(o.cafe_id), "nick": o.client_nick, "comment": o.comment, "pickup_date": o.date,
             "pickup_time": o.start_time, "status": _v(o.status), "cancelled_by": o.cancelled_by,
             "total_value": o.total_value, "currency": o.currency, "created_at": _iso(o.created_at),
             "items": [{"name": i.name, "unit_price": i.price, "quantity": i.quantity} for i in o.items]}
            for o in orders
        ],
        "reservations": [
            {"cafe": cafe(r.cafe_id), "date": r.date, "start_time": r.start_time, "guests": r.guests,
             "name": r.guest_name, "phone": r.guest_phone, "email": r.guest_email,
             "comment": r.comment, "status": _v(r.status), "cancelled_by": r.cancelled_by,
             "owner_note": r.owner_note,
             "table": ({"type": _v(r.table.table_type), "seats": r.table.seats, "label": r.table.label}
                       if r.table else None),
             "created_at": _iso(r.created_at)}
            for r in reservations
        ],
        "loyalty": {
            "balances": [{"cafe": cafe(l.cafe_id), "points": l.points, "stamps": l.stamps,
                          "created_at": _iso(l.created_at)} for l in loyalty],
            "transactions": [{"cafe": cafe(t.cafe_id), "kind": t.kind, "description": t.description,
                              "points_delta": t.points_delta, "stamps_delta": t.stamps_delta,
                              "currency": t.currency, "created_at": _iso(t.created_at)} for t in txs],
        },
    }
    body = json.dumps(data, ensure_ascii=False, indent=2)
    return Response(
        content=body, media_type="application/json; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="caffenacci-dane-{now:%Y%m%d}.json"'},
    )


# ══════════════════════════════════════════════════════════════════════════════
# TRWAŁE USUNIĘCIE KONTA
# ══════════════════════════════════════════════════════════════════════════════

@router.post("/delete", status_code=status.HTTP_204_NO_CONTENT, summary="Trwale usuń konto")
def delete_account(payload: AccountDeleteIn, client: Client = Depends(get_current_client),
                   db: Session = Depends(get_db)):
    _require_password(client, payload.password)
    purge_client(db, client)


def purge_client(db: Session, client: Client):
    cid, email, now = client.id, client.email, utcnow()
    horizon = (now.date() - timedelta(days=1)).isoformat()    # zapas na strefy czasowe kawiarni

    # 1) Opinie — usuwamy (zawierają nick) i przeliczamy średnie kawiarni.
    cafe_ids = [r[0] for r in db.query(Review.cafe_id).filter(Review.client_id == cid).distinct().all()]
    db.query(Review).filter(Review.client_id == cid).delete(synchronize_session=False)
    for c in cafe_ids:
        refresh_review_stats(db, c)

    # 2) Zamówienia: oczekujące anulujemy, wszystkie anonimizujemy (kawiarnia zachowuje historię).
    db.query(Order).filter(Order.client_id == cid, Order.status == OrderStatus.pending).update(
        {Order.status: OrderStatus.cancelled, Order.cancelled_by: "client", Order.updated_at: now},
        synchronize_session=False)
    db.query(Order).filter(Order.client_id == cid).update(
        {Order.client_id: None, Order.client_nick: DELETED_NAME, Order.comment: None}, synchronize_session=False)

    # 3) Rezerwacje: przyszłe anulujemy, wszystkie anonimizujemy.
    db.query(Reservation).filter(
        Reservation.client_id == cid,
        Reservation.status.in_([ReservationStatus.pending, ReservationStatus.confirmed]),
        Reservation.date >= horizon,
    ).update({Reservation.status: ReservationStatus.cancelled, Reservation.cancelled_by: "client",
              Reservation.updated_at: now}, synchronize_session=False)
    db.query(Reservation).filter(Reservation.client_id == cid).update(
        {Reservation.client_id: None, Reservation.guest_name: DELETED_NAME,
         Reservation.guest_phone: None, Reservation.guest_email: None, Reservation.comment: None},
        synchronize_session=False)

    # 4) Lojalność (jawnie — nie polegamy na ON DELETE CASCADE, np. w SQLite) i kody e-mail.
    db.query(LoyaltyTransaction).filter(LoyaltyTransaction.client_id == cid).delete(synchronize_session=False)
    db.query(ClientLoyalty).filter(ClientLoyalty.client_id == cid).delete(synchronize_session=False)
    db.query(EmailChallenge).filter(EmailChallenge.email == email.lower()).delete(synchronize_session=False)

    # 5) Samo konto.
    db.delete(client)
    db.commit()

    for c in cafe_ids:           # po commicie; zbiorcze delete() omija siatkę bezpieczeństwa page_cache
        invalidate_cafe(c)
