"""Maile — Latvian (Latviešu valoda). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Sveiki!",  # EN: Hi!
    "signoff": "Ar cieņu,\nCaffenacci komanda",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Kopā",  # EN: Total
    "auto": "Šī ziņa tika nosūtīta automātiski — lūdzu, neatbildiet uz to.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafejnīcas, ēdienkartes un rezervācijas vienuviet",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date}, plkst. {time}",  # EN: {date} at {time}
    "footer_local_time": "Laiks tiek rādīts pēc kafejnīcas vietējā laika.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Skatīt kafejnīcu",  # EN: View the café
    "label_cafe": "Kafejnīca",  # EN: Café
    "label_address": "Adrese",  # EN: Address
    "label_pickup": "Saņemšana",  # EN: Pickup
    "label_term": "Datums un laiks",  # EN: Date and time
    "label_guests": "Viesi",  # EN: Guests
    "label_table": "Galdiņš",  # EN: Table
    "label_comment": "Jūsu komentārs",  # EN: Your comment
    "label_status": "Statuss",  # EN: Status
    "status_awaiting": "Gaida apstiprinājumu",  # EN: Awaiting confirmation
    "badge_reminder": "Atgādinājums",  # EN: Reminder
    "table_standard": "Standarta galdiņš",  # EN: Standard table
    "table_communal": "Kopīgais galdiņš",  # EN: Communal table
    "table_special": "Īpašais galdiņš",  # EN: Special table
    "table_default": "Galdiņš",  # EN: Table
    "table_desc": "{type}, {seats} vietas",  # EN: {type}, {seats} seats
    "owner_note": "Ziņa no kafejnīcas: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Pasūtījums saņemts – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Jūsu pasūtījums gaida izpildi",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Paldies! Jūsu pasūtījums ir veikts un gaida, kad kafejnīca to sagatavos. Apmaksa tiek veikta uz vietas, saņemot pasūtījumu.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Pasūtījumu varat atcelt savā kontā līdz 30 minūtēm pirms saņemšanas laika.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Gaida izpildi",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Saņemšana {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Pasūtījums izpildīts – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Labu apetīti!",  # EN: Enjoy!
    "order_completed_body": "Jūsu pasūtījums ir izpildīts. Paldies un uz tikšanos atkal!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Par šo pasūtījumu mēs automātiski pievienojām {points} punktus kafejnīcas lojalitātes programmai.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Izpildīts",  # EN: Completed
    "order_completed_preheader": "Jūsu pasūtījums ir izpildīts. Paldies!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Pasūtījums atcelts – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Jūsu pasūtījums ir atcelts",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Atcelts",  # EN: Cancelled
    "order_cancelled_by_client": "Jūs atcēlāt šo pasūtījumu.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Pasūtījumu atcēla kafejnīca.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Pasūtījums tika atcelts automātiski, jo kafejnīca to neizpildīja laikā.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Atgādinājums par pasūtījuma saņemšanu – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Jūsu pasūtījums gaida saņemšanu",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Atgādinām, ka jūsu pasūtījums ir gatavs saņemšanai plkst. {time} (aptuveni pēc 15 minūtēm).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Saņemšana šodien plkst. {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Rezervācija apstiprināta – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Rezervācija apstiprināta",  # EN: Reservation confirmed
    "res_confirmed_badge": "Apstiprināta",  # EN: Confirmed
    "res_confirmed_preheader": "Jūsu galdiņš gaida: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Jūsu galdiņa rezervācija tika apstiprināta uzreiz. Uz drīzu tikšanos!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafejnīca ir apstiprinājusi jūsu rezervāciju. Uz drīzu tikšanos!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Rezervāciju varat atcelt savā kontā līdz 30 minūtēm pirms sākuma laika.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Rezervācija nosūtīta – gaida apstiprinājumu – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Rezervācijas pieprasījums nosūtīts",  # EN: Reservation request sent
    "res_pending_body": "Jūsu rezervācijas pieprasījums ir nosūtīts kafejnīcai. Mēs jūs informēsim pa e-pastu, tiklīdz kafejnīca pieņems lēmumu.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Datums: {when}",  # EN: Date: {when}
    "res_declined_subject": "Rezervācija noraidīta – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Jūsu rezervācija tika noraidīta",  # EN: Your reservation was declined
    "res_declined_body": "Diemžēl kafejnīca nevarēja pieņemt jūsu rezervāciju šim laikam. Lūdzu, izvēlieties citu laiku.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Noraidīta",  # EN: Declined
    "res_declined_preheader": "Kafejnīca nevarēja pieņemt rezervāciju šim laikam.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Rezervācija atcelta – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Jūsu rezervācija ir atcelta",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Atcelta",  # EN: Cancelled
    "res_cancelled_by_client": "Jūs atcēlāt šo rezervāciju.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Rezervāciju atcēla kafejnīca.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Rezervācijas termiņš ir beidzies — kafejnīca neatbildēja pirms norādītā datuma.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Atgādinājums par rezervāciju – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Jūsu rezervācija tuvojas",  # EN: Your reservation is coming up
    "res_reminder_body": "Atgādinājums par jūsu galdiņa rezervāciju šodien plkst. {time} — tā drīz sāksies.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Rezervācija šodien plkst. {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}