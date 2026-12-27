package com.example.caffenacci.ui.orders

import com.example.caffenacci.tr
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.example.caffenacci.data.remote.ApiService
import com.example.caffenacci.data.remote.apiErrorMessage
import com.example.caffenacci.data.remote.dto.OrderDto
import com.example.caffenacci.data.remote.dto.OrderStatusUpdateDto
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.launch

data class OrdersUiState(
    val pending: List<OrderDto> = emptyList(),
    val history: List<OrderDto> = emptyList(),
    val loading: Boolean = true,
    val error: String? = null,
)

class OrdersViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(OrdersUiState())
    val uiState: StateFlow<OrdersUiState> = _uiState.asStateFlow()

    fun load(api: ApiService, auth: String) {
        viewModelScope.launch {
            _uiState.update { it.copy(loading = it.pending.isEmpty() && it.history.isEmpty(), error = null) }
            try {
                val from = com.example.caffenacci.ui.reservations.shiftDate(com.example.caffenacci.ui.reservations.todayString(), -7)
                val all = (api.getOrders(auth, status = "pending").orders + api.getOrders(auth, from = from).orders).distinctBy { it.id }
                _uiState.update {
                    it.copy(
                        pending = all.filter { o -> o.status == "pending" }
                            .sortedWith(compareBy({ it.date }, { it.start_time })),
                        history = all.filter { o -> o.status != "pending" }
                            .sortedByDescending { it.created_at },
                    )
                }
            } catch (e: Exception) {
                _uiState.update { it.copy(error = apiErrorMessage(e, tr("Błąd wczytywania zamówień.", "Could not load orders."))) }
            } finally { _uiState.update { it.copy(loading = false) } }
        }
    }

    /** Anulowanie zamówienia (bez kodu klienta). */
    fun decide(api: ApiService, auth: String, order: OrderDto, status: String) {
        viewModelScope.launch {
            try {
                val updated = api.updateOrderStatus(auth, order.id, OrderStatusUpdateDto(status))
                moveToHistory(updated)
            } catch (e: Exception) {
                _uiState.update { it.copy(error = apiErrorMessage(e, tr("Błąd zapisu.", "Could not save."))) }
            }
        }
    }

    /** Realizacja zamówienia — wymaga kodu lojalnościowego klienta. */
    fun complete(
        api: ApiService, auth: String, order: OrderDto, code: String, award: Boolean,
        onSuccess: () -> Unit, onError: (String) -> Unit,
    ) {
        viewModelScope.launch {
            try {
                val updated = api.updateOrderStatus(auth, order.id, OrderStatusUpdateDto("completed", code.ifBlank { null }, award))
                moveToHistory(updated)
                onSuccess()
            } catch (e: Exception) {
                onError(apiErrorMessage(e, tr("Błąd zapisu.", "Could not save.")))
            }
        }
    }

    private fun moveToHistory(updated: OrderDto) {
        _uiState.update {
            it.copy(
                pending = it.pending.filterNot { o -> o.id == updated.id },
                history = listOf(updated) + it.history,
            )
        }
    }
}