package com.example.caffenacci.data.remote.dto

import kotlinx.serialization.Serializable

@Serializable
data class NotificationItemDto(val kind: String, val id: String, val title: String)

@Serializable
data class NotificationPollDto(val pending_orders: Int, val pending_reservations: Int, val items: List<NotificationItemDto>)
