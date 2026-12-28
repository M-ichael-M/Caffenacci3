"""Maile — Sundanese (Basa Sunda). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Sampurasun!",  # EN: Hi!
    "signoff": "Hatur nuhun,\nTim Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Total",  # EN: Total
    "auto": "Iéu pesen dikirim sacara otomatis — punten ulah dibales.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafé, menu, jeung résérvasi dina hiji tempat",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} tabuh {time}",  # EN: {date} at {time}
    "footer_local_time": "Waktu ditémbongkeun dina waktu lokal kafé.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Tingali kafé",  # EN: View the café
    "label_cafe": "Kafé",  # EN: Café
    "label_address": "Alamat",  # EN: Address
    "label_pickup": "Nyokot",  # EN: Pickup
    "label_term": "Kaping jeung waktu",  # EN: Date and time
    "label_guests": "Tamu",  # EN: Guests
    "label_table": "Méja",  # EN: Table
    "label_comment": "Koméntar anjeun",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Nungguan konfirmasi",  # EN: Awaiting confirmation
    "badge_reminder": "Panginget",  # EN: Reminder
    "table_standard": "Méja standar",  # EN: Standard table
    "table_communal": "Méja babarengan",  # EN: Communal table
    "table_special": "Méja husus",  # EN: Special table
    "table_default": "Méja",  # EN: Table
    "table_desc": "{type}, {seats} korsi",  # EN: {type}, {seats} seats
    "owner_note": "Pesen ti kafé: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Pesenan geus katarima – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Pesenan anjeun keur nungguan diprosés",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Hatur nuhun! Pesenan anjeun geus asup jeung keur nungguan disiapkeun ku kafé. Mayarna di tempat, pas nyokot pesenan.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Anjeun bisa ngabatalkeun pesenan dina akun anjeun nepi ka 30 menit saméméh waktu nyokot.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Nungguan diprosés",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Nyokot {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Pesenan geus réngsé – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Mangga dinikmati!",  # EN: Enjoy!
    "order_completed_body": "Pesenan anjeun geus réngsé. Hatur nuhun jeung tepang deui!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Pikeun pesenan ieu, kami otomatis nambahan {points} poin kana program loyalitas kafé.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Réngsé",  # EN: Completed
    "order_completed_preheader": "Pesenan anjeun geus réngsé. Hatur nuhun!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Pesenan dibatalkeun – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Pesenan anjeun geus dibatalkeun",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Dibatalkeun",  # EN: Cancelled
    "order_cancelled_by_client": "Anjeun geus ngabatalkeun pesenan ieu.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Pesenan dibatalkeun ku kafé.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Pesenan dibatalkeun sacara otomatis kusabab kafé henteu ngaréngsékeunana dina waktuna.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Panginget nyokot pesenan – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Pesenan anjeun geus nungguan pikeun dicokot",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Panginget yén pesenan anjeun geus siap dicokot tabuh {time} (kira-kira 15 menit deui).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Nyokot poé ieu tabuh {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Résérvasi geus dikonfirmasi – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Résérvasi geus dikonfirmasi",  # EN: Reservation confirmed
    "res_confirmed_badge": "Dikonfirmasi",  # EN: Confirmed
    "res_confirmed_preheader": "Méja anjeun geus nungguan: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Résérvasi méja anjeun langsung dikonfirmasi. Tepang deui engké!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafé geus ngonfirmasi résérvasi anjeun. Tepang deui engké!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Anjeun bisa ngabatalkeun résérvasi dina akun anjeun nepi ka 30 menit saméméh waktu mimiti.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Résérvasi dikirim – nungguan konfirmasi – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Paménta résérvasi geus dikirim",  # EN: Reservation request sent
    "res_pending_body": "Paménta résérvasi anjeun geus dikirim ka kafé. Kami bakal ngabéjaan liwat surélék upami kafé geus nyokot kaputusan.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Kaping: {when}",  # EN: Date: {when}
    "res_declined_subject": "Résérvasi ditolak – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Résérvasi anjeun ditolak",  # EN: Your reservation was declined
    "res_declined_body": "Hapunten, kafé teu bisa narima résérvasi anjeun pikeun waktu ieu. Mangga pilih waktu séjén.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Ditolak",  # EN: Declined
    "res_declined_preheader": "Kafé teu bisa narima résérvasi pikeun waktu ieu.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Résérvasi dibatalkeun – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Résérvasi anjeun geus dibatalkeun",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Dibatalkeun",  # EN: Cancelled
    "res_cancelled_by_client": "Anjeun geus ngabatalkeun résérvasi ieu.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Résérvasi dibatalkeun ku kafé.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Résérvasi geus kadaluarsa — kafé teu ngajawab saméméh kapingna.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Panginget résérvasi – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Résérvasi anjeun geus deukeut",  # EN: Your reservation is coming up
    "res_reminder_body": "Panginget ngeunaan résérvasi méja anjeun poé ieu tabuh {time} — sakeudeung deui dimimitian.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Résérvasi poé ieu tabuh {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}