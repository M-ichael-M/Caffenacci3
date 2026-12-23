"""Uruchom z głównego katalogu repozytorium: python popraw_mobile.py
Zapisuje zmiany tylko, gdy wszystkie fragmenty pasują dokładnie raz."""
import re, sys
from pathlib import Path

B = Path("mobile.company/Caffenacci/app/src/main/java/com/example/caffenacci")
files, errors = {}, []

def r(f, old, new):
    if f not in files: files[f] = (B / f).read_text(encoding="utf-8")
    rx = r"\s*".join(map(re.escape, old.split()))
    files[f], n = re.subn(rx, lambda m: new, files[f])
    if n != 1: errors.append(f"{f}: {n}x {old[:60]!r}")

D, U = "data/remote/dto/", "ui/"
ERR = "com.example.caffenacci.data.remote.apiErrorMessage"
MONEY = "com.example.caffenacci.ui.money"
DATE = "com.example.caffenacci.ui.reservations"

# API: waluta, strefa, alergeny, anulowanie rezerwacji, filtry list
r(D+"EmployeeDto.kt", "val reservations_enabled: Boolean,", 'val reservations_enabled: Boolean,\n    val time_zone: String = "Europe/Warsaw",\n    val currency: String = "PLN",')
r(D+"OrderDto.kt", "val total_value: Double,", 'val total_value: Double,\n    val currency: String = "PLN",')
r(D+"MenuDto.kt", "val is_unavailable: Boolean,", "val is_unavailable: Boolean,\n    val allergens: List<String> = emptyList(),")
A = "data/remote/ApiService.kt"
r(A, '@Query("status") status: String? = null): OrderListDto', '@Query("status") status: String? = null, @Query("date_from") from: String? = null): OrderListDto')
r(A, '@Query("status") status: String? = null, ): ReservationListDto', '@Query("status") status: String? = null,\n        @Query("date_from") from: String? = null,\n    ): ReservationListDto')
r(A, '@DELETE("reservations/{id}")', '@POST("reservations/{id}/cancel")')

# Sesja: brak sieci nie wylogowuje
V = U+"ApiViewModel.kt"
r(V, "data object LoggedOut : SessionState", "data object LoggedOut : SessionState\n    data object Offline : SessionState")
r(V, "// token invalid / access revoked / network — send back to login repository.logout()",
  "val code = (e as? retrofit2.HttpException)?.code()\n            if (code != 401 && code != 403 && code != 404) { _state.value = SessionState.Offline; return }\n            repository.logout()")
r("MainActivity.kt", "is SessionState.LoggedOut -> LoginScreen(", '''is SessionState.Offline -> androidx.compose.foundation.layout.Column(
                        Modifier.fillMaxSize(),
                        verticalArrangement = androidx.compose.foundation.layout.Arrangement.Center,
                        horizontalAlignment = Alignment.CenterHorizontally,
                    ) {
                        androidx.compose.material3.Text("Brak połączenia z serwerem")
                        androidx.compose.material3.Button(onClick = { appViewModel.retryVerify() }) { androidx.compose.material3.Text("Spróbuj ponownie") }
                        androidx.compose.material3.TextButton(onClick = { appViewModel.logout() }) { androidx.compose.material3.Text("Wyloguj") }
                    }
                    is SessionState.LoggedOut -> LoginScreen(''')
r(U+"main/MainScreen.kt", 'val auth = "Bearer $token"', 'val auth = "Bearer $token"\n    com.example.caffenacci.ui.cafeCurrency = info.currency\n    com.example.caffenacci.ui.reservations.cafeZone = java.util.TimeZone.getTimeZone(info.time_zone)')

# Daty i liczby
F = U+"reservations/ReservationFormat.kt"
r(F, "fun todayString(): String = isoDate().format(Date())", "var cafeZone: TimeZone = TimeZone.getDefault()\n\nfun todayString(): String = isoDate().apply { timeZone = cafeZone }.format(Date())")
r(F, "n in 2..4 ->", "n % 10 in 2..4 && n % 100 !in 12..14 ->")

# Komunikaty błędów z serwera zamiast "HTTP 400"
for f, msg in [("login/LoginViewModel.kt", "Nie udało się zalogować."), ("menu/MenuViewModel.kt", "Błąd wczytywania menu."),
               ("menu/MenuViewModel.kt", "Błąd zapisu."), ("loyalty/LoyaltyViewModel.kt", "Nie znaleziono użytkownika."),
               ("loyalty/LoyaltyViewModel.kt", "Błąd operacji.")]:
    r(U+f, f'e.message ?: "{msg}"', f'{ERR}(e, "{msg}")')

