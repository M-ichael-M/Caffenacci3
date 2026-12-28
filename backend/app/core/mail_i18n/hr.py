"""Maile — Croatian (Hrvatski). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Pozdrav!",  # EN: Hi!
    "signoff": "Srdačan pozdrav,\nTim Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Ukupno",  # EN: Total
    "auto": "Ova je poruka poslana automatski — molimo nemojte odgovarati na nju.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafići, jelovnici i rezervacije na jednom mjestu",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}.",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} u {time}",  # EN: {date} at {time}
    "footer_local_time": "Vremena su prikazana prema lokalnom vremenu kafića.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Pogledaj kafić",  # EN: View the café
    "label_cafe": "Kafić",  # EN: Café
    "label_address": "Adresa",  # EN: Address
    "label_pickup": "Preuzimanje",  # EN: Pickup
    "label_term": "Datum i vrijeme",  # EN: Date and time
    "label_guests": "Gosti",  # EN: Guests
    "label_table": "Stol",  # EN: Table
    "label_comment": "Vaš komentar",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Čeka potvrdu",  # EN: Awaiting confirmation
    "badge_reminder": "Podsjetnik",  # EN: Reminder
    "table_standard": "Standardni stol",  # EN: Standard table
    "table_communal": "Zajednički stol",  # EN: Communal table
    "table_special": "Posebni stol",  # EN: Special table
    "table_default": "Stol",  # EN: Table
    "table_desc": "{type}, {seats} mjesta",  # EN: {type}, {seats} seats
    "owner_note": "Poruka iz kafića: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Narudžba zaprimljena – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Vaša narudžba čeka na pripremu",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Hvala! Vaša je narudžba predana i čeka na pripremu u kafiću. Plaćanje se vrši na licu mjesta, prilikom preuzimanja.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Narudžbu možete otkazati na svom računu do 30 minuta prije vremena preuzimanja.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Čeka pripremu",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Preuzimanje {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Narudžba dovršena – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Dobar tek!",  # EN: Enjoy!
    "order_completed_body": "Vaša je narudžba dovršena. Hvala i vidimo se ponovno!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Za ovu smo narudžbu automatski dodali {points} bodova u program vjernosti kafića.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Dovršeno",  # EN: Completed
    "order_completed_preheader": "Vaša je narudžba dovršena. Hvala!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Narudžba otkazana – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Vaša je narudžba otkazana",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Otkazano",  # EN: Cancelled
    "order_cancelled_by_client": "Otkazali ste ovu narudžbu.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Narudžbu je otkazao kafić.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Narudžba je automatski otkazana jer je kafić nije dovršio na vrijeme.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Podsjetnik za preuzimanje narudžbe – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Vaša narudžba čeka na preuzimanje",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Podsjetnik da je vaša narudžba spremna za preuzimanje u {time} (za otprilike 15 minuta).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Preuzimanje danas u {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Rezervacija potvrđena – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Rezervacija potvrđena",  # EN: Reservation confirmed
    "res_confirmed_badge": "Potvrđeno",  # EN: Confirmed
    "res_confirmed_preheader": "Vaš stol vas čeka: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Vaša je rezervacija stola odmah potvrđena. Vidimo se uskoro!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafić je potvrdio vašu rezervaciju. Vidimo se uskoro!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Rezervaciju možete otkazati na svom računu do 30 minuta prije početka.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Zahtjev za rezervaciju poslan – čeka potvrdu – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Zahtjev za rezervaciju poslan",  # EN: Reservation request sent
    "res_pending_body": "Vaš je zahtjev za rezervaciju poslan kafiću. Obavijestit ćemo vas e-poštom čim kafić donese odluku.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Datum: {when}",  # EN: Date: {when}
    "res_declined_subject": "Rezervacija odbijena – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Vaša je rezervacija odbijena",  # EN: Your reservation was declined
    "res_declined_body": "Nažalost, kafić nije mogao prihvatiti vašu rezervaciju za ovaj termin. Molimo odaberite drugo vrijeme.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Odbijeno",  # EN: Declined
    "res_declined_preheader": "Kafić nije mogao prihvatiti rezervaciju za ovaj termin.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Rezervacija otkazana – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Vaša je rezervacija otkazana",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Otkazano",  # EN: Cancelled
    "res_cancelled_by_client": "Otkazali ste ovu rezervaciju.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Rezervaciju je otkazao kafić.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Rezervacija je istekla — kafić nije odgovorio prije termina.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Podsjetnik za rezervaciju – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Vaša se rezervacija bliži",  # EN: Your reservation is coming up
    "res_reminder_body": "Podsjetnik na vašu rezervaciju stola danas u {time} — uskoro počinje.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Rezervacija danas u {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}