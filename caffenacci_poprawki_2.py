"""Uruchom w katalogu głównym repo, PO pierwszym skrypcie: python caffenacci_poprawki_2.py
Jeśli któregoś fragmentu brakuje, nic nie zostaje zapisane."""
from pathlib import Path

A = "mobile.company/Caffenacci/app/src/main/java/com/example/caffenacci/"
B = "backend/app/"
files, missing = {}, []


def load(f):
    if f not in files:
        files[f] = Path(f).read_text(encoding="utf-8")
    return files[f]


def e(f, old, new):
    if old not in load(f):
        missing.append(f"{f}: {old[:60]!r}")
    files[f] = files[f].replace(old, new, 1)


def between(f, start, end, new):
    t = load(f)
    i = t.find(start)
    j = t.find(end, i) if end else len(t)
    if i < 0 or j < 0:
        missing.append(f"{f}: {start[:60]!r}")
    else:
        files[f] = t[:i] + new + t[j:]


# ═══ 1. Powiadomienia ═══
files[A + "data/remote/dto/NotificationDto.kt"] = """package com.example.caffenacci.data.remote.dto

import kotlinx.serialization.Serializable

@Serializable
data class NotificationItemDto(val kind: String, val id: String, val title: String)

@Serializable
data class NotificationPollDto(val pending_orders: Int, val pending_reservations: Int, val items: List<NotificationItemDto>)
"""

files[A + "ui/main/Notifications.kt"] = """package com.example.caffenacci.ui.main

import android.content.Context
import android.media.RingtoneManager
import android.widget.Toast
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalLifecycleOwner
import androidx.compose.ui.platform.LocalView
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.repeatOnLifecycle
import com.example.caffenacci.data.remote.ApiService
import com.example.caffenacci.data.remote.dto.NotificationPollDto
import com.example.caffenacci.tr
import kotlinx.coroutines.delay

private object NotificationPrefs {
    private var version by mutableStateOf(0)
    private fun prefs(c: Context) = c.getSharedPreferences("notifications", Context.MODE_PRIVATE)
    fun get(c: Context, key: String): Boolean { version; return prefs(c).getBoolean(key, true) }
    fun set(c: Context, key: String, value: Boolean) { prefs(c).edit().putBoolean(key, value).apply(); version++ }
}

@Composable
fun NotificationSettings() {
    val context = LocalContext.current
    Column {
        listOf(
            "orders" to tr("Nowe zamówienia", "New orders"),
            "reservations" to tr("Nowe rezerwacje", "New reservations"),
            "sound" to tr("Dźwięk", "Sound"),
            "screen" to tr("Nie wygaszaj ekranu", "Keep screen on"),
        ).forEach { (key, label) ->
            Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                Text(label, Modifier.weight(1f))
                Switch(NotificationPrefs.get(context, key), { NotificationPrefs.set(context, key, it) })
            }
        }
    }
}

@Composable
fun rememberNotificationPoll(api: ApiService, auth: String): NotificationPollDto? {
    val context = LocalContext.current
    val owner = LocalLifecycleOwner.current
    val view = LocalView.current
    var result by remember(auth) { mutableStateOf<NotificationPollDto?>(null) }
    val keepOn = NotificationPrefs.get(context, "screen")
    DisposableEffect(keepOn) {
        view.keepScreenOn = keepOn
        onDispose { view.keepScreenOn = false }
    }
    LaunchedEffect(auth) {
        val seen = mutableSetOf<String>()
        var first = true
        owner.lifecycle.repeatOnLifecycle(Lifecycle.State.STARTED) {
            while (true) {
                try {
                    val r = api.poll(auth)
                    val fresh = r.items.filter { seen.add(it.kind + it.id) }
                        .filter { NotificationPrefs.get(context, if (it.kind == "order") "orders" else "reservations") }
                    if (!first && fresh.isNotEmpty()) {
                        val f = fresh.first()
                        val what = if (f.kind == "order") tr("Nowe zamówienie", "New order") else tr("Nowa rezerwacja", "New reservation")
                        Toast.makeText(context, what + ": " + f.title, Toast.LENGTH_LONG).show()
                        if (NotificationPrefs.get(context, "sound")) {
                            val uri = RingtoneManager.getDefaultUri(RingtoneManager.TYPE_NOTIFICATION)
                            RingtoneManager.getRingtone(context, uri)?.play()
                        }
                    }
                    first = false
                    result = r
                } catch (e: kotlinx.coroutines.CancellationException) {
                    throw e
                } catch (_: Exception) { }
                delay(20_000)
            }
        }
    }
    return result
}

fun NotificationPollDto?.ids(kind: String) = this?.items?.filter { it.kind == kind }?.joinToString { it.id }.orEmpty()

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun TabBadge(count: Int?, content: @Composable () -> Unit) {
    BadgedBox(badge = { if (count != null && count > 0) Badge { Text("$count") } }) { content() }
}
"""

