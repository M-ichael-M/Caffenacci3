from pathlib import Path
def patch(f, old, new):
    p = Path(__file__).parent / f; s = p.read_text(encoding="utf-8")
    if new in s: return
    assert old in s, f"{f}: nie znaleziono {old!r}"
    p.write_text(s.replace(old, new, 1), encoding="utf-8"); print("OK", f)
patch("app/models/__init__.py", "__all__ =", "from app.models.moderation import Block, Report, AdminLog\n__all__ =")
patch("main.py", "if settings.app_gzip_enabled:", "from app.core.blocking import block_guard\nfrom app.routers import reports\napp.middleware(\"http\")(block_guard)\napp.include_router(reports.router)\n\nif settings.app_gzip_enabled:")
patch("app/core/access.py", "from app.models.site import CafeSite", "from app.models.site import CafeSite\nfrom app.models.moderation import Block")
patch("app/core/access.py", "CafeSite.is_published.is_(True), has_access)", "CafeSite.is_published.is_(True), has_access,\n               CafeSite.cafe_id.notin_(select(Block.target_id).where(Block.kind.in_((\"cafe\", \"publish\")))))")
patch("app/routers/site.py", "    return reasons\n", "    from app.models.moderation import Block\n    if db.get(Block, (\"publish\", cafe.id)):\n        reasons.append(\"Publikacja zablokowana przez administratora.\")\n    return reasons\n")
patch("app/routers/client_account.py", "    cid, email, now = client.id, client.email, utcnow()", "    purge_client(db, client)\n\n\ndef purge_client(db: Session, client: Client):\n    cid, email, now = client.id, client.email, utcnow()")
