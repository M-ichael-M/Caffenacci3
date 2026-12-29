"""Limit rozmiaru żądań, limit zapytań na IP (pamięć procesu) i nagłówki bezpieczeństwa."""
import time

from starlette.datastructures import MutableHeaders
from starlette.requests import Request
from starlette.responses import JSONResponse

from app.core.auth_rate import client_ip
from app.core.config import settings

MB = 1024 * 1024
UPLOAD_PATHS = ("/profile/logo", "/profile/gallery", "/news", "/i18n/upload")
READ_PER_MIN, WRITE_PER_MIN = 600, 90
_hits: dict[tuple[str, bool], int] = {}
_window = 0


def _limited(ip: str, write: bool) -> bool:
    global _window
    window = int(time.time() // 60)
    if window != _window:
        _hits.clear()
        _window = window
    key = (ip, write)
    _hits[key] = _hits.get(key, 0) + 1
    return _hits[key] > (WRITE_PER_MIN if write else READ_PER_MIN)


class _TooLarge(Exception):
    pass


class HardeningMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        request = Request(scope)
        path, method = scope["path"], scope["method"]
        write = method not in ("GET", "HEAD", "OPTIONS")
        if method != "OPTIONS" and _limited(client_ip(request), write):
            return await JSONResponse({"detail": "Zbyt wiele żądań."}, 429,
                                      {"Retry-After": "60"})(scope, receive, send)

        limit = 12 * MB if path.rstrip("/") in UPLOAD_PATHS else 1 * MB
        length = request.headers.get("content-length", "")
        too_large = JSONResponse({"detail": "Żądanie jest zbyt duże."}, 413)
        if length.isdigit() and int(length) > limit:
            return await too_large(scope, receive, send)

        # Treść czytamy tutaj, żeby limit działał też bez Content-Length (chunked).
        chunks, size, more = [], 0, write
        while more:
            message = await receive()
            if message["type"] != "http.request":
                return
            size += len(message.get("body", b""))
            if size > limit:
                return await too_large(scope, receive, send)
            chunks.append(message.get("body", b""))
            more = message.get("more_body", False)
        sent = False

        async def replay():
            nonlocal sent
            if write and not sent:
                sent = True
                return {"type": "http.request", "body": b"".join(chunks), "more_body": False}
            return await receive()

        async def secure_send(message):
            if message["type"] == "http.response.start":
                h = MutableHeaders(scope=message)
                h["X-Content-Type-Options"] = "nosniff"
                h["Referrer-Policy"] = "strict-origin-when-cross-origin"
                if settings.is_production:
                    h["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
                kind = h.get("content-type", "")
                if "application/json" in kind:
                    h["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
                elif "text/html" in kind and not path.startswith(("/docs", "/redoc")):
                    # panel firmy osadza podgląd w iframe, stąd COMPANY_APP_URL
                    h["Content-Security-Policy"] = (
                        f"frame-ancestors 'self' {settings.COMPANY_APP_URL.rstrip('/')}; "
                        "object-src 'none'; base-uri 'self'")
            await send(message)

        await self.app(scope, replay, secure_send)
