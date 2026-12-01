from __future__ import annotations

from pydantic import BaseModel, EmailStr, Field, field_validator

from app.core.validators import validate_password


class EmailIn(BaseModel):
    email: EmailStr

    @field_validator("email")
    @classmethod
    def _lower(cls, v: str) -> str:
        return v.lower()


class VerifyEmailIn(EmailIn):
    code: str = Field(..., pattern=r"^\d{6}$")

    @field_validator("code", mode="before")
    @classmethod
    def _strip(cls, v):
        return "".join(str(v).split())      # "123 456" wklejone z maila też przejdzie


class PasswordResetConfirmIn(VerifyEmailIn):
    new_password: str

    @field_validator("new_password")
    @classmethod
    def _pwd(cls, v: str) -> str:
        return validate_password(v)


class PendingVerificationOut(BaseModel):
    email: str
    message: str = "Wysłaliśmy kod weryfikacyjny na podany adres e-mail."
    expires_in_seconds: int
    resend_after_seconds: int


class MessageOut(BaseModel):
    message: str