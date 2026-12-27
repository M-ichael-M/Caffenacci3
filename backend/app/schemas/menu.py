from pydantic import BaseModel, Field, field_validator
from typing import List, Optional

from app.schemas.allergens import ALLOWED_ALLERGEN_KEYS, normalize_allergens


# ── Items ──────────────────────────────────────────────────────────────

class MenuItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    price: float = Field(..., ge=0)
    position: int = Field(0, ge=0)
    is_vege: bool = False
    is_hot: bool = False
    is_unavailable: bool = False
    # Opcjonalne, per pozycja. Pusta lista = brak zadeklarowanych alergenów.
    allergens: List[str] = []


class MenuItemIn(MenuItemBase):
    id: Optional[str] = None
    # Omit availability when the editor has not changed it.
    is_unavailable: Optional[bool] = None

    @field_validator("allergens")
    @classmethod
    def validate_allergens(cls, v: List[str]) -> List[str]:
        unknown = sorted(set(v) - ALLOWED_ALLERGEN_KEYS)
        if unknown:
            raise ValueError(f"Nieprawidłowe alergeny: {', '.join(unknown)}")
        return normalize_allergens(v)


class MenuItemOut(MenuItemBase):
    id: str

    model_config = {"from_attributes": True}


# ── Sections ───────────────────────────────────────────────────────────

class MenuSectionIn(BaseModel):
    id: Optional[str] = None
    name: str = Field(..., min_length=1, max_length=150)
    position: int = Field(0, ge=0)
    items: List[MenuItemIn] = []


class MenuSectionOut(BaseModel):
    id: str
    name: str
    position: int
    items: List[MenuItemOut] = []

    model_config = {"from_attributes": True}


# ── Full menu save (replace-all) ───────────────────────────────────────

class MenuSaveIn(BaseModel):
    sections: List[MenuSectionIn]


class MenuOut(BaseModel):
    cafe_id: str
    sections: List[MenuSectionOut]