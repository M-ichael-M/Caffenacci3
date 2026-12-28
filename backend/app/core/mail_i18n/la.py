"""Maile — Latin (Latina). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Salve!",  # EN: Hi!
    "signoff": "Optime vale,\nTurma Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Summa",  # EN: Total
    "auto": "Hic nuntius sponte missus est — quaeso noli ei respondere.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Caffeae, indices ciborum et reservationes in uno loco",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} hora {time}",  # EN: {date} at {time}
    "footer_local_time": "Tempora secundum horam localem caffeae ostenduntur.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Caffeam vide",  # EN: View the café
    "label_cafe": "Caffea",  # EN: Café
    "label_address": "Inscriptio",  # EN: Address
    "label_pickup": "Receptio",  # EN: Pickup
    "label_term": "Dies et hora",  # EN: Date and time
    "label_guests": "Hospites",  # EN: Guests
    "label_table": "Mensa",  # EN: Table
    "label_comment": "Tua animadversio",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Confirmationem exspectat",  # EN: Awaiting confirmation
    "badge_reminder": "Commonitio",  # EN: Reminder
    "table_standard": "Mensa ordinaria",  # EN: Standard table
    "table_communal": "Mensa communis",  # EN: Communal table
    "table_special": "Mensa specialis",  # EN: Special table
    "table_default": "Mensa",  # EN: Table
    "table_desc": "{type}, {seats} sedilia",  # EN: {type}, {seats} seats
    "owner_note": "Nuntius a caffea: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Ordo acceptus – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Ordo tuus exsecutionem exspectat",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Gratias tibi! Ordo tuus positus est et a caffea parari exspectat. Solutio in loco, in receptione fit.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Ordinem in ratione tua usque ad 30 minuta ante tempus receptionis abrogare potes.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Exsecutionem exspectat",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Receptio {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Ordo perfectus – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Bene sapiat!",  # EN: Enjoy!
    "order_completed_body": "Ordo tuus perfectus est. Gratias tibi et iterum vale!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Pro hoc ordine {points} puncta sponte ad programma fidelitatis caffeae addidimus.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Perfectus",  # EN: Completed
    "order_completed_preheader": "Ordo tuus perfectus est. Gratias tibi!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Ordo abrogatus – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Ordo tuus abrogatus est",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Abrogatus",  # EN: Cancelled
    "order_cancelled_by_client": "Hunc ordinem abrogasti.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Ordo a caffea abrogatus est.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Ordo sponte abrogatus est quia caffea eum in tempore non perfecit.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Commonitio receptionis ordinis – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Ordo tuus receptionem exspectat",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Commonitio ordinem tuum hora {time} ad receptionem paratum esse (circa 15 minuta).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Receptio hodie hora {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Reservatio confirmata – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Reservatio confirmata",  # EN: Reservation confirmed
    "res_confirmed_badge": "Confirmata",  # EN: Confirmed
    "res_confirmed_preheader": "Mensa tua te exspectat: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Reservatio mensae tuae statim confirmata est. Mox te videbimus!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Caffea reservationem tuam confirmavit. Mox te videbimus!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Reservationem in ratione tua usque ad 30 minuta ante initium abrogare potes.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Reservatio missa – confirmationem exspectat – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Postulatio reservationis missa",  # EN: Reservation request sent
    "res_pending_body": "Postulatio reservationis tuae ad caffeam missa est. Per litteras electronicas te certiorem faciemus cum caffea decreverit.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Dies: {when}",  # EN: Date: {when}
    "res_declined_subject": "Reservatio recusata – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Reservatio tua recusata est",  # EN: Your reservation was declined
    "res_declined_body": "Infeliciter caffea reservationem tuam hoc tempore accipere non potuit. Quaeso aliud tempus elige.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Recusata",  # EN: Declined
    "res_declined_preheader": "Caffea reservationem hoc tempore accipere non potuit.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Reservatio abrogata – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Reservatio tua abrogata est",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Abrogata",  # EN: Cancelled
    "res_cancelled_by_client": "Hanc reservationem abrogasti.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Reservatio a caffea abrogata est.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Reservatio exspiravit — caffea ante diem non respondit.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Commonitio reservationis – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Reservatio tua appropinquat",  # EN: Your reservation is coming up
    "res_reminder_body": "Commonitio de reservatione mensae tuae hodie hora {time} — mox incipiet.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Reservatio hodie hora {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}