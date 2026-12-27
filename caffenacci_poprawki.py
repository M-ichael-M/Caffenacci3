"""Uruchom w katalogu głównym repo (po commicie): python caffenacci_poprawki.py
Najpierw sprawdza wszystkie fragmenty; jeśli któregoś brakuje, niczego nie zapisuje."""
from pathlib import Path

A = "mobile.company/Caffenacci/app/"
J = A + "src/main/java/com/example/caffenacci/"
B = "backend/app/"
E = []  # (plik, stare, nowe)


def e(f, old, new):
    E.append((f, old, new))


# ── Sesja: brak sieci nie może wylogowywać ──
f = J + "ui/ApiViewModel.kt"
e(f, "data object LoggedOut : SessionState", "data object LoggedOut : SessionState\n    data object Offline : SessionState")
e(f, """            // token invalid / access revoked / network — send back to login
            repository.logout()
            _state.value = SessionState.LoggedOut
""", """            if (e is retrofit2.HttpException && e.code() in listOf(401, 403)) {
                repository.logout()
                _state.value = SessionState.LoggedOut
            } else _state.value = SessionState.Offline
""")
e(J + "MainActivity.kt", "is SessionState.LoggedOut -> LoginScreen(", """is SessionState.Offline -> Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                        androidx.compose.foundation.layout.Column(horizontalAlignment = Alignment.CenterHorizontally) {
                            androidx.compose.material3.Button(onClick = { appViewModel.retryVerify() }) {
                                androidx.compose.material3.Text(tr("Brak połączenia. Spróbuj ponownie", "No connection. Retry"))
                            }
                            androidx.compose.material3.TextButton(onClick = { appViewModel.logout() }) {
                                androidx.compose.material3.Text(tr("Wyloguj", "Sign out"))
                            }
                        }
                    }
                    is SessionState.LoggedOut -> LoginScreen(""")

# ── Kody nie zostają w formularzu po wylogowaniu ──
e(J + "ui/login/LoginViewModel.kt", "onSuccess(url)\n", """_uiState.update { it.copy(cafeCode = "", employeeCode = "") }
                onSuccess(url)
""")

# ── Dane poprzedniej sesji (np. nazwisko klienta) nie zostają w pamięci ekranów ──
f = J + "ui/main/MainScreen.kt"
e(f, "import com.example.caffenacci.R\n", "import com.example.caffenacci.R\nimport androidx.lifecycle.viewmodel.compose.viewModel\n")
for screen, key in (("LoyaltyScreen(api, auth, ", "l"), ("OrdersScreen(api, auth, ", "o"),
                    ("ReservationsScreen(api, auth, ", "r"), ("MenuScreen(api, auth, ", "m")):
    e(f, "-> " + screen, "-> " + screen + f'viewModel = viewModel(key = "{key}$token"), ')

# ── Limit 500 rekordów ukrywałby NOWE zamówienia/rezerwacje ──
f = J + "data/remote/ApiService.kt"
e(f, '@Query("status") status: String? = null): OrderListDto',
  '@Query("status") status: String? = null, @Query("date_from") from: String? = null): OrderListDto')
e(f, '@Query("status") status: String? = null,\n    ): ReservationListDto',
  '@Query("status") status: String? = null,\n        @Query("date_from") from: String? = null,\n    ): ReservationListDto')
e(J + "ui/orders/OrdersViewModel.kt", "val all = api.getOrders(auth).orders",
  """val from = com.example.caffenacci.ui.reservations.shiftDate(com.example.caffenacci.ui.reservations.todayString(), -7)
                val all = (api.getOrders(auth, status = "pending").orders + api.getOrders(auth, from = from).orders).distinctBy { it.id }""")
e(J + "ui/reservations/ReservationsViewModel.kt", "val all = api.getReservations(auth).reservations",
  """val all = (api.getReservations(auth, status = "pending").reservations +
                api.getReservations(auth, from = shiftDate(todayString(), -30)).reservations).distinctBy { it.id }""")

# ── Błędy zamówień były niewidoczne ──
e(J + "ui/orders/OrdersScreen.kt", "val tabTitles =",
  "state.error?.let { Text(it, color = MaterialTheme.colorScheme.error) }\n        val tabTitles =")

# ── Konfiguracja wydania ──
e(A + "src/main/AndroidManifest.xml", 'android:allowBackup="true"', 'android:allowBackup="false"')
e(A + "src/main/res/xml/network_security_config.xml", 'cleartextTrafficPermitted="true"', 'cleartextTrafficPermitted="false"')
f = A + "build.gradle.kts"
e(f, 'applicationId = "com.example.caffenacci"', 'applicationId = "com.caffenacci.business"')
e(f, "enable = false", "enable = true")
e(f, "compose = true\n", "compose = true\n        buildConfig = true\n")
e(J + "data/remote/RetrofitProvider.kt", "level = HttpLoggingInterceptor.Level.BASIC",
  "level = if (com.example.caffenacci.BuildConfig.DEBUG) HttpLoggingInterceptor.Level.BASIC else HttpLoggingInterceptor.Level.NONE")

# ── Backend ──
for f in (B + "routers/employee_auth.py", B + "routers/client_auth.py"):
    e(f, "import random\n", "import secrets\n")
    e(f, "random.choices(", "secrets.SystemRandom().choices(")
e(B + "routers/cafe_profile.py", 'prior = existing_by_id.get(getattr(e, "id", None))\n',
  '''prior = existing_by_id.get(getattr(e, "id", None))
        if prior and (prior.email or "").lower() != (e.email or "").lower():
            prior = None  # nowy e-mail = nowa osoba: stary dostęp wygasa
''')
f = B + "routers/cafe_account.py"
e(f, "from sqlalchemy import select\n", "from sqlalchemy import select\nfrom sqlalchemy.exc import IntegrityError\n")
e(f, '{"client_nick": o.client_nick, ', '{"client_nick": o.client_nick, "comment": o.comment, ')
f = B + "routers/client_account.py"
e(f, '"nick": o.client_nick, ', '"nick": o.client_nick, "comment": o.comment, ')
e(f, "Order.client_nick: DELETED_NAME}", "Order.client_nick: DELETED_NAME, Order.comment: None}")

files, missing = {}, []
for f, old, new in E:
    if f not in files:
        files[f] = Path(f).read_text(encoding="utf-8")
    if old not in files[f]:
        missing.append(f"{f}: {old[:60]!r}")
    files[f] = files[f].replace(old, new, 1)
if missing:
    raise SystemExit("Nic nie zapisano. Nie znaleziono:\n" + "\n".join(missing))
for f, text in files.items():
    Path(f).write_text(text, encoding="utf-8")

# HTTP po LAN tylko w wersji debug
debug = Path(A + "src/debug/res/xml/network_security_config.xml")
debug.parent.mkdir(parents=True, exist_ok=True)
debug.write_text('<?xml version="1.0" encoding="utf-8"?>\n<network-security-config>\n'
                 '    <base-config cleartextTrafficPermitted="true" />\n</network-security-config>\n', encoding="utf-8")
print(f"OK: zmieniono {len(files)} plików")
