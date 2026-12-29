package com.example.caffenacci.data.remote

import com.jakewharton.retrofit2.converter.kotlinx.serialization.asConverterFactory
import kotlinx.serialization.json.Json
import okhttp3.MediaType.Companion.toMediaType
import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Retrofit
import java.util.concurrent.TimeUnit
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.flow.receiveAsFlow
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

object RetrofitProvider {
    private val blockedChannel = Channel<String>(Channel.CONFLATED)
    val blockedTokens = blockedChannel.receiveAsFlow()
    private val expiredChannel = Channel<String>(Channel.CONFLATED)
    val expiredTokens = expiredChannel.receiveAsFlow()

    private val json = Json {
        ignoreUnknownKeys = true
        coerceInputValues = true
    }

    private val loggingInterceptor = HttpLoggingInterceptor().apply {
        level = if (com.example.caffenacci.BuildConfig.DEBUG) HttpLoggingInterceptor.Level.BASIC else HttpLoggingInterceptor.Level.NONE
    }

    private val okHttpClient = OkHttpClient.Builder()
        .connectTimeout(10, TimeUnit.SECONDS)
        .readTimeout(10, TimeUnit.SECONDS)
        .writeTimeout(10, TimeUnit.SECONDS)
        .addInterceptor { chain ->
            val request = chain.request()
            val response = chain.proceed(request)
            val authorization = request.header("Authorization")
            if (response.code == 401 && authorization?.startsWith("Bearer ") == true) {
                expiredChannel.trySend(authorization.removePrefix("Bearer "))
            }
            if (response.code == 403) {
                val blocked = runCatching {
                    json.parseToJsonElement(response.peekBody(8192).string())
                        .jsonObject["code"]?.jsonPrimitive?.content == "blocked"
                }.getOrDefault(false)
                if (blocked && authorization?.startsWith("Bearer ") == true) {
                    blockedChannel.trySend(authorization.removePrefix("Bearer "))
                }
            }
            response
        }
        .addInterceptor(loggingInterceptor)
        .build()

    /**
     * Adres serwera zmienia się (DHCP), więc klienta Retrofit budujemy na
     * bieżąco na podstawie aktualnie zapisanego adresu, zamiast trzymać
     * jeden stały singleton z adresem "wpisanym na sztywno".
     */
    fun create(baseUrl: String): ApiService {
        val normalizedUrl = if (baseUrl.endsWith("/")) baseUrl else "$baseUrl/"
        val retrofit = Retrofit.Builder()
            .baseUrl(normalizedUrl)
            .client(okHttpClient)
            .addConverterFactory(json.asConverterFactory("application/json".toMediaType()))
            .build()
        return retrofit.create(ApiService::class.java)
    }
}
