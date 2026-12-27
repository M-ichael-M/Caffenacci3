package com.example.caffenacci.ui.main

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