e(A + "data/remote/ApiService.kt", "    // Menu\n", """    @GET("notifications/poll")
    suspend fun poll(@Header("Authorization") auth: String): NotificationPollDto

    // Menu
""")
e(A + "AppLanguage.kt", 'androidx.compose.material3.Text(tr("Język", "Language"))',
  'com.example.caffenacci.ui.main.NotificationSettings()\n                androidx.compose.material3.Text(tr("Język", "Language"))')

f = A + "ui/main/MainScreen.kt"
e(f, 'val auth = "Bearer $token"\n', 'val auth = "Bearer $token"\n    val poll = rememberNotificationPoll(api, auth)\n')
e(f, "label = { Text(tab.label) },",
  "label = { TabBadge(when (tab) { Tab.ORDERS -> poll?.pending_orders; Tab.RESERVATIONS -> poll?.pending_reservations; else -> null }) { Text(tab.label) } },")
e(f, "OrdersScreen(api, auth, ", 'OrdersScreen(api, auth, refresh = poll.ids("order"), ')
e(f, "ReservationsScreen(api, auth, ", 'ReservationsScreen(api, auth, refresh = poll.ids("reservation"), ')
# 4. punkty tylko w trybie punktowym
e(f, "loyaltyEnabled = info.loyalty_enabled,", 'loyaltyEnabled = info.loyalty_enabled && info.loyalty_mode == "points",')

orders = A + "ui/orders/OrdersScreen.kt"
res = A + "ui/reservations/ReservationsScreen.kt"
e(orders, "loyaltyEnabled: Boolean = false,", 'loyaltyEnabled: Boolean = false, refresh: String = "",')
e(res, "fun ReservationsScreen(api: ApiService, auth: String, ", 'fun ReservationsScreen(api: ApiService, auth: String, refresh: String = "", ')
for s in (orders, res):
    e(s, "LaunchedEffect(Unit) { viewModel.load(api, auth) }", "LaunchedEffect(refresh) { viewModel.load(api, auth) }")
e(A + "ui/orders/OrdersViewModel.kt", "loading = true, error = null", "loading = it.pending.isEmpty() && it.history.isEmpty(), error = null")
e(A + "ui/reservations/ReservationsViewModel.kt", "loading = true, error = null", "loading = it.settings == null, error = null")

# ═══ 3. Potwierdzenie anulowania i blokada podwójnego kliknięcia ═══
e(orders, "var completing by remember { mutableStateOf<OrderDto?>(null) }",
  "var completing by remember { mutableStateOf<OrderDto?>(null) }\n    var cancelling by remember { mutableStateOf<OrderDto?>(null) }")
e(orders, "else viewModel.decide(api, auth, order, status)", "else cancelling = order")
e(orders, "    completing?.let { order ->", """    cancelling?.let { order ->
        AlertDialog(
            onDismissRequest = { cancelling = null },
            title = { Text(tr("Anulować zamówienie?", "Cancel order?")) },
            text = { Text("${order.client_nick} · ${order.date} ${order.start_time}") },
            confirmButton = {
                Button(onClick = { cancelling = null; viewModel.decide(api, auth, order, "cancelled") }) {
                    Text(tr("Anuluj zamówienie", "Cancel order"))
                }
            },
            dismissButton = { TextButton(onClick = { cancelling = null }) { Text(tr("Wróć", "Back")) } },
        )
    }
    completing?.let { order ->""")

f = A + "ui/loyalty/LoyaltyViewModel.kt"
between(f, "    private fun act(", None, """    private var busy = false

    private fun act(api: ApiService, auth: String, block: suspend () -> Unit) {
        if (busy) return
        busy = true
        _uiState.update { it.copy(error = null, message = null) }
        viewModelScope.launch {
            try {
                block()
                _uiState.update { it.copy(message = tr("Zapisano.", "Saved.")) }
                // błąd odświeżenia nie może wyglądać jak nieudany zapis
                _uiState.value.lookup?.let { l ->
                    runCatching { api.lookupLoyalty(auth, l.loyalty_code) }
                        .onSuccess { fresh -> _uiState.update { it.copy(lookup = fresh) } }
                }
            } catch (e: Exception) {
                _uiState.update { it.copy(error = com.example.caffenacci.data.remote.apiErrorMessage(e, tr("Błąd operacji.", "Operation failed."))) }
            } finally { busy = false }
        }
    }
}
""")

# ═══ 4. Backend: tryb programu ═══
e(B + "schemas/employee_auth.py", "    reservations_enabled: bool\n", '    reservations_enabled: bool\n    loyalty_mode: str = "points"\n')
auth = B + "routers/employee_auth.py"
e(auth, "reservations_enabled=bool(res_settings and res_settings.enabled),\n",
  'reservations_enabled=bool(res_settings and res_settings.enabled),\n        loyalty_mode=loyalty_settings.mode if loyalty_settings else "points",\n')
e(A + "data/remote/dto/EmployeeDto.kt", "val reservations_enabled: Boolean,\n",
  'val reservations_enabled: Boolean,\n    val loyalty_mode: String = "points",\n')

# ═══ 5. Rezerwacje w trybie prostym ═══
e(res, 'Text(tr("Rezerwacje", "Reservations"), ', 'Text(tr("Rezerwacje", "Reservations"), modifier = Modifier.weight(1f), ')
e(res, "FilledTonalIconButton(onClick = { viewModel.load(api, auth) }) {",
  """if (settings?.enabled == true && settings.mode == "simple") {
                TextButton(onClick = { adding = true }) { Text(tr("+ Dodaj", "+ Add")) }
            }
            FilledTonalIconButton(onClick = { viewModel.load(api, auth) }) {""")
e(res, "Text(formatCreatedAt(r.created_at), style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)\n            }\n",
  """Text(formatCreatedAt(r.created_at), style = MaterialTheme.typography.labelSmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            }
            if (confirmed) IconButton(onClick = onDelete) {
                Icon(Icons.Filled.Delete, contentDescription = tr("Anuluj rezerwację", "Cancel reservation"))
            }
""")
e(res, "var tableId by", 'var day by remember { mutableStateOf(date) }\n    val needsTable = settings.mode == "advanced"\n    var tableId by')
e(res, "val table = settings.tables.find { it.id == tableId }", "val table = settings.tables.find { it.id == tableId }.takeIf { needsTable }")
e(res, 'title = { Text("Nowa rezerwacja (${formatDateShort(date)})") },',
  'title = { Text(tr("Nowa rezerwacja", "New reservation") + if (needsTable) " (${formatDateShort(date)})" else "") },')
e(res, "Box {\n                    OutlinedButton(",
  """if (!needsTable) OutlinedTextField(value = day, onValueChange = { day = it.take(10) },
                    label = { Text(tr("Data (RRRR-MM-DD)", "Date (YYYY-MM-DD)")) }, singleLine = true, modifier = field)
                if (needsTable) Box {
                    OutlinedButton(""")
e(res, "table == null -> tr(", "needsTable && table == null -> tr(")
e(res, 'g > table.seats -> "Stolik ma tylko ${table.seats} miejsc."',
  'table != null && g > table.seats -> tr("Stolik ma tylko ${table.seats} miejsc.", "This table has only ${table.seats} seats.")')
