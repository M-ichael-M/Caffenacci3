"""Maile — Zulu (isiZulu). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Sawubona!",  # EN: Hi!
    "signoff": "Ngokuzithoba,\nIthimba le-Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Isamba",  # EN: Total
    "auto": "Lo myalezo uthunyelwe ngokuzenzakalelayo — sicela ungawuphenduli.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Amakhefi, amamenyu nokubhukha endaweni eyodwa",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} ngo-{time}",  # EN: {date} at {time}
    "footer_local_time": "Izikhathi ziboniswa ngokwesikhathi sendawo yekhefi.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Buka ikhefi",  # EN: View the café
    "label_cafe": "Ikhefi",  # EN: Café
    "label_address": "Ikheli",  # EN: Address
    "label_pickup": "Ukuzithathela",  # EN: Pickup
    "label_term": "Usuku nesikhathi",  # EN: Date and time
    "label_guests": "Izivakashi",  # EN: Guests
    "label_table": "Itafula",  # EN: Table
    "label_comment": "Umbono wakho",  # EN: Your comment
    "label_status": "Isimo",  # EN: Status
    "status_awaiting": "Ilinde ukuqinisekiswa",  # EN: Awaiting confirmation
    "badge_reminder": "Isikhumbuzo",  # EN: Reminder
    "table_standard": "Itafula elijwayelekile",  # EN: Standard table
    "table_communal": "Itafula elihlanganyelwayo",  # EN: Communal table
    "table_special": "Itafula elikhethekile",  # EN: Special table
    "table_default": "Itafula",  # EN: Table
    "table_desc": "{type}, izihlalo ezi-{seats}",  # EN: {type}, {seats} seats
    "owner_note": "Umyalezo ovela ekhefini: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "I-oda litholiwe – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "I-oda lakho lilinde ukulungiswa",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Siyabonga! I-oda lakho lifakiwe futhi lilinde ukulungiswa yikhefi. Inkokhelo yenziwa lapho, uma uzolithatha.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Ungakhansela i-oda ku-akhawunti yakho kuze kube yimizuzu engama-30 ngaphambi kwesikhathi sokulithatha.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Ilinde ukulungiswa",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Ukuzithathela {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "I-oda liqediwe – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Kujabulele!",  # EN: Enjoy!
    "order_completed_body": "I-oda lakho liqediwe. Siyabonga futhi sobonana futhi!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Kuleli oda sengeze ngokuzenzakalelayo amaphuzu angama-{points} ohlelweni lokwethembeka lwekhefi.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Liqediwe",  # EN: Completed
    "order_completed_preheader": "I-oda lakho liqediwe. Siyabonga!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "I-oda likhanseliwe – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "I-oda lakho likhanseliwe",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Likhanseliwe",  # EN: Cancelled
    "order_cancelled_by_client": "Ulikhansele leli oda.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "I-oda likhanselwe yikhefi.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "I-oda likhanselwe ngokuzenzakalelayo ngoba ikhefi aliliqedanga ngesikhathi.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Isikhumbuzo sokuthatha i-oda – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "I-oda lakho lilinde ukuthathwa",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Isikhumbuzo sokuthi i-oda lakho lilungele ukuthathwa ngo-{time} (emaminithini angaba ngu-15).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Ukuzithathela namuhla ngo-{time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Ukubhukha kuqinisekisiwe – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Ukubhukha kuqinisekisiwe",  # EN: Reservation confirmed
    "res_confirmed_badge": "Kuqinisekisiwe",  # EN: Confirmed
    "res_confirmed_preheader": "Itafula lakho lilindile: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Ukubhukha kwakho itafula kuqinisekiswe ngokushesha. Sobonana maduze!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Ikhefi liqinisekise ukubhukha kwakho. Sobonana maduze!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Ungakhansela ukubhukha ku-akhawunti yakho kuze kube yimizuzu engama-30 ngaphambi kwesikhathi sokuqala.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Ukubhukha kuthunyelwe – kulinde ukuqinisekiswa – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Isicelo sokubhukha sithunyelwe",  # EN: Reservation request sent
    "res_pending_body": "Isicelo sakho sokubhukha sithunyelwe ekhefini. Sizokwazisa nge-imeyili uma ikhefi selithathe isinqumo.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Usuku: {when}",  # EN: Date: {when}
    "res_declined_subject": "Ukubhukha kwaliwe – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Ukubhukha kwakho kwaliwe",  # EN: Your reservation was declined
    "res_declined_body": "Ngeshwa, ikhefi alikwazanga ukwamukela ukubhukha kwakho kulesi sikhathi. Sicela ukhethe esinye isikhathi.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Kwaliwe",  # EN: Declined
    "res_declined_preheader": "Ikhefi alikwazanga ukwamukela ukubhukha kulesi sikhathi.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Ukubhukha kukhanseliwe – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Ukubhukha kwakho kukhanseliwe",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Kukhanseliwe",  # EN: Cancelled
    "res_cancelled_by_client": "Ukhansele lokhu kubhukha.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Ukubhukha kukhanselwe yikhefi.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Ukubhukha kuphelelwe yisikhathi — ikhefi aliphendulanga ngaphambi kosuku.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Isikhumbuzo sokubhukha – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ukubhukha kwakho kuyeza",  # EN: Your reservation is coming up
    "res_reminder_body": "Isikhumbuzo mayelana nokubhukha kwakho itafula namuhla ngo-{time} — sekuzoqala maduze.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Ukubhukha namuhla ngo-{time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}