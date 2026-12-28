from __future__ import annotations
from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum
from datetime import datetime

MAX_ORDER_DAYS_AHEAD = 3
MAX_ORDER_UNITS = 20
MAX_ACTIVE_ORDERS_PER_CAFE = 3


# ── Enums ──────────────────────────────────────────────────────────────────

class OrderStatusEnum(str, Enum):
    pending   = "pending"
    completed = "completed"
    cancelled = "cancelled"


# ── Ustawienia ─────────────────────────────────────────────────────────────

class OrderSettingsIn(BaseModel):
    enabled: bool = False
    notify_email: Optional[bool] = None


class OrderSettingsOut(BaseModel):
    id:      str
    cafe_id: str
    enabled: bool
    notify_email: bool = False
    model_config = {"from_attributes": True}


# ── Pozycje zamówienia ───────────────────────────────────────────────────

class OrderItemIn(BaseModel):
    menu_item_id: Optional[str] = Field(None, max_length=100)
    variant_id:   Optional[str] = Field(None, max_length=36)
    name:         str   = Field(..., min_length=1, max_length=200)
    price:        float = Field(..., ge=0)
    quantity:     int   = Field(..., ge=1, le=100)


class OrderItemOut(BaseModel):
    id:           str
    menu_item_id: Optional[str]
    name:         str
    price:        float
    quantity:     int
    model_config = {"from_attributes": True}


# ── Zamówienie od zalogowanego klienta (strona kawiarni) ──────────────────
# nick i client_id NIE są przyjmowane z formularza — pochodzą z tokenu JWT,
# żeby nie dało się podszyć pod innego klienta.

class ClientOrderIn(BaseModel):
    date:       str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$")
    start_time: str = Field(..., pattern=r"^\d{2}:\d{2}$")
    items:      List[OrderItemIn] = Field(..., min_length=1, max_length=100)
    comment: Optional[str] = Field(None, max_length=1000)


# ── Zmiana statusu (właściciel) ───────────────────────────────────────────

class OrderStatusUpdate(BaseModel):
    status: OrderStatusEnum  # completed | cancelled
    loyalty_code: Optional[str] = Field(None, max_length=8)
    # True = przy realizacji dolicz też punkty lojalnościowe za to zamówienie
    award_points: bool = False


# ── Output ─────────────────────────────────────────────────────────────────
# Celowo NIE zawiera client_id — ten identyfikator nie jest widoczny
# dla właściciela kawiarni, tylko wykorzystywany wewnętrznie do autoryzacji
# anulowania przez klienta.

class OrderOut(BaseModel):
    id:           str
    cafe_id:      str
    client_nick:  str
    comment: Optional[str] = None
    date:         str
    start_time:   str
    items:        List[OrderItemOut]
    total_value:  float
    currency:     str = "PLN"
    status:       OrderStatusEnum
    cancelled_by: Optional[str]
    created_at:   Optional[datetime]
    points_awarded: Optional[int] = None   # ustawiane tylko w odpowiedzi na "zrealizuj i nalicz punkty"
    model_config = {"from_attributes": True}


class OrderListOut(BaseModel):
    orders: List[OrderOut]
    has_more: bool = False

# ── "Moje zamówienia" — połączony widok klienta (wszystkie kawiarnie) ────

class ClientOrderOut(OrderOut):
    cafe_name: str
    time_zone: Optional[str] = None


class ClientOrderListOut(BaseModel):
    orders: List[ClientOrderOut]
    has_more: bool = False