# Listy: osobno oczekujące i historia z 30 dni; ciche odświeżanie
for f, get, res in [("orders/OrdersViewModel.kt", "getOrders", "orders"), ("reservations/ReservationsViewModel.kt", "getReservations", "reservations")]:
    r(U+f, f"val all = api.{get}(auth).{res}", f'val all = api.{get}(auth, status = "pending").{res} +\n                api.{get}(auth, from = {DATE}.shiftDate({DATE}.todayString(), -30)).{res}.filter {{ it.status != "pending" }}')
    r(U+f, "fun load(api: ApiService, auth: String) {", "fun load(api: ApiService, auth: String, silent: Boolean = false) {")
    r(U+f, "it.copy(loading = true, error = null)", "it.copy(loading = !silent, error = null)")
for f in ["orders/OrdersScreen.kt", "reservations/ReservationsScreen.kt"]:
    r(U+f, "LaunchedEffect(Unit) { viewModel.load(api, auth) }", "LaunchedEffect(Unit) {\n        viewModel.load(api, auth)\n        while (true) { kotlinx.coroutines.delay(30_000); viewModel.load(api, auth, silent = true) }\n    }")
for f in ["orders/OrdersScreen.kt", "menu/MenuScreen.kt"]:
    r(U+f, "if (state.loading) {", "state.error?.let { Text(it, color = MaterialTheme.colorScheme.error) }\n        if (state.loading) {")

# Zamówienia: waluta i czytelność
O = U+"orders/OrdersScreen.kt"
r(O, '"%.2f zł".format(order.total_value),', f"{MONEY}(order.total_value, order.currency),")
r(O, '"${order.date} ${order.start_time}", style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant',
  f'"${{{DATE}.formatDateShort(order.date)}}, ${{order.start_time}}", style = MaterialTheme.typography.titleMedium')
r(O, 'Text("${it.quantity}× ${it.name}", style = MaterialTheme.typography.bodyMedium)', 'Text("${it.quantity}× ${it.name}", style = MaterialTheme.typography.bodyLarge)')
r(O, '"Status: ${order.status}",', 'if (order.status == "completed") "Zrealizowane" else "Anulowane",')

# Menu i lojalność
r(U+"menu/MenuScreen.kt", '"%.2f zł".format(menuItem.price),', f"{MONEY}(menuItem.price) + com.example.caffenacci.ui.allergenLine(menuItem.allergens),")
L = U+"loyalty/LoyaltyScreen.kt"
r(L, 'label = { Text("Kwota transakcji (zł)") },', 'label = { Text("Kwota (${com.example.caffenacci.ui.cafeCurrency})") },\n                                keyboardOptions = androidx.compose.foundation.text.KeyboardOptions(keyboardType = androidx.compose.ui.text.input.KeyboardType.Decimal),')

# Rezerwacje: anulowanie i wpisywanie godziny
S = U+"reservations/ReservationsScreen.kt"
r(S, 'IconButton(onClick = onDelete) { Icon(Icons.Filled.Delete, contentDescription = "Usuń z historii"', 'if (confirmed) IconButton(onClick = onDelete) {\n                Icon(Icons.Filled.Delete, contentDescription = "Anuluj rezerwację"')
r(S, 'title = { Text("Usunąć rezerwację?") },', 'title = { Text("Anulować rezerwację?") },')
r(S, ') { Text("Usuń") } }, dismissButton = { TextButton(onClick = { deleting = null }) { Text("Anuluj") } },',
  ') { Text("Anuluj rezerwację") }\n            },\n            dismissButton = { TextButton(onClick = { deleting = null }) { Text("Wróć") } },')
r(S, 'contentDescription = "Usuń rezerwację"', 'contentDescription = "Anuluj rezerwację"')
r(S, 'label = { Text("Godzina (HH:MM)") }, singleLine = true, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),',
  'label = { Text("Godzina (HH:MM)") }, singleLine = true,')

if errors: sys.exit("Nic nie zapisano. Niepasujące fragmenty:\n" + "\n".join(errors))
for f, t in files.items(): (B / f).write_text(t, encoding="utf-8")
(B / "ui/Format.kt").write_text('''package com.example.caffenacci.ui

var cafeCurrency = "PLN"

fun money(value: Double, currency: String = cafeCurrency): String {
    val digits = if (currency in setOf("ISK", "JPY", "KRW", "VND", "CLP", "KHR", "IDR", "COP", "HUF")) 0 else 2
    val label = if (currency == "PLN") "zł" else currency
    return "%.${digits}f %s".format(value, label)
}

private val ALLERGENS = mapOf(
    "gluten" to "gluten", "crustaceans" to "skorupiaki", "eggs" to "jaja", "fish" to "ryby",
    "peanuts" to "orzeszki ziemne", "soy" to "soja", "milk" to "mleko", "nuts" to "orzechy",
    "celery" to "seler", "mustard" to "gorczyca", "sesame" to "sezam", "sulphites" to "siarczyny",
    "lupin" to "łubin", "molluscs" to "mięczaki",
)

fun allergenLine(keys: List<String>): String =
    if (keys.isEmpty()) "" else "\\nAlergeny: " + keys.joinToString { ALLERGENS[it] ?: it }
''', encoding="utf-8")
print("Zmieniono plików:", len(files) + 1)
