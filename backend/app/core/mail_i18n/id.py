"""Maile — Indonesian (Bahasa Indonesia). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Halo!",  # EN: Hi!
    "signoff": "Salam hangat,\nTim Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Total",  # EN: Total
    "auto": "Pesan ini dikirim secara otomatis — mohon jangan membalasnya.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafe, menu, dan reservasi di satu tempat",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}-{m}-{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} pukul {time}",  # EN: {date} at {time}
    "footer_local_time": "Waktu ditampilkan dalam waktu lokal kafe.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Lihat kafe",  # EN: View the café
    "label_cafe": "Kafe",  # EN: Café
    "label_address": "Alamat",  # EN: Address
    "label_pickup": "Pengambilan",  # EN: Pickup
    "label_term": "Tanggal dan waktu",  # EN: Date and time
    "label_guests": "Tamu",  # EN: Guests
    "label_table": "Meja",  # EN: Table
    "label_comment": "Komentar Anda",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Menunggu konfirmasi",  # EN: Awaiting confirmation
    "badge_reminder": "Pengingat",  # EN: Reminder
    "table_standard": "Meja standar",  # EN: Standard table
    "table_communal": "Meja bersama",  # EN: Communal table
    "table_special": "Meja spesial",  # EN: Special table
    "table_default": "Meja",  # EN: Table
    "table_desc": "{type}, {seats} kursi",  # EN: {type}, {seats} seats
    "owner_note": "Pesan dari kafe: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Pesanan diterima – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Pesanan Anda sedang menunggu diproses",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Terima kasih! Pesanan Anda telah dibuat dan sedang menunggu untuk disiapkan oleh kafe. Pembayaran dilakukan di tempat saat pengambilan.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Anda dapat membatalkan pesanan di akun Anda hingga 30 menit sebelum waktu pengambilan.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Menunggu diproses",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Pengambilan {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Pesanan selesai – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Selamat menikmati!",  # EN: Enjoy!
    "order_completed_body": "Pesanan Anda telah selesai. Terima kasih dan sampai jumpa lagi!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Untuk pesanan ini, kami secara otomatis menambahkan {points} poin ke program loyalitas kafe.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Selesai",  # EN: Completed
    "order_completed_preheader": "Pesanan Anda telah selesai. Terima kasih!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Pesanan dibatalkan – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Pesanan Anda telah dibatalkan",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Dibatalkan",  # EN: Cancelled
    "order_cancelled_by_client": "Anda membatalkan pesanan ini.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Pesanan dibatalkan oleh pihak kafe.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Pesanan dibatalkan secara otomatis karena pihak kafe tidak menyelesaikannya tepat waktu.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Pengingat pengambilan pesanan – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Pesanan Anda siap diambil",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Pengingat bahwa pesanan Anda siap diambil pada pukul {time} (sekitar 15 menit lagi).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Pengambilan hari ini pukul {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Reservasi dikonfirmasi – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Reservasi dikonfirmasi",  # EN: Reservation confirmed
    "res_confirmed_badge": "Dikonfirmasi",  # EN: Confirmed
    "res_confirmed_preheader": "Meja Anda telah menanti: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Reservasi meja Anda langsung dikonfirmasi. Sampai jumpa!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Pihak kafe telah mengonfirmasi reservasi Anda. Sampai jumpa!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Anda dapat membatalkan reservasi di akun Anda hingga 30 menit sebelum waktu mulai.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Reservasi terkirim – menunggu konfirmasi – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Permintaan reservasi terkirim",  # EN: Reservation request sent
    "res_pending_body": "Permintaan reservasi Anda telah dikirim ke kafe. Kami akan memberi tahu Anda melalui email setelah pihak kafe mengambil keputusan.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Tanggal: {when}",  # EN: Date: {when}
    "res_declined_subject": "Reservasi ditolak – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Reservasi Anda ditolak",  # EN: Your reservation was declined
    "res_declined_body": "Mohon maaf, kafe tidak dapat menerima reservasi Anda untuk waktu ini. Silakan pilih waktu lain.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Ditolak",  # EN: Declined
    "res_declined_preheader": "Kafe tidak dapat menerima reservasi untuk waktu ini.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Reservasi dibatalkan – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Reservasi Anda telah dibatalkan",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Dibatalkan",  # EN: Cancelled
    "res_cancelled_by_client": "Anda membatalkan reservasi ini.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Reservasi dibatalkan oleh pihak kafe.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Reservasi kedaluwarsa — pihak kafe tidak merespons sebelum tanggal yang ditentukan.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Pengingat reservasi – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Waktu reservasi Anda segera tiba",  # EN: Your reservation is coming up
    "res_reminder_body": "Pengingat mengenai reservasi meja Anda hari ini pukul {time} — akan segera dimulai.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Reservasi hari ini pukul {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}