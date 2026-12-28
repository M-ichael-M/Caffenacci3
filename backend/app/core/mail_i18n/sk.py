"""Maile — Slovak (Slovenčina). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Ahoj!",  # EN: Hi!
    "signoff": "S pozdravom,\nTím Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Celkom",  # EN: Total
    "auto": "Táto správa bola odoslaná automaticky — neodpovedajte na ňu, prosím.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kaviarne, menu a rezervácie na jednom mieste",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}. {m}. {y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} o {time}",  # EN: {date} at {time}
    "footer_local_time": "Časy sú zobrazené v miestnom čase kaviarne.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Zobraziť kaviareň",  # EN: View the café
    "label_cafe": "Kaviareň",  # EN: Café
    "label_address": "Adresa",  # EN: Address
    "label_pickup": "Vyzdvihnutie",  # EN: Pickup
    "label_term": "Dátum a čas",  # EN: Date and time
    "label_guests": "Hostia",  # EN: Guests
    "label_table": "Stôl",  # EN: Table
    "label_comment": "Váš komentár",  # EN: Your comment
    "label_status": "Stav",  # EN: Status
    "status_awaiting": "Čaká na potvrdenie",  # EN: Awaiting confirmation
    "badge_reminder": "Pripomienka",  # EN: Reminder
    "table_standard": "Štandardný stôl",  # EN: Standard table
    "table_communal": "Spoločný stôl",  # EN: Communal table
    "table_special": "Špeciálny stôl",  # EN: Special table
    "table_default": "Stôl",  # EN: Table
    "table_desc": "{type}, {seats} miest",  # EN: {type}, {seats} seats
    "owner_note": "Správa z kaviarne: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Objednávka prijatá – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Vaša objednávka čaká na vybavenie",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Ďakujeme! Vaša objednávka bola prijatá a čaká na prípravu v kaviarni. Platba prebieha na mieste pri vyzdvihnutí.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Objednávku môžete zrušiť vo svojom účte do 30 minút pred časom vyzdvihnutia.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Čaká na vybavenie",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Vyzdvihnutie {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Objednávka dokončená – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Dobrú chuť!",  # EN: Enjoy!
    "order_completed_body": "Vaša objednávka bola dokončená. Ďakujeme a tešíme sa na vašu ďalšiu návštevu!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Za túto objednávku sme vám automaticky pripísali {points} bodov do vernostného programu kaviarne.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Dokončená",  # EN: Completed
    "order_completed_preheader": "Vaša objednávka bola dokončená. Ďakujeme!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Objednávka zrušená – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Vaša objednávka bola zrušená",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Zrušená",  # EN: Cancelled
    "order_cancelled_by_client": "Túto objednávku ste zrušili.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Objednávku zrušila kaviareň.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Objednávka bola automaticky zrušená, pretože ju kaviareň nevybavila včas.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Pripomienka vyzdvihnutia objednávky – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Vaša objednávka čaká na vyzdvihnutie",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Pripomíname, že vaša objednávka bude pripravená na vyzdvihnutie o {time} (približne o 15 minút).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Vyzdvihnutie dnes o {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Rezervácia potvrdená – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Rezervácia potvrdená",  # EN: Reservation confirmed
    "res_confirmed_badge": "Potvrdená",  # EN: Confirmed
    "res_confirmed_preheader": "Váš stôl na vás čaká: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Vaša rezervácia stola bola okamžite potvrdená. Čoskoro sa vidíme!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kaviareň potvrdila vašu rezerváciu. Čoskoro sa vidíme!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Rezerváciu môžete zrušiť vo svojom účte do 30 minút pred začiatkom.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Rezervácia odoslaná – čaká na potvrdenie – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Žiadosť o rezerváciu odoslaná",  # EN: Reservation request sent
    "res_pending_body": "Vaša žiadosť o rezerváciu bola odoslaná do kaviarne. O rozhodnutí kaviarne vás budeme informovať e-mailom.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Termín: {when}",  # EN: Date: {when}
    "res_declined_subject": "Rezervácia zamietnutá – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Vaša rezervácia bola zamietnutá",  # EN: Your reservation was declined
    "res_declined_body": "Bohužiaľ, kaviareň nemohla prijať vašu rezerváciu na tento termín. Vyberte si, prosím, iný čas.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Zamietnutá",  # EN: Declined
    "res_declined_preheader": "Kaviareň nemohla prijať rezerváciu na tento termín.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Rezervácia zrušená – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Vaša rezervácia bola zrušená",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Zrušená",  # EN: Cancelled
    "res_cancelled_by_client": "Túto rezerváciu ste zrušili.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Rezerváciu zrušila kaviareň.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Rezervácia vypršala — kaviareň neodpovedala pred termínom.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Pripomienka rezervácie – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Vaša rezervácia sa blíži",  # EN: Your reservation is coming up
    "res_reminder_body": "Pripomíname vašu rezerváciu stola dnes o {time} — čoskoro sa začína.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Rezervácia dnes o {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}