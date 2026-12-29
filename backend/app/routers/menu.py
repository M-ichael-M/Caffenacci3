from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session, selectinload

from app.core.auth import get_current_cafe, is_valid_preview_token
from app.core.access import is_site_live
from app.core.database import get_db
from app.core.employee_access import get_current_cafe_id
from app.models.cafe import Cafe
from app.models.menu import MenuSection, MenuItem, MenuItemVariant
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
def get_public_menu(cafe_id: str, request: Request, db: Session = Depends(get_db)):
    if not is_site_live(cafe_id, db) and not is_valid_preview_token(
            request.cookies.get(settings.PREVIEW_COOKIE_NAME), cafe_id, db):
        raise HTTPException(404, detail="Kawiarnia nie istnieje.")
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
    existing_sections = (
        db.query(MenuSection)
        .options(selectinload(MenuSection.items))
        .filter(MenuSection.cafe_id == current_cafe.id)
        .all()
    )
    sections_by_id = {section.id: section for section in existing_sections}
    items_by_id = {item.id: item for section in existing_sections for item in section.items}

    # Validate all references before changing any rows.
    section_ids = [section.id for section in payload.sections if section.id is not None]
    item_ids = [item.id for section in payload.sections for item in section.items if item.id is not None]
    if len(section_ids) != len(set(section_ids)) or len(item_ids) != len(set(item_ids)):
        raise HTTPException(422, detail="Duplicate menu IDs.")
    if any(id_ not in sections_by_id for id_ in section_ids) or any(id_ not in items_by_id for id_ in item_ids):
        raise HTTPException(404, detail="Menu section or item does not exist.")
    for sec_data in payload.sections:
        for item_data in sec_data.items:
            ids = [v.id for v in (item_data.variants or []) if v.id is not None]
            if not ids:
                continue
            known = {v.id for v in items_by_id[item_data.id].variants} if item_data.id else set()
            if len(ids) != len(set(ids)):
                raise HTTPException(422, detail="Duplicate menu IDs.")
            if not set(ids) <= known:
                raise HTTPException(404, detail="Menu variant does not exist.")

    for sec_data in payload.sections:
        section = sections_by_id.get(sec_data.id)
        if section is None:
            section = MenuSection(cafe_id=current_cafe.id)
            db.add(section)
        section.name = sec_data.name
        section.position = sec_data.position
        for item_data in sec_data.items:
            item = items_by_id.get(item_data.id)
            if item is None:
                item = MenuItem()
                db.add(item)
                item.is_unavailable = item_data.is_unavailable if item_data.is_unavailable is not None else False
            elif item_data.is_unavailable is not None:
                item.is_unavailable = item_data.is_unavailable
            item.section = section
            item.name = item_data.name
            item.description = item_data.description
            if item_data.variants is not None:
                current = {v.id: v for v in item.variants}
                variants = []
                for position, data in enumerate(item_data.variants):
                    variant = current.get(data.id) or MenuItemVariant()
                    variant.name = data.name
                    variant.price = round_money(data.price, currency)
                    variant.position = position
                    variants.append(variant)
                item.variants = variants
            item.price = (min(v.price for v in item.variants) if item.variants
                          else round_money(item_data.price, currency))
            item.position = item_data.position
            item.is_vege = item_data.is_vege
            item.is_hot = item_data.is_hot
            item.allergens = item_data.allergens

    # Move retained items before deleting sections with cascading relationships.
    db.flush()
    retained_item_ids = set(item_ids)
    retained_section_ids = set(section_ids)
    for id_, item in items_by_id.items():
        if id_ not in retained_item_ids:
            db.delete(item)
    db.flush()
    for id_, section in sections_by_id.items():
        if id_ not in retained_section_ids:
            db.delete(section)
    db.commit()
    invalidate_cafe(current_cafe.id)
    purge_urls(cafe_page_urls(current_cafe.slug, settings.PUBLIC_SITE_URL))

    sections = (
        db.query(MenuSection)
        .options(selectinload(MenuSection.items))
        .filter(MenuSection.cafe_id == current_cafe.id)
        .order_by(MenuSection.position)
        .populate_existing()
        .all()
    )
    return MenuOut(cafe_id=current_cafe.id, sections=sections)
