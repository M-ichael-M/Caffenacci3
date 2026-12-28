import uuid

from sqlalchemy import Column, String, Boolean, Integer, ForeignKey, Text, JSON
from app.core.types import ID, Money
from sqlalchemy.orm import relationship

from app.core.database import Base


class MenuSection(Base):
    __tablename__ = "menu_sections"

    id = Column(ID, primary_key=True, default=lambda: str(uuid.uuid4()))
    cafe_id = Column(ID, ForeignKey("cafes.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(150), nullable=False)
    position = Column(Integer, nullable=False, default=0)

    items = relationship(
        "MenuItem",
        back_populates="section",
        cascade="all, delete-orphan",
        order_by="MenuItem.position",
    )


class MenuItem(Base):
    __tablename__ = "menu_items"

    id = Column(ID, primary_key=True, default=lambda: str(uuid.uuid4()))
    section_id = Column(ID, ForeignKey("menu_sections.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Money, nullable=False)
    position = Column(Integer, nullable=False, default=0)

    # Znaczniki
    is_vege = Column(Boolean, nullable=False, default=False)
    is_hot = Column(Boolean, nullable=False, default=False)
    is_unavailable = Column(Boolean, nullable=False, default=False)
    # Klucze alergenów (patrz app/schemas/allergens.py). Pusta lista = brak deklaracji.
    allergens = Column(JSON, nullable=False, default=list, server_default="[]")

    section = relationship("MenuSection", back_populates="items")
    # Gdy są warianty, `price` = cena najtańszego (liczona przy zapisie menu).
    variants = relationship(
        "MenuItemVariant",
        cascade="all, delete-orphan",
        order_by="MenuItemVariant.position",
        lazy="selectin",
    )


class MenuItemVariant(Base):
    __tablename__ = "menu_item_variants"

    id = Column(ID, primary_key=True, default=lambda: str(uuid.uuid4()))
    item_id = Column(ID, ForeignKey("menu_items.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(50), nullable=False)
    price = Column(Money, nullable=False)
    position = Column(Integer, nullable=False, default=0)
