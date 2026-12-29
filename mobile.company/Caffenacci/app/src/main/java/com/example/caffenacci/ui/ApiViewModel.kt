package com.example.caffenacci.ui

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.example.caffenacci.data.local.EmployeeSessionPreferences
import com.example.caffenacci.data.local.ServerPreferences
import com.example.caffenacci.data.remote.ApiService
import com.example.caffenacci.data.remote.RetrofitProvider
import com.example.caffenacci.data.remote.dto.EmployeeVerifyResponseDto
import com.example.caffenacci.data.repository.EmployeeRepository
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch

sealed interface SessionState {
    data object Checking : SessionState
    data object LoggedOut : SessionState
    data object Offline : SessionState
    data class LoggedIn(val info: EmployeeVerifyResponseDto, val token: String, val api: ApiService) : SessionState
}

class AppViewModel(application: Application) : AndroidViewModel(application) {
    private val serverPrefs = ServerPreferences(application)
    private val employeePrefs = EmployeeSessionPreferences(application)
    val repository = EmployeeRepository(employeePrefs)

    private val _state = MutableStateFlow<SessionState>(SessionState.Checking)
    val state: StateFlow<SessionState> = _state.asStateFlow()
    private val _blocked = MutableStateFlow(false)
    val blocked: StateFlow<Boolean> = _blocked.asStateFlow()

    var serverUrl: String = ServerPreferences.DEFAULT_SERVER_URL
        private set

    init {
        viewModelScope.launch {
            RetrofitProvider.expiredTokens.collect { token ->
                if (employeePrefs.sessionFlow.first()?.token == token) {
                    repository.logout()
                    _state.value = SessionState.LoggedOut
                }
            }
        }
        viewModelScope.launch {
            RetrofitProvider.blockedTokens.collect { token ->
                if (employeePrefs.sessionFlow.first()?.token == token) {
                    _blocked.value = true
                    repository.logout()
                    _state.value = SessionState.LoggedOut
                }
            }
        }
        viewModelScope.launch {
            serverUrl = serverPrefs.serverUrlFlow.first()
            val session = employeePrefs.sessionFlow.first()
            if (session == null) {
                _state.value = SessionState.LoggedOut
                return@launch
            }
            checkAccess(session.token)
        }
    }

    private suspend fun checkAccess(token: String) {
        try {
            val api = RetrofitProvider.create(serverUrl)
            val info = repository.verify(api, token)
            _state.value = SessionState.LoggedIn(info, token, api)
        } catch (e: Exception) {
            if (com.example.caffenacci.data.remote.isBlockedError(e)) _blocked.value = true
            if (e is retrofit2.HttpException && e.code() in listOf(401, 403)) {
                repository.logout()
                _state.value = SessionState.LoggedOut
            } else _state.value = SessionState.Offline
        }
    }

    fun onLoggedIn(url: String) {
        viewModelScope.launch {
            _blocked.value = false
            serverPrefs.saveServerUrl(url)
            serverUrl = url
            val session = employeePrefs.sessionFlow.first() ?: return@launch
            checkAccess(session.token)
        }
    }

    fun logout() {
        viewModelScope.launch {
            repository.logout()
            _state.value = SessionState.LoggedOut
        }
    }

    fun retryVerify() {
        viewModelScope.launch {
            val session = employeePrefs.sessionFlow.first()
            if (session == null) { _state.value = SessionState.LoggedOut; return@launch }
            _state.value = SessionState.Checking
            checkAccess(session.token)
        }
    }
}
