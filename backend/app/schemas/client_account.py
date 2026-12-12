from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, EmailStr, field_validator

from app.core.validators import normalize_phone, validate_password


class EmailChangeRequestIn(BaseModel):
    # Pole celowo nazywa się "email" — apiDetail.ts mapuje błędy z loc="email" na czytelny komunikat.
    email: EmailStr
    password: str

    @field_validator("email")
    @classmethod
    def _lower(cls, v: str) -> str:
        return v.lower()


class PasswordChangeIn(BaseModel):
    current_password: str
    new_password: str

    @field_validator("new_password")
    @classmethod
    def _pwd(cls, v: str) -> str:
        v = validate_password(v)
        if len(v.encode()) > 72:
            raise ValueError("Hasło jest zbyt długie (maksymalnie 72 bajty).")
        return v


class PhoneUpdateIn(BaseModel):
    phone: Optional[str] = None      # None / "" = usunięcie numeru

    @field_validator("phone")
    @classmethod
    def _phone(cls, v: Optional[str]) -> Optional[str]:
        if v is None or not v.strip():
            return None
        return normalize_phone(v.strip())


class AccountDeleteIn(BaseModel):
    password: str