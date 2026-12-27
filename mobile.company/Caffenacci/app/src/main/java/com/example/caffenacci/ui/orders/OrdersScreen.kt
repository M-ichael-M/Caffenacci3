package com.example.caffenacci.ui.orders

import com.example.caffenacci.tr
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.lifecycle.viewmodel.compose.viewModel
import com.example.caffenacci.data.remote.ApiService
import com.example.caffenacci.data.remote.dto.OrderDto
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.ui.text.input.KeyboardCapitalization

@Composable
fun OrdersScreen(api: ApiService, auth: String, loyaltyEnabled: Boolean = false, refresh: String = "", modifier: Modifier = Modifier, viewModel: OrdersViewModel = viewModel()) {
    val state by viewModel.uiState.collectAsState()
    var tab by remember { mutableStateOf(0) }
    var completing by remember { mutableStateOf<OrderDto?>(null) }
    var cancelling by remember { mutableStateOf<OrderDto?>(null) }

    LaunchedEffect(refresh) { viewModel.load(api, auth) }

    Column(
        modifier
            .fillMaxSize()
            .padding(horizontal = 20.dp, vertical = 16.dp),
    ) {
        Row(
            horizontalArrangement = Arrangement.SpaceBetween,
            verticalAlignment = Alignment.CenterVertically,
            modifier = Modifier.fillMaxWidth(),
        ) {
            Text(tr("Zamówienia", "Orders"), style = MaterialTheme.typography.headlineSmall, fontWeight = FontWeight.SemiBold)
            FilledTonalIconButton(onClick = { viewModel.load(api, auth) }) {
                Icon(Icons.Filled.Refresh, contentDescription = tr("Odśwież", "Refresh"))
            }
        }
        Spacer(Modifier.height(12.dp))

        state.error?.let { Text(it, color = MaterialTheme.colorScheme.error) }
        val tabTitles = listOf(tr("Oczekujące (${state.pending.size})", "Pending (${state.pending.size})"), tr("Historia (${state.history.size})", "History (${state.history.size})"))
        TabRow(
            selectedTabIndex = tab,
            containerColor = MaterialTheme.colorScheme.surface,
            contentColor = MaterialTheme.colorScheme.primary,
        ) {
            tabTitles.forEachIndexed { i, title ->
                Tab(selected = tab == i, onClick = { tab = i }, text = { Text(title) })
            }
        }
        Spacer(Modifier.height(12.dp))

        if (state.loading) {
            Box(Modifier.fillMaxWidth().padding(32.dp), contentAlignment = Alignment.Center) { CircularProgressIndicator() }
        } else {
            val list = if (tab == 0) state.pending else state.history
            if (list.isEmpty()) {
                EmptyHint(if (tab == 0) tr("Brak oczekujących zamówień.", "No pending orders.") else tr("Brak historii zamówień.", "No order history."))
            } else {
                LazyColumn(verticalArrangement = Arrangement.spacedBy(10.dp), contentPadding = PaddingValues(vertical = 8.dp)) {
                    items(list) { order ->
                        OrderCard(
                            order = order,
                            showActions = tab == 0,
                            onDecide = { status ->
                                if (status == "completed") completing = order
                                else cancelling = order
                            },
                        )
                    }
                }
            }
        }
    }
    cancelling?.let { order ->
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
    completing?.let { order ->
        CompleteOrderDialog(
            order = order,
            loyaltyEnabled = loyaltyEnabled,
            onDismiss = { completing = null },
            onConfirm = { code, award, onError ->
                viewModel.complete(api, auth, order, code, award, onSuccess = { completing = null }, onError = onError)
            },
        )
    }
}

@Composable
private fun CompleteOrderDialog(
    order: OrderDto,
    loyaltyEnabled: Boolean,
    onDismiss: () -> Unit,
    onConfirm: (code: String, award: Boolean, onError: (String) -> Unit) -> Unit,
) {
    var code by remember { mutableStateOf("") }
    var award by remember { mutableStateOf(false) }
    var error by remember { mutableStateOf<String?>(null) }
    var busy by remember { mutableStateOf(false) }

    AlertDialog(
        onDismissRequest = { if (!busy) onDismiss() },
        title = { Text(tr("Realizacja zamówienia", "Complete order")) },
        text = {
            Column {
                Text(
                    tr("Jeśli zamówienie jest powiązane z kontem klienta, wpisz jego kod lojalnościowy.", "If the order is linked to a customer account, enter their loyalty code."),
                    style = MaterialTheme.typography.bodyMedium,
                )
                Spacer(Modifier.height(12.dp))
                OutlinedTextField(
                    value = code,
                    onValueChange = { code = it.uppercase().take(8); error = null },
                    label = { Text(tr("Kod klienta (8 znaków)", "Customer code (8 characters)")) },
                    singleLine = true,
                    keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Characters),
                    shape = RoundedCornerShape(16.dp),
                    modifier = Modifier.fillMaxWidth(),
                )
                if (loyaltyEnabled && code.length == 8) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Checkbox(checked = award, onCheckedChange = { award = it })
                        Text(tr("Nalicz punkty za zamówienie", "Award points for this order"))
                    }
                }
                error?.let {
                    Spacer(Modifier.height(8.dp))
                    Text(it, color = MaterialTheme.colorScheme.error, style = MaterialTheme.typography.bodySmall)
                }
            }
        },
        confirmButton = {
            Button(
                enabled = (code.isEmpty() || code.length == 8) && !busy,
                onClick = {
                    busy = true; error = null
                    onConfirm(code, award && code.length == 8) { msg -> busy = false; error = msg }
                },
            ) { Text(if (busy) tr("Sprawdzanie…", "Checking…") else tr("Zrealizuj", "Complete")) }
        },
        dismissButton = { TextButton(enabled = !busy, onClick = onDismiss) { Text(tr("Anuluj", "Cancel")) } },
    )
}

@Composable
private fun EmptyHint(text: String) {
    Box(Modifier.fillMaxWidth().padding(top = 48.dp), contentAlignment = Alignment.Center) {
        Text(text, color = MaterialTheme.colorScheme.onSurfaceVariant, style = MaterialTheme.typography.bodyMedium)
    }
}

@Composable
private fun OrderCard(order: OrderDto, showActions: Boolean, onDecide: (String) -> Unit) {
    ElevatedCard(shape = RoundedCornerShape(20.dp), modifier = Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp)) {
            Row(horizontalArrangement = Arrangement.SpaceBetween, modifier = Modifier.fillMaxWidth()) {
                Text(order.client_nick, style = MaterialTheme.typography.titleMedium, fontWeight = FontWeight.SemiBold)
                Surface(color = MaterialTheme.colorScheme.primaryContainer, shape = RoundedCornerShape(100)) {
                    Text(
                        "%.2f %s".format(order.total_value, order.currency),
                        style = MaterialTheme.typography.labelLarge,
                        color = MaterialTheme.colorScheme.onPrimaryContainer,
                        fontWeight = FontWeight.Bold,
                        modifier = Modifier.padding(horizontal = 10.dp, vertical = 4.dp),
                    )
                }
            }
            Spacer(Modifier.height(4.dp))
            Text("${order.date} ${order.start_time}", style = MaterialTheme.typography.bodySmall, color = MaterialTheme.colorScheme.onSurfaceVariant)
            Spacer(Modifier.height(6.dp))
            order.items.forEach {
                Text("${it.quantity}× ${it.name}", style = MaterialTheme.typography.bodyMedium)
            }

            if (!order.comment.isNullOrBlank()) {
                Spacer(Modifier.height(6.dp))
                Text("${tr("Komentarz", "Comment")}: ${order.comment}", style = MaterialTheme.typography.bodyMedium)
            }

            if (showActions) {
                Spacer(Modifier.height(12.dp))
                Row {
                    OutlinedButton(shape = RoundedCornerShape(14.dp), onClick = { onDecide("cancelled") }) { Text(tr("Anuluj", "Cancel")) }
                    Spacer(Modifier.width(8.dp))
                    Button(shape = RoundedCornerShape(14.dp), onClick = { onDecide("completed") }) {
                        Icon(Icons.Filled.CheckCircle, contentDescription = null, modifier = Modifier.size(16.dp))
                        Spacer(Modifier.width(6.dp))
                        Text(tr("Zrealizuj", "Complete"))
                    }
                }
            } else {
                Spacer(Modifier.height(8.dp))
                Text(
                    "Status: ${when (order.status) { "completed" -> tr("Zrealizowane", "Completed"); "cancelled" -> tr("Anulowane", "Cancelled"); else -> order.status }}",
                    style = MaterialTheme.typography.labelMedium,
                    color = if (order.status == "completed") MaterialTheme.colorScheme.tertiary else MaterialTheme.colorScheme.error,
                )
            }
        }
    }
}