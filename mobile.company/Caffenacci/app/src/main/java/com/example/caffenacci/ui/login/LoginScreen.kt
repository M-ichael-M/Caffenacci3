package com.example.caffenacci.ui.login

import com.example.caffenacci.tr
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Storage
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardCapitalization
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.viewmodel.compose.viewModel
import com.example.caffenacci.R
import com.example.caffenacci.ui.theme.Espresso
import com.example.caffenacci.ui.theme.GoldSoft
import com.example.caffenacci.ui.theme.Parchment
import com.example.caffenacci.ui.theme.SidebarBg

@Composable
fun LoginScreen(onLoggedIn: (String) -> Unit, blocked: Boolean = false, viewModel: LoginViewModel = viewModel()) {
    val state by viewModel.uiState.collectAsState()
    var settingsOpen by remember { mutableStateOf(false) }
    if (settingsOpen) {
        com.example.caffenacci.LanguageSettingsDialog { settingsOpen = false }
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState()),
    ) {
        // ── Hero — mirrors the dark .auth-brand panel from caffenacci.company ──
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .background(Brush.verticalGradient(listOf(SidebarBg, Espresso)))
                .padding(top = 56.dp, bottom = 44.dp, start = 28.dp, end = 28.dp),
            contentAlignment = Alignment.Center,
        ) {
            Column(horizontalAlignment = Alignment.CenterHorizontally) {
                TextButton(onClick = { settingsOpen = true }) {
                    Text(tr("Ustawienia", "Settings"), color = GoldSoft)
                }
                Image(
                    painter = painterResource(R.drawable.logo_white_on_black),
                    contentDescription = "Caffenacci",
                    modifier = Modifier
                        .size(76.dp)
                        .clip(CircleShape),
                )
                Spacer(Modifier.height(20.dp))
                Text(
                    "Caffenacci",
                    style = MaterialTheme.typography.displaySmall,
                    color = Parchment,
                )
                Spacer(Modifier.height(6.dp))
                Text(
                    "B U S I N E S S",
                    style = MaterialTheme.typography.labelMedium,
                    color = GoldSoft,
                    letterSpacing = 3.sp,
                )
                Spacer(Modifier.height(18.dp))
                Text(
                    tr("Zaloguj się kodem kawiarni i osobistym kodem z zaproszenia.", "Sign in with the cafe code and your personal invitation code."),
                    style = MaterialTheme.typography.bodyMedium,
                    color = Parchment.copy(alpha = 0.65f),
                    textAlign = TextAlign.Center,
                )
            }
        }

        // ── Form card — floats up over the hero, like the web auth form panel ──
        Card(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 20.dp)
                .offset(y = (-28).dp),
            shape = RoundedCornerShape(28.dp),
            colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surface),
            elevation = CardDefaults.cardElevation(defaultElevation = 6.dp),
        ) {
            Column(modifier = Modifier.padding(24.dp)) {
                if (blocked) {
                    Text(tr("Konto zostało zablokowane przez administratora. Wylogowano Cię.", "Your account was blocked by an administrator. You have been signed out."),
                        color = MaterialTheme.colorScheme.error)
                    Spacer(Modifier.height(14.dp))
                }
                OutlinedTextField(
                    value = state.serverUrl,
                    onValueChange = viewModel::onServerUrlChanged,
                    label = { Text(tr("Adres serwera", "Server address")) },
                    leadingIcon = { Icon(Icons.Filled.Storage, contentDescription = null) },
                    singleLine = true,
                    shape = RoundedCornerShape(16.dp),
                    modifier = Modifier.fillMaxWidth(),
                )
                Spacer(Modifier.height(14.dp))
                OutlinedTextField(
                    value = state.cafeCode,
                    onValueChange = viewModel::onCafeCodeChanged,
                    label = { Text(tr("Kod kawiarni (8 znaków)", "Cafe code (8 characters)")) },
                    singleLine = true,
                    shape = RoundedCornerShape(16.dp),
                    keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Characters),
                    modifier = Modifier.fillMaxWidth(),
                )
                Spacer(Modifier.height(14.dp))
                OutlinedTextField(
                    value = state.employeeCode,
                    onValueChange = viewModel::onEmployeeCodeChanged,
                    label = { Text(tr("Twój kod z zaproszenia", "Your invitation code")) },
                    singleLine = true,
                    shape = RoundedCornerShape(16.dp),
                    keyboardOptions = KeyboardOptions(capitalization = KeyboardCapitalization.Characters),
                    modifier = Modifier.fillMaxWidth(),
                )
                Spacer(Modifier.height(22.dp))
                Button(
                    onClick = { viewModel.login(onLoggedIn) },
                    enabled = !state.loading,
                    shape = RoundedCornerShape(16.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = Espresso, contentColor = Parchment),
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(52.dp),
                ) {
                    if (state.loading) {
                        CircularProgressIndicator(modifier = Modifier.size(20.dp), color = Parchment, strokeWidth = 2.dp)
                    } else {
                        Text(tr("Zaloguj się", "Sign in"), fontWeight = FontWeight.SemiBold)
                    }
                }

                state.error?.let {
                    Spacer(Modifier.height(14.dp))
                    Surface(
                        color = MaterialTheme.colorScheme.errorContainer,
                        shape = RoundedCornerShape(14.dp),
                    ) {
                        Text(
                            it,
                            color = MaterialTheme.colorScheme.onErrorContainer,
                            style = MaterialTheme.typography.bodySmall,
                            modifier = Modifier.padding(12.dp),
                        )
                    }
                }
            }
        }
        Spacer(Modifier.height(24.dp))
    }
}
