"""Maile — Javanese (Basa Jawa). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Halo!",  # EN: Hi!
    "signoff": "Salam hormat,\nTim Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Total",  # EN: Total
    "auto": "Pesen iki dikirim kanthi otomatis — aja dibales.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafe, menu, lan reservasi ing sak panggonan",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}-{m}-{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} jam {time}",  # EN: {date} at {time}
    "footer_local_time": "Wektu ditampilake miturut wektu lokal kafe.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Deleng kafe",  # EN: View the café
    "label_cafe": "Kafe",  # EN: Café
    "label_address": "Alamat",  # EN: Address
    "label_pickup": "Njupuk",  # EN: Pickup
    "label_term": "Tanggal lan wektu",  # EN: Date and time
    "label_guests": "Tamu",  # EN: Guests
    "label_table": "Meja",  # EN: Table
    "label_comment": "Komentar sampeyan",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Ngenteni konfirmasi",  # EN: Awaiting confirmation
    "badge_reminder": "Pangeling",  # EN: Reminder
    "table_standard": "Meja standar",  # EN: Standard table
    "table_communal": "Meja bareng",  # EN: Communal table
    "table_special": "Meja khusus",  # EN: Special table
    "table_default": "Meja",  # EN: Table
    "table_desc": "{type}, {seats} kursi",  # EN: {type}, {seats} seats
    "owner_note": "Pesen saka kafe: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Pesenan ditampa – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Pesenan sampeyan lagi ngenteni diproses",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Matur nuwun! Pesenan sampeyan wis digawe lan lagi ngenteni disiapake dening kafe. Pembayaran ditindakake ing papan nalika njupuk.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Sampeyan bisa mbatalake pesenan ing akun sampeyan nganti 30 menit sadurunge wektu njupuk.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Ngenteni diproses",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Njupuk {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Pesenan rampung – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Sugeng ngrahapi!",  # EN: Enjoy!
    "order_completed_body": "Pesenan sampeyan wis rampung. Matur nuwun lan ketemu maneh!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Kanggo pesenan iki, kita kanthi otomatis nambahake {points} poin menyang program loyalitas kafe.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Rampung",  # EN: Completed
    "order_completed_preheader": "Pesenan sampeyan wis rampung. Matur nuwun!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Pesenan dibatalake – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Pesenan sampeyan wis dibatalake",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Dibatalake",  # EN: Cancelled
    "order_cancelled_by_client": "Sampeyan mbatalake pesenan iki.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Pesenan dibatalake dening kafe.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Pesenan dibatalake kanthi otomatis amarga kafe ora ngrampungake tepat wektu.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Pangeling njupuk pesenan – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Pesenan sampeyan wis siyap dijupuk",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Pangeling yen pesenan sampeyan siyap dijupuk jam {time} (udakara 15 menit maneh).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Njupuk dina iki jam {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Reservasi dikonfirmasi – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Reservasi dikonfirmasi",  # EN: Reservation confirmed
    "res_confirmed_badge": "Dikonfirmasi",  # EN: Confirmed
    "res_confirmed_preheader": "Meja sampeyan wis ngenteni: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Reservasi meja sampeyan langsung dikonfirmasi. Ketemu sedhela maneh!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafe wis ngonfirmasi reservasi sampeyan. Ketemu sedhela maneh!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Sampeyan bisa mbatalake reservasi ing akun sampeyan nganti 30 menit sadurunge wektu wiwit.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Reservasi dikirim – ngenteni konfirmasi – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Panjaluk reservasi dikirim",  # EN: Reservation request sent
    "res_pending_body": "Panjaluk reservasi sampeyan wis dikirim menyang kafe. Kita bakal ngabari liwat email sawise kafe njupuk keputusan.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Tanggal: {when}",  # EN: Date: {when}
    "res_declined_subject": "Reservasi ditolak – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Reservasi sampeyan ditolak",  # EN: Your reservation was declined
    "res_declined_body": "Nuwun sewu, kafe ora bisa nampa reservasi sampeyan kanggo wektu iki. Mangga pilih wektu liyane.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Ditolak",  # EN: Declined
    "res_declined_preheader": "Kafe ora bisa nampa reservasi kanggo wektu iki.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Reservasi dibatalake – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Reservasi sampeyan wis dibatalake",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Dibatalake",  # EN: Cancelled
    "res_cancelled_by_client": "Sampeyan mbatalake reservasi iki.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Reservasi dibatalake dening kafe.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Reservasi kadaluwarsa — kafe ora nanggapi sadurunge tanggal kasebut.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Pangeling reservasi – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Wektu reservasi sampeyan wis cedhak",  # EN: Your reservation is coming up
    "res_reminder_body": "Pangeling babagan reservasi meja sampeyan dina iki jam {time} — bakal diwiwiti sedhela maneh.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Reservasi dina iki jam {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}