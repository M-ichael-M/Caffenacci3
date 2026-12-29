"""Shared, persistent limits for authentication and email requests."""
import hashlib
import hmac
import ipaddress
import random
import time

from fastapi import HTTPException, Request
from sqlalchemy import case, delete
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.dialects.sqlite import insert as sqlite_insert
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.auth_rate import AuthRateLimit

# Each pair is (maximum requests, window in seconds). Windows start on first use.
POLICIES = {
    "owner_login": ((30, 900), (10, 900)),
    "client_login": ((30, 900), (10, 900)),
    "employee_login": ((30, 900), (10, 900)),
    "register": ((10, 900), (3, 3600)),
    "resend": ((20, 900), (3, 3600)),
    "reset": ((20, 900), (3, 3600)),
    "email_check": ((60, 60), (20, 60)),
    "nick_check": ((60, 60), (20, 60)),
    "code_verify": ((30, 900), (10, 900)),
    "account_email": ((20, 900), (3, 3600)),
    "account_password": ((30, 900), (10, 900)),
}
MAIL_IP = (20, 3600)
MAIL_ACCOUNT = (5, 3600)
MAIL_GLOBAL = (100, 3600)
EMPLOYEE_CAFE = (30, 900)


def client_ip(request: Request) -> str:
    """Use CF's header only when the immediate peer is a configured proxy."""
    peer = request.client.host if request.client else ""
    try:
        address = ipaddress.ip_address(peer)
    except ValueError:
        return "unknown"
    networks = (ipaddress.ip_network(n.strip(), strict=False)
                for n in settings.TRUSTED_CF_PROXY_NETWORKS.split(",") if n.strip())
    if any(address in network for network in networks):
        try:
            return str(ipaddress.ip_address(request.headers.get("cf-connecting-ip", "").strip()))
        except ValueError:
            pass
    return str(address)


def _key(scope: str, value: str) -> str:
    return hmac.new(settings.SECRET_KEY.encode(),
                    f"auth-rate:{scope}:{value.strip().lower()}".encode(),
                    hashlib.sha256).hexdigest()


def check_limit(db: Session, request: Request, action: str, account: str, *,
                mail: bool = False, cafe_code: str | None = None,
                actor: str | None = None) -> None:
    """Reserve all applicable slots atomically per key before processing the request."""
    ip = client_ip(request)
    ip_policy, account_policy = POLICIES[action]
    limits = [(_key(action + ":ip", ip), ip_policy)]
    if action in ("owner_login", "client_login"):
        # Limit konta obejmuje również próby z wielu adresów IP.
        limits += [(_key(action + ":account", f"{account}|{ip}"), account_policy),
                   (_key(action + ":global", account), account_policy)]
    else:
        limits.append((_key(action + ":account", account), account_policy))
    if mail:
        limits.extend([
            (_key("mail:ip", ip), MAIL_IP),
            (_key("mail:account", account), MAIL_ACCOUNT),
        ])
    if cafe_code is not None:
        limits.append((_key("employee:cafe", cafe_code), EMPLOYEE_CAFE))
    if actor is not None:
        limits.append((_key("mail:actor", actor), (10, 3600)))

    now = int(time.time())
    table = AuthRateLimit.__table__
    insert = sqlite_insert if db.get_bind().dialect.name == "sqlite" else pg_insert
    def reserve(key: str, policy: tuple[int, int]) -> int:
        maximum, seconds = policy
        stmt = insert(table).values(key=key, count=1, reset_at=now + seconds)
        expired = table.c.reset_at <= now
        stmt = stmt.on_conflict_do_update(
            index_elements=[table.c.key],
            set_={"count": case((expired, 1), else_=table.c.count + 1),
                  "reset_at": case((expired, now + seconds), else_=table.c.reset_at)},
            where=expired | (table.c.count < maximum),
        ).returning(table.c.reset_at)
        if db.execute(stmt).first() is not None:
            return 0
        reset = db.execute(table.select().with_only_columns(table.c.reset_at)
                           .where(table.c.key == key)).scalar_one()
        return max(1, reset - now)

    retry = 0
    try:
        # Stable ordering avoids deadlocks when concurrent requests share keys.
        for key, policy in sorted(limits):
            retry = max(retry, reserve(key, policy))
        # Rejected requests must not exhaust the shared mail budget.
        if mail and not retry:
            retry = reserve(_key("mail:global", "all"), MAIL_GLOBAL)
        if random.randrange(100) == 0:
            db.execute(delete(table).where(table.c.reset_at < now - 86400))
        db.commit()
    except Exception:
        db.rollback()
        raise
    if retry:
        raise HTTPException(429, detail="Zbyt wiele prób. Spróbuj ponownie później.",
                            headers={"Retry-After": str(retry)})


def clear_login(db: Session, request: Request, action: str, account: str) -> None:
    key = _key(action + ":account", f"{account}|{client_ip(request)}")
    global_key = _key(action + ":global", account)
    db.execute(delete(AuthRateLimit).where(AuthRateLimit.key.in_([key, global_key])))
    db.commit()
