# Nagłówki frontów

Build każdego frontu generuje `dist/security-headers.conf` z adresami z konfiguracji Vite. Przed buildem produkcyjnym ustaw właściwe `VITE_API_URL`, `VITE_COMPANY_URL` i `VITE_CUSTOMER_URL`. Front admina korzysta z względnego `/api`.

W Nginx skopiuj plik z odpowiedniego builda do:

- Business: `/etc/nginx/snippets/caffenacci-company-security.conf`
- Customer: `/etc/nginx/snippets/caffenacci-customer-security.conf`
- Admin: `/etc/nginx/snippets/caffenacci-admin-security.conf`

Pliki `nginx.conf` są fragmentami bloku `server`. Ustaw w nim właściwy katalog `root` i konfigurację HTTPS. Admin i jego API mają działać wyłącznie lokalnie. W bloku serwera Nginx admina użyj `listen 127.0.0.1` i dostosuj adres upstreamu do lokalnego API. Jeśli lokalizacja zawiera własne `add_header`, dołącz w niej także plik nagłówków, ponieważ Nginx nie dziedziczy wtedy nagłówków z poziomu serwera. Sprawdź konfigurację przez `nginx -t` przed przeładowaniem.

Vite Preview otrzymuje te same nagłówki z konfiguracji. Serwer deweloperski Vite pozostaje bez CSP produkcyjnego ze względu na HMR. Podgląd Customer dopuszcza osadzanie przez skonfigurowany adres Business. Ciasteczko podglądu jest HttpOnly i wymaga zgodnej konfiguracji domen, SameSite i HTTPS po stronie backendu.

Tokeny Business i Customer są przechowywane w localStorage, a sesja Android w DataStore. Wylogowanie usuwa zapisane dane sesji. Tokeny dostępne dla JavaScript pozostają narażone na skutki XSS, dlatego CSP ogranicza wykonywanie skryptów.

## Instalacja na serwerze Linux

Z katalogu głównego projektu, po zbudowaniu frontendu Business z docelowymi adresami HTTPS, skopiuj pliki

```sh
sudo install -D -m 0644 caffenacci.company/dist/security-headers.conf /etc/nginx/snippets/caffenacci-company-security.conf
sudo install -D -m 0644 caffenacci.company/nginx-limits.conf /etc/nginx/conf.d/nginx-limits.conf
sudo nginx -t
```

Plik limitów musi być dołączony w kontekście `http`. Domyślna konfiguracja ufa wyłącznie proxy na loopback. Za Cloudflare Tunnel sprawdź, czy cloudflared łączy się lokalnie. W lokalizacji proxy API nadpisz `CF-Connecting-IP` przez `$remote_addr`, zgodnie z fragmentem `backend/nginx-api.conf`. Backend uruchom z `--host 127.0.0.1 --no-proxy-headers`. Po pomyślnym teście konfiguracji można przeładować Nginx.
