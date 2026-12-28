"""Maile — Malay (Bahasa Melayu). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Hai!",  # EN: Hi!
    "signoff": "Yang benar,\nPasukan Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Jumlah",  # EN: Total
    "auto": "Mesej ini dihantar secara automatik — sila jangan balas mesej ini.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafe, menu dan tempahan di satu tempat",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} pada {time}",  # EN: {date} at {time}
    "footer_local_time": "Masa dipaparkan mengikut waktu tempatan kafe.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Lihat kafe",  # EN: View the café
    "label_cafe": "Kafe",  # EN: Café
    "label_address": "Alamat",  # EN: Address
    "label_pickup": "Ambil sendiri",  # EN: Pickup
    "label_term": "Tarikh dan masa",  # EN: Date and time
    "label_guests": "Tetamu",  # EN: Guests
    "label_table": "Meja",  # EN: Table
    "label_comment": "Komen anda",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Menunggu pengesahan",  # EN: Awaiting confirmation
    "badge_reminder": "Peringatan",  # EN: Reminder
    "table_standard": "Meja standard",  # EN: Standard table
    "table_communal": "Meja berkongsi",  # EN: Communal table
    "table_special": "Meja khas",  # EN: Special table
    "table_default": "Meja",  # EN: Table
    "table_desc": "{type}, {seats} tempat duduk",  # EN: {type}, {seats} seats
    "owner_note": "Mesej daripada kafe: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Pesanan diterima – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Pesanan anda sedang menunggu untuk disediakan",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Terima kasih! Pesanan anda telah dibuat dan sedang menunggu untuk disediakan oleh pihak kafe. Pembayaran dibuat di tempat semasa pengambilan.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Anda boleh membatalkan pesanan di dalam akaun anda sehingga 30 minit sebelum masa pengambilan.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Menunggu penyediaan",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Ambil {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Pesanan selesai – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Selamat menikmati!",  # EN: Enjoy!
    "order_completed_body": "Pesanan anda telah selesai. Terima kasih dan jumpa lagi!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Untuk pesanan ini, kami telah menambah {points} mata secara automatik ke dalam program kesetiaan kafe.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Selesai",  # EN: Completed
    "order_completed_preheader": "Pesanan anda telah selesai. Terima kasih!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Pesanan dibatalkan – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Pesanan anda telah dibatalkan",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Dibatalkan",  # EN: Cancelled
    "order_cancelled_by_client": "Anda telah membatalkan pesanan ini.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Pesanan telah dibatalkan oleh pihak kafe.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Pesanan telah dibatalkan secara automatik kerana kafe tidak menyiapkannya tepat pada masanya.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Peringatan pengambilan pesanan – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Pesanan anda sedang menunggu untuk diambil",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Peringatan bahawa pesanan anda sedia untuk diambil pada {time} (dalam kira-kira 15 minit).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Ambil hari ini pada {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Tempahan disahkan – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Tempahan disahkan",  # EN: Reservation confirmed
    "res_confirmed_badge": "Disahkan",  # EN: Confirmed
    "res_confirmed_preheader": "Meja anda sedang menunggu: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Tempahan meja anda telah disahkan serta-merta. Jumpa nanti!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Pihak kafe telah mengesahkan tempahan anda. Jumpa nanti!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Anda boleh membatalkan tempahan di dalam akaun anda sehingga 30 minit sebelum masa mula.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Tempahan dihantar – menunggu pengesahan – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Permintaan tempahan dihantar",  # EN: Reservation request sent
    "res_pending_body": "Permintaan tempahan anda telah dihantar kepada pihak kafe. Kami akan memaklumkan kepada anda melalui e-mel setelah kafe membuat keputusan.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Tarikh: {when}",  # EN: Date: {when}
    "res_declined_subject": "Tempahan ditolak – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Tempahan anda telah ditolak",  # EN: Your reservation was declined
    "res_declined_body": "Malangnya, pihak kafe tidak dapat menerima tempahan anda untuk masa ini. Sila pilih masa lain.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Ditolak",  # EN: Declined
    "res_declined_preheader": "Pihak kafe tidak dapat menerima tempahan untuk masa ini.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Tempahan dibatalkan – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Tempahan anda telah dibatalkan",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Dibatalkan",  # EN: Cancelled
    "res_cancelled_by_client": "Anda telah membatalkan tempahan ini.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Tempahan telah dibatalkan oleh pihak kafe.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Tempahan telah tamat tempoh — pihak kafe tidak memberi maklum balas sebelum tarikh tersebut.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Peringatan tempahan – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Tempahan anda akan tiba tidak lama lagi",  # EN: Your reservation is coming up
    "res_reminder_body": "Peringatan mengenai tempahan meja anda hari ini pada {time} — ia akan bermula tidak lama lagi.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Tempahan hari ini pada {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}