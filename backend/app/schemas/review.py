from __future__ import annotations
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class ClientReviewIn(BaseModel):
    """Opinia od zalogowanego klienta — nick i client_id pochodzą z tokenu,
    nie z formularza (nie da się podszyć pod inny nick)."""
    rating:  int = Field(..., ge=1, le=5)
    comment: Optional[str] = Field(None, max_length=1000)


class ReviewOut(BaseModel):
    """Celowo NIE zawiera client_id — ten identyfikator nie jest widoczny dla nikogo."""
    id:             str
    nick:           str
    rating:         int
    comment:        Optional[str]
    verified_visit: bool = False
    owner_reply:    Optional[str] = None
    owner_reply_at: Optional[datetime] = None
    created_at:     datetime

    model_config = {"from_attributes": True}


class ReviewListOut(BaseModel):
    reviews:        List[ReviewOut]
    average_rating: float
    count:          int


class ReviewSummaryOut(BaseModel):
    average_rating: float
    count:          int

class ReviewUpdateIn(BaseModel):
    """Edycja własnej opinii przez zalogowanego klienta."""
    rating:  int = Field(..., ge=1, le=5)
    comment: Optional[str] = Field(None, max_length=1000)


class ReviewReplyIn(BaseModel):
    """Odpowiedź właściciela kawiarni na opinię."""
    reply: str = Field(..., min_length=1, max_length=1000)

# ── "Moje opinie" — połączony widok klienta (wszystkie kawiarnie) ────────

class ClientReviewOut(ReviewOut):
    cafe_id: str
    cafe_name: str


class ClientReviewListOut(BaseModel):
    reviews: List[ClientReviewOut]
    has_more: bool = False