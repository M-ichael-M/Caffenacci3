package com.example.caffenacci

import android.content.Context
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue

object AppLanguage {
    var english by mutableStateOf(true)
        private set
    fun load(context: Context) {
        english = context.getSharedPreferences("language", Context.MODE_PRIVATE).getBoolean("english", java.util.Locale.getDefault().language != "pl")
    }
    fun set(context: Context, useEnglish: Boolean) {
        english = useEnglish
        context.getSharedPreferences("language", Context.MODE_PRIVATE).edit().putBoolean("english", useEnglish).apply()
    }
    fun translate(polish: String, englishText: String) = if (english) englishText else polish
}

fun tr(pl: String, en: String) = AppLanguage.translate(pl, en)

@androidx.compose.runtime.Composable
fun LanguageSettingsDialog(onDismiss: () -> Unit) {
    val context = androidx.compose.ui.platform.LocalContext.current
    androidx.compose.material3.AlertDialog(
        onDismissRequest = onDismiss,
        title = { androidx.compose.material3.Text(tr("Ustawienia", "Settings")) },
        text = {
            androidx.compose.foundation.layout.Column {
                com.example.caffenacci.ui.main.NotificationSettings()
                androidx.compose.material3.Text(tr("Język", "Language"))
                listOf(true to "English", false to "Polski").forEach { (english, label) ->
                    androidx.compose.foundation.layout.Row {
                        androidx.compose.material3.RadioButton(
                            selected = AppLanguage.english == english,
                            onClick = { AppLanguage.set(context, english) },
                        )
                        androidx.compose.material3.TextButton(onClick = { AppLanguage.set(context, english) }) {
                            androidx.compose.material3.Text(label)
                        }
                    }
                }
            }
        },
        confirmButton = {
            androidx.compose.material3.TextButton(onClick = onDismiss) {
                androidx.compose.material3.Text(tr("Zamknij", "Close"))
            }
        },
    )
}
