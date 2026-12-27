import pytest
from fastapi import HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.core.database import Base
from app.models.cafe import Cafe
from app.models.menu import MenuItem, MenuSection
from app.routers import menu as routes
from app.schemas.menu import MenuSaveIn


@pytest.fixture
def menu_db(monkeypatch):
    engine = create_engine("sqlite://")
    Base.metadata.create_all(engine, tables=[Cafe.__table__, MenuSection.__table__, MenuItem.__table__])
    monkeypatch.setattr(routes, "cafe_currency", lambda *args: "PLN")
    monkeypatch.setattr(routes, "invalidate_cafe", lambda *args: None)
    monkeypatch.setattr(routes, "purge_urls", lambda *args: None)
    with Session(engine) as db:
        cafe = Cafe(owner_name="Owner", email="cafe@example.com", password_hash="hash",
                    phone="123", cafe_name="Cafe", country="PL", city="Warszawa",
                    street="Street", building_number="1")
        db.add(cafe)
        db.flush()
        section = MenuSection(cafe_id=cafe.id, name="Coffee")
        db.add(section)
        db.flush()
        item = MenuItem(section_id=section.id, name="Espresso", price=10)
        db.add(item)
        db.commit()
        yield db, cafe, section, item
    engine.dispose()


def test_save_keeps_ids_and_staff_availability(menu_db):
    db, cafe, section, item = menu_db
    section_id, item_id = section.id, item.id
    # The editor loaded the item before a staff member marked it unavailable.
    payload = MenuSaveIn(sections=[{"id": section_id, "name": "Coffees", "items": [
        {"id": item_id, "name": "Espresso", "price": 12}
    ]}])
    routes.set_item_availability(item_id, True, cafe.id, db)
    result = routes.save_menu(payload, cafe, db)
    assert result.sections[0].id == section_id
    assert result.sections[0].items[0].id == item_id
    assert result.sections[0].items[0].is_unavailable is True
    assert result.sections[0].items[0].price == 12

    payload.sections[0].items[0].is_unavailable = False
    result = routes.save_menu(payload, cafe, db)
    assert result.sections[0].items[0].is_unavailable is False


def test_move_and_remove_without_recreating_retained_items(menu_db):
    db, cafe, section, item = menu_db
    old_section_id, item_id = section.id, item.id
    result = routes.save_menu(MenuSaveIn(sections=[{"name": "New", "items": [
        {"id": item_id, "name": "Espresso", "price": 10},
        {"name": "Latte", "price": 15}
    ]}]), cafe, db)
    assert result.sections[0].id != old_section_id
    assert {i.id for i in result.sections[0].items} >= {item_id}
    assert db.get(MenuSection, old_section_id) is None
    assert len(result.sections[0].items) == 2


def test_rejects_unknown_and_duplicate_ids_before_changes(menu_db):
    db, cafe, section, item = menu_db
    section_id, item_id = section.id, item.id
    for ids, status in [([item_id, item_id], 422), (["unknown"], 404)]:
        payload = MenuSaveIn(sections=[{"id": section_id, "name": "Changed", "items": [
            {"id": id_, "name": "Coffee", "price": 10} for id_ in ids
        ]}])
        with pytest.raises(HTTPException) as exc:
            routes.save_menu(payload, cafe, db)
        assert exc.value.status_code == status
    assert db.get(MenuSection, section_id).name == "Coffee"
    assert db.get(MenuItem, item_id) is not None
