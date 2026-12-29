package com.example.caffenacci.data.remote

import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonPrimitive
import kotlinx.serialization.json.jsonObject
import retrofit2.HttpException

fun isBlockedError(e: Throwable): Boolean {
    if (e !is HttpException || e.code() != 403) return false
    return runCatching {
        Json.parseToJsonElement(e.response()?.errorBody()?.string() ?: "")
            .jsonObject["code"]?.let { it is JsonPrimitive && it.content == "blocked" } == true
    }.getOrDefault(false)
}

/** Po polsku pokazuje powód z backendu; po angielsku komunikat wg rodzaju błędu. */
fun apiErrorMessage(e: Throwable, fallback: String): String {
    val tr = com.example.caffenacci.AppLanguage::translate
    if (e is java.io.IOException) return tr("Brak połączenia z serwerem.", "Cannot reach the server.")
    if (e !is HttpException) return fallback
    if (e.code() == 401) return tr("Sesja wygasła. Zaloguj się ponownie.", "Session expired. Sign in again.")
    if (e.code() == 413) return tr("Żądanie jest zbyt duże.", "Request too large.")
    if (e.code() == 429) return tr("Zbyt wiele prób. Spróbuj później.", "Too many attempts. Try later.")
    if (com.example.caffenacci.AppLanguage.english) return fallback
    return runCatching {
        val detail = Json.parseToJsonElement(e.response()?.errorBody()?.string() ?: "").jsonObject["detail"]
        (detail as? JsonPrimitive)?.takeIf { it.isString }?.content
    }.getOrNull() ?: fallback
}
