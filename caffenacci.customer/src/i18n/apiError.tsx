import { detailMessages } from '../utils/apiDetail'
import type { TFunction } from './system'

// Polski komunikat z backendu → klucz słownika (system/pl.json, system/en.json).
const API_ERRORS: Record<string, string> = {
  'Nieprawidłowy email lub hasło.': 'api.invalid_credentials',
  'Konto z podanym adresem email już istnieje.': 'api.email_taken',
  'Konto z podanym adresem email lub nickiem już istnieje.': 'api.account_exists',
  'Ten nick jest już zajęty. Wybierz inny.': 'api.nick_taken',
  'Nick musi mieć od 3 do 40 znaków.': 'api.nick_length',
  'Nick może zawierać tylko litery, cyfry, kropki i podkreślenia.': 'api.nick_chars',
  'Imię i nazwisko musi mieć od 2 do 150 znaków.': 'api.full_name',
  'Podaj prawidłowy adres e-mail.': 'api.email_invalid',
  'Podaj numer telefonu w formacie międzynarodowym, np. +48123456789.': 'api.phone',
  'Hasło musi mieć co najmniej 8 znaków, wielką i małą literę, cyfrę oraz znak specjalny.': 'api.password_weak',
  'Hasło jest zbyt długie (maksymalnie 72 bajty).': 'api.password_long',
  'Hasła nie są identyczne.': 'api.password_mismatch',
  'Akceptacja regulaminu jest wymagana.': 'api.terms',
  'Akceptacja polityki prywatności jest wymagana.': 'api.privacy',
  'Nieprawidłowy lub wygasły kod. Sprawdź go albo poproś o nowy.': 'api.code_invalid',
  'Zbyt wiele błędnych prób. Poproś o nowy kod.': 'api.code_too_many',
  'Brak oczekującej rejestracji dla tego adresu. Wypełnij formularz ponownie.': 'api.no_pending',
  'Ten nick został w międzyczasie zajęty. Zarejestruj się ponownie z innym nickiem.': 'api.nick_taken_meanwhile',
  'Obecne hasło jest nieprawidłowe.': 'api.wrong_password',
  'Nowe hasło musi różnić się od obecnego.': 'api.same_password',
  'To jest Twój obecny adres e-mail.': 'api.same_email',
  'Podaj liczbę gości od 1 do 50.': 'api.guests_range',
  'Kawiarnia nie istnieje.': 'api.cafe_missing',
  'Ta strona nie jest obecnie publicznie dostępna.': 'api.page_unavailable',
  'Nieprawidłowa data lub godzina rezerwacji.': 'api.res_datetime',
  'Nie można rezerwować w przeszłości.': 'api.res_past',
  'Rezerwacje można składać maksymalnie 30 dni do przodu.': 'api.res_date_limit',
  'Nie można rezerwować na bieżącą ani wcześniejszą godzinę — wybierz późniejszy termin.': 'api.res_future',
  'W tym dniu kawiarnia jest zamknięta.': 'api.res_closed',
  'Stolik jest już zajęty w tym terminie.': 'api.table_busy',
  'Masz już rezerwację w tej kawiarni na ten dzień.': 'api.res_duplicate',
  'Brak wolnego stolika tego typu w tym terminie.': 'api.table_unavailable',
  'Ta kawiarnia nie przyjmuje rezerwacji online.': 'api.res_disabled',
  'Ta kawiarnia nie obsługuje rezerwacji w trybie zaawansowanym.': 'api.res_mode',
  'Wybrany stolik nie istnieje.': 'api.table_missing',
  'Rezerwacja nie istnieje.': 'api.res_missing',
  'Ta rezerwacja jest już anulowana.': 'api.res_cancelled',
  'Rezerwacja ma już zmieniony status.': 'api.res_status',
  'Nie można zamawiać na przeszłą datę.': 'api.order_past',
  'Zamówienia można składać maksymalnie 3 dni do przodu.': 'api.order_date_limit',
  'Kawiarnia jest zamknięta w wybranym dniu.': 'api.order_closed',
  'Kawiarnia jest czynna zbyt krótko w tym dniu, aby przyjąć zamówienie.': 'api.order_short_hours',
  'Na dzisiaj nie można już złożyć zamówienia — wybierz inną datę.': 'api.order_today',
  'Każda pozycja zamówienia musi pochodzić z menu.': 'api.order_menu',
  'Pozycja nie istnieje w menu tej kawiarni.': 'api.order_item_missing',
  'Ta pozycja jest obecnie niedostępna.': 'api.order_item_unavailable',
  'Wybrany wariant nie jest już dostępny.': 'api.variant_gone',
  'Ta kawiarnia nie przyjmuje zamówień online.': 'api.order_disabled',
  'Zamówienie może zawierać maksymalnie 20 sztuk.': 'menu.order_limit',
  'Masz już 3 aktywne zamówienia w tej kawiarni.': 'api.order_active_limit',
  'Zamówienie nie istnieje.': 'api.order_missing',
  'Zamówienie ma już zmieniony status.': 'api.order_status',
  'Dodałeś już opinię o tej kawiarni.': 'api.review_duplicate',
  'Opinia nie istnieje.': 'api.review_missing',
  'Nie możesz edytować tej opinii.': 'api.review_edit',
  'Nie możesz usunąć tej opinii.': 'api.review_delete',
}

/** Tłumaczy `detail` z API (string albo tablica 422) na język bieżącego słownika. */
export function apiErrorText(detail: unknown, t: TFunction, fallbackKey: string): string {
  const msgs = detailMessages(detail)
  if (msgs.length === 0) return t(fallbackKey)
  return msgs.map(m => {
    if (API_ERRORS[m]) return t(API_ERRORS[m])
    const patterns: [RegExp, string][] = [
      [/^Wybierz wariant pozycji „(.+)”\.$/, 'api.variant_required'],
      [/^Godzina poza zakresem pracy \((.+)\)\.$/, 'api.res_hours'],
      [/^Za mało wolnych miejsc przy stole \((\d+) total\)\.$/, 'api.table_capacity'],
      [/^Stolik ma tylko (\d+) miejsc\.$/, 'api.table_seats'],
      [/^Rezerwację można anulować najpóźniej (\d+) minut przed jej terminem\.$/, 'api.res_cancel_deadline'],
      [/^Zamówienie można anulować najpóźniej (\d+) minut przed godziną odbioru\.$/, 'api.order_cancel_deadline'],
      [/^Na dzisiaj najwcześniejsza możliwa godzina odbioru to (\d{2}:\d{2})\.$/, 'api.order_earliest'],
    ]
    for (const [pattern, key] of patterns) {
      const match = m.match(pattern)
      if (match) return t(key, { value: match[1] })
    }
    if (/^Zamówienia na ten dzień przyjmujemy .+\.$/.test(m)) {
      const ranges = m.match(/\d{2}:\d{2} do \d{2}:\d{2}/g)
      if (ranges) return t('api.order_hours', { value: ranges.map(r => r.replace(' do ', '–')).join(', ') })
    }
    if (/^Zamówienie ma już status '.+' i nie może być anulowane\.$/.test(m)) return t('api.order_status')
    return m
  }).join(' ')
}
