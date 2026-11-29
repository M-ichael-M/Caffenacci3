from datetime import datetime, timezone


def utcnow() -> datetime:
    """Return current UTC time as a naive datetime (matches DB TIMESTAMP WITHOUT TIME ZONE)."""
    return datetime.now(timezone.utc).replace(tzinfo=None)
