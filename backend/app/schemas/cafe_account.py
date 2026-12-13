from __future__ import annotations

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field, field_validator

REFUND_NOTICE = (
    "Usunięcie konta nie wiąże się ze zwrotem środków za trwającą subskrypcję. "
    "Opłacony okres nie zostanie zwrócony ani przeliczony."
)

DELETE_CONSEQUENCES = [
    "Konto, profil, menu, galeria, aktualności i ustawienia kawiarni zostaną trwale usunięte.",
    "Publiczna strona kawiarni przestanie istnieć, a jej adres (slug) zostanie zwolniony.",
    "Zostaną usunięte opinie gości, zamówienia, rezerwacje, salda i historia programu lojalnościowego.",
    "Pracownicy natychmiast stracą dostęp do aplikacji.",
    "Goście z oczekującymi zamówieniami lub przyszłymi rezerwacjami dostaną e-mail o anulowaniu.",
    "Operacji nie można cofnąć. Przed usunięciem pobierz eksport danych.",
]


class CafeDeleteRequestIn(BaseModel):
    password: str


class CafeDeleteConfirmIn(BaseModel):
    code: str = Field(..., pattern=r"^\d{6}$")
    accept_no_refund: bool

    @field_validator("code", mode="before")
    @classmethod
    def _strip(cls, v):
        return "".join(str(v).split())

    @field_validator("accept_no_refund")
    @classmethod
    def _must_accept(cls, v: bool) -> bool:
        if not v:
            raise ValueError("Potwierdź, że rozumiesz brak zwrotu środków za trwającą subskrypcję.")
        return v


class CafeDeleteInfoOut(BaseModel):
    has_active_access: bool
    subscription_kind: Optional[str] = None   # None | "subscription" | "promo"
    access_until: Optional[datetime] = None
    refund_notice: str = REFUND_NOTICE
    consequences: List[str] = Field(default_factory=lambda: list(DELETE_CONSEQUENCES))