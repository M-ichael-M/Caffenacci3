from pydantic import BaseModel, Field, field_validator
from typing import List, Optional

from app.schemas.allergens import ALLOWED_ALLERGEN_KEYS, normalize_allergens


MAX_VARIANTS = 6


class MenuVariantIn(BaseModel):
    id: Optional[str] = None
    name: str = Field(..., max_length=50)
    price: float = Field(..., ge=0, allow_inf_nan=False)
    position: int = Field(0, ge=0)

    @field_validator("name")
    @classmethod
    def _name(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Każdy wariant musi mieć nazwę.")
        return v


class MenuVariantOut(BaseModel):
    id: str
    name: str
    price: float
    position: int
    model_config = {"from_attributes": True}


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
    # None = bez zmian (starszy klient nie skasuje wariantów); [] = usuń wszystkie.
    variants: Optional[List[MenuVariantIn]] = None

    @field_validator("variants")
    @classmethod
    def validate_variants(cls, v):
        if v is None:
            return None
        if len(v) > MAX_VARIANTS:
            raise ValueError(f"Produkt może mieć maksymalnie {MAX_VARIANTS} wariantów.")
        if len({x.name.casefold() for x in v}) != len(v):
            raise ValueError("Nazwy wariantów w produkcie muszą być różne.")
        return sorted(v, key=lambda x: x.position)

    @field_validator("allergens")
    @classmethod
    def validate_allergens(cls, v: List[str]) -> List[str]:
        unknown = sorted(set(v) - ALLOWED_ALLERGEN_KEYS)
        if unknown:
            raise ValueError(f"Nieprawidłowe alergeny: {', '.join(unknown)}")
        return normalize_allergens(v)


class MenuItemOut(MenuItemBase):
    id: str
    variants: List[MenuVariantOut] = []

    model_config = {"from_attributes": True}


# ── Sections ───────────────────────────────────────────────────────────

class MenuSectionIn(BaseModel):
    id: Optional[str] = None
    name: str = Field(..., min_length=1, max_length=150)
    position: int = Field(0, ge=0)
    items: List[MenuItemIn] = Field([], max_length=200)


class MenuSectionOut(BaseModel):
    id: str
    name: str
    position: int
    items: List[MenuItemOut] = []

    model_config = {"from_attributes": True}


# ── Full menu save (replace-all) ───────────────────────────────────────

class MenuSaveIn(BaseModel):
    sections: List[MenuSectionIn] = Field(..., max_length=50)


class MenuOut(BaseModel):
    cafe_id: str
    sections: List[MenuSectionOut]