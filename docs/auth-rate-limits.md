# Limity uwierzytelniania

Liczniki są przechowywane w tabeli `auth_rate_limits` we wspólnej bazie
PostgreSQL lub SQLite. Klucze są skrótami HMAC z użyciem `SECRET_KEY`.
Zmiana klucza zeruje efektywnie dotychczasowe limity. Liczone są żądania,
również udane. Okno zaczyna się przy pierwszym żądaniu. Odpowiedź 429
zawiera nagłówek `Retry-After` w sekundach.

| Operacja | IP | Konto / identyfikator |
|---|---|---|
| Logowanie klienta, właściciela, pracownika | 30 / 15 min na rodzaj | 10 / 15 min |
| Rejestracja | 10 / 15 min | 3 / godz. |
| Ponowne wysłanie kodu | 20 / 15 min | 3 / godz. |
| Reset hasła | 20 / 15 min | 3 / godz. |
| Sprawdzenie e-maila lub nicku | 60 / min | 20 / min |
| Potwierdzenie kodu rejestracji lub resetu | 30 / 15 min | 10 / 15 min |

Pracownik jest identyfikowany parą kodów kawiarni i pracownika. Dodatkowy
limit kodu kawiarni wynosi 30 / 15 min. Adres e-mail jest normalizowany
przez usunięcie skrajnych spacji i zamianę na małe litery.
Żądania wysyłki kodów mają wspólny limit 20 / godz. na IP, 5 / godz.
na adres i 100 / godz. globalnie. Obejmuje to również próby dla
nieistniejących adresów. Wysyłka zaproszeń pracowników i zmiany adresu
korzysta z tego samego budżetu. Zalogowany właściciel lub klient ma
również limit 10 / godz. na żądania wysyłki. Istniejący odstęp 60 s
między wysyłkami danego rodzaju pozostaje aktywny.

## Wdrożenie

1. Wykonaj `alembic upgrade head` w katalogu backendu przed uruchomieniem
   nowej wersji.
2. Uruchom Uvicorn z `--no-proxy-headers`. Aplikacja musi otrzymać
   rzeczywisty adres bezpośredniego połączenia, aby nie ufać
   `X-Forwarded-For`.
3. Ustaw `TRUSTED_CF_PROXY_NETWORKS` na adresy bezpośrednich, zaufanych
   proxy w formacie CIDR, rozdzielone przecinkami. Domyślne wartości
   to adresy loopback dla lokalnego tunelu. Pusta wartość wyłącza
   zaufanie do nagłówka Cloudflare. Przy braku poprawnego nagłówka
   używany jest adres połączenia.
4. Ogranicz dostęp do originu do zaufanego proxy lub tunelu. Proxy musi
   przekazywać nagłówek Cloudflare wyłącznie z uwierzytelnionego ruchu
   Cloudflare. Przy bezpośrednim dostępie do originu nagłówek może zostać
   podrobiony. Zobacz
   [dokumentację Cloudflare](https://developers.cloudflare.com/dns/proxy-status/use-cases/).
