from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, selectinload

from app.core.auth import get_current_cafe
from app.core.database import get_db
from app.core.employee_access import get_current_cafe_id
from app.models.cafe import Cafe
from app.models.menu import MenuSection, MenuItem
from app.schemas.menu import MenuSaveIn, MenuOut, MenuSectionOut, MenuItemOut
from app.core.page_cache import invalidate_cafe
from app.core.cache_purge import purge_urls, cafe_page_urls
from app.core.config import settings
from app.core.currency import cafe_currency, round_money

router = APIRouter(prefix="/menu", tags=["menu"])


@router.get("", response_model=MenuOut, summary="Pobierz menu kawiarni")
def get_menu(cafe_id: str = Depends(get_current_cafe_id), db: Session = Depends(get_db)):
    sections = (
        db.query(MenuSection)
        .options(selectinload(MenuSection.items))
        .filter(MenuSection.cafe_id == cafe_id)
        .order_by(MenuSection.position)
        .all()
    )
    return MenuOut(cafe_id=cafe_id, sections=sections)


@router.patch("/items/{item_id}/availability", response_model=MenuItemOut,
              summary="Zaznacz pozycję jako dostępną/niedostępną (właściciel lub pracownik)")
def set_item_availability(
    item_id: str,
    is_unavailable: bool,
    cafe_id: str = Depends(get_current_cafe_id),
    db: Session = Depends(get_db),
):
    item = (
        db.query(MenuItem)
        .join(MenuSection, MenuItem.section_id == MenuSection.id)
        .filter(MenuItem.id == item_id, MenuSection.cafe_id == cafe_id)
        .first()
    )
    if not item:
        raise HTTPException(404, detail="Pozycja menu nie istnieje.")
    item.is_unavailable = is_unavailable
    db.commit()
    invalidate_cafe(cafe_id)
    purge_urls(cafe_page_urls(db.query(Cafe).filter(Cafe.id == cafe_id).first().slug, settings.PUBLIC_SITE_URL))
    db.refresh(item)
    return item


# ══════════════════════════════════════════════════════════════════════════════
# PUBLICZNY ODCZYT MENU — bez logowania, do wygenerowanej strony kawiarni
# ══════════════════════════════════════════════════════════════════════════════

@router.get("/public/{cafe_id}", response_model=MenuOut, summary="Pobierz menu kawiarni (publiczne)")
def get_public_menu(cafe_id: str, db: Session = Depends(get_db)):
    cafe = db.query(Cafe).filter(Cafe.id == cafe_id).first()
    if not cafe:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Kawiarnia nie istnieje.")

    sections = (
        db.query(MenuSection)
        .options(selectinload(MenuSection.items))
        .filter(MenuSection.cafe_id == cafe_id)
        .order_by(MenuSection.position)
        .all()
    )
    return MenuOut(cafe_id=cafe_id, sections=sections)


@router.put("", response_model=MenuOut, summary="Zapisz / zaktualizuj całe menu")
def save_menu(
    payload: MenuSaveIn,
    current_cafe: Cafe = Depends(get_current_cafe),
    db: Session = Depends(get_db),
):
    currency = cafe_currency(current_cafe.id, db)
    # Usuń stare sekcje (kaskadowo usunie też pozycje)
    db.query(MenuSection).filter(MenuSection.cafe_id == current_cafe.id).delete()

    new_sections = []
    for sec_data in payload.sections:
        section = MenuSection(
            cafe_id=current_cafe.id,
            name=sec_data.name,
            position=sec_data.position,
        )
        db.add(section)
        db.flush()  # żeby dostać section.id przed dodaniem items

        for item_data in sec_data.items:
            item = MenuItem(
                section_id=section.id,
                name=item_data.name,
                description=item_data.description,
                price=round_money(item_data.price, currency),
                position=item_data.position,
                is_vege=item_data.is_vege,
                is_hot=item_data.is_hot,
                is_unavailable=item_data.is_unavailable,
                allergens=item_data.allergens,
            )
            db.add(item)

        new_sections.append(section)

    db.commit()
    invalidate_cafe(current_cafe.id)
    purge_urls(cafe_page_urls(current_cafe.slug, settings.PUBLIC_SITE_URL))

    for s in new_sections:
        db.refresh(s)

    # reload with items
    sections = (
        db.query(MenuSection)
        .options(selectinload(MenuSection.items))
        .filter(MenuSection.cafe_id == current_cafe.id)
        .order_by(MenuSection.position)
        .all()
    )
    return MenuOut(cafe_id=current_cafe.id, sections=sections)
