# Cache Cloudflare dla obrazów

Reguła z `cloudflare-image-cache-rule.json` kwalifikuje żądania GET i HEAD pod
`/profile/logo/`, `/profile/gallery/`, `/profile/og/`, `/news/image/` oraz
`/assets/` do cache. Ustawienia TTL pozostają domyślne i respektują
`Cache-Control` origin. Domyślny klucz Cloudflare zawiera query string, dzięki
czemu wersje `v` i rozmiary `w` mają osobne wpisy. Sprawdź, czy inne reguły
strefy nie nadpisują tych ustawień lub nie pomijają parametrów w kluczu.

Podgląd reguły

```powershell
python scripts/apply-cloudflare-image-cache.py
```

Wdrożenie wymaga strefy z włączonym proxy oraz tokenu z uprawnieniem
`Cache Settings Write` dla tej strefy. Ustaw zmienne środowiskowe
`CLOUDFLARE_ZONE_ID` i `CLOUDFLARE_API_TOKEN` w bezpiecznym środowisku, a następnie
uruchom

```powershell
python scripts/apply-cloudflare-image-cache.py --apply
```

Skrypt dodaje regułę na końcu istniejącego rulesetu lub aktualizuje regułę
o tym samym `ref`. Gdy ruleset nie istnieje, tworzy go. Nie usuwa innych reguł.
Reguła obejmuje wskazane ścieżki we wszystkich hostach strefy.

Po wdrożeniu wykonaj dwukrotnie GET na istniejącym, wersjonowanym adresie
obrazu przez publiczny host API. Sprawdź nagłówki `CF-Cache-Status` i
`Cache-Control`. Przy kolejnym żądaniu z tego samego węzła oczekiwany jest
`HIT`, jeśli odpowiedź jest cacheowalna. Osobno sprawdź wariant `w`.