e(res, "if (error == null && table != null && g != null) {", "if (error == null && g != null) {")
e(res, "table_id = table.id, date = date,", "table_id = table?.id, date = if (needsTable) date else day,")
e(A + "data/remote/dto/ReservationDto.kt", "val table_id: String, val date", "val table_id: String? = null, val date")

# ═══ 6. Logowanie do ręcznego wylogowania, kod jednorazowy ═══
e(B + "core/config.py", "EMPLOYEE_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 30", "EMPLOYEE_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 3650")
between(auth, "    if not employee.access_enabled:\n        if not", "    token = create_access_token(",
        """    if not employee.invite_code_expires_at or utcnow() > employee.invite_code_expires_at:
        raise HTTPException(401, detail="Kod zaproszenia wygasł. Poproś właściciela kawiarni o nowe zaproszenie.")
    employee.access_enabled = True
    employee.access_granted_at = utcnow()
    employee.invite_code = None  # kod działa tylko raz
    employee.invite_code_expires_at = None
    db.commit()
    db.refresh(employee)

""")

# ═══ 7. Zwolnienie kamery ═══
e(A + "ui/loyalty/QrScannerDialog.kt", "    AndroidView(", """    DisposableEffect(Unit) {
        onDispose {
            val future = ProcessCameraProvider.getInstance(context)
            future.addListener({ future.get().unbindAll() }, ContextCompat.getMainExecutor(context))
        }
    }

    AndroidView(""")

# ═══ 8. Błędy i język ═══
between(A + "data/remote/ApiErrors.kt", "/** Zwraca polski", None, """/** Po polsku pokazuje powód z backendu; po angielsku komunikat wg rodzaju błędu. */
fun apiErrorMessage(e: Throwable, fallback: String): String {
    val tr = com.example.caffenacci.AppLanguage::translate
    if (e is java.io.IOException) return tr("Brak połączenia z serwerem.", "Cannot reach the server.")
    if (e !is HttpException) return fallback
    if (e.code() == 429) return tr("Zbyt wiele prób. Spróbuj później.", "Too many attempts. Try later.")
    if (com.example.caffenacci.AppLanguage.english) return fallback
    return runCatching {
        val detail = Json.parseToJsonElement(e.response()?.errorBody()?.string() ?: "").jsonObject["detail"]
        (detail as? JsonPrimitive)?.takeIf { it.isString }?.content
    }.getOrNull() ?: fallback
}
""")
e(A + "AppLanguage.kt", 'getBoolean("english", true)', 'getBoolean("english", java.util.Locale.getDefault().language != "pl")')
ERR = "com.example.caffenacci.data.remote.apiErrorMessage(e, "
for path, pl, en in (("ui/login/LoginViewModel.kt", "Nie udało się zalogować.", "Sign-in failed."),
                     ("ui/loyalty/LoyaltyViewModel.kt", "Nie znaleziono użytkownika.", "Customer not found."),
                     ("ui/menu/MenuViewModel.kt", "Błąd wczytywania menu.", "Could not load menu."),
                     ("ui/menu/MenuViewModel.kt", "Błąd zapisu.", "Could not save.")):
    e(A + path, f'tr("{pl}", "{en}")', f'{ERR}tr("{pl}", "{en}"))')
e(A + "ui/menu/MenuViewModel.kt", "api.setItemAvailability(", "_uiState.update { it.copy(error = null) }\n                api.setItemAvailability(")
e(A + "ui/menu/MenuScreen.kt", "if (state.loading) {",
  "state.error?.let { Text(it, color = MaterialTheme.colorScheme.error) }\n        if (state.loading) {")
e(res, '"${state.history.count { it.status == "confirmed" }} zaakceptowanych · ${state.history.count { it.status == "cancelled" }} odrzuconych",',
  'tr("Zaakceptowane: ", "Confirmed: ") + state.history.count { it.status == "confirmed" } +\n                        tr(" · Odrzucone: ", " · Rejected: ") + state.history.count { it.status == "cancelled" },')

if missing:
    raise SystemExit("Nic nie zapisano. Nie znaleziono:\n" + "\n".join(missing))
for f, text in files.items():
    Path(f).write_text(text, encoding="utf-8")
print(f"OK: zapisano {len(files)} plików")
