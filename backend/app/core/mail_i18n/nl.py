"""Maile — Dutch (Nederlands). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Hoi!",  # EN: Hi!
    "signoff": "Met vriendelijke groet,\nHet Caffenacci-team",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Totaal",  # EN: Total
    "auto": "Dit bericht is automatisch verzonden — reageer hier niet op.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Cafés, menu's en reserveringen op één plek",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}-{m}-{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} om {time}",  # EN: {date} at {time}
    "footer_local_time": "Tijden worden weergegeven in de lokale tijd van het café.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Bekijk het café",  # EN: View the café
    "label_cafe": "Café",  # EN: Café
    "label_address": "Adres",  # EN: Address
    "label_pickup": "Afhalen",  # EN: Pickup
    "label_term": "Datum en tijd",  # EN: Date and time
    "label_guests": "Gasten",  # EN: Guests
    "label_table": "Tafel",  # EN: Table
    "label_comment": "Jouw opmerking",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "In afwachting van bevestiging",  # EN: Awaiting confirmation
    "badge_reminder": "Herinnering",  # EN: Reminder
    "table_standard": "Standaard tafel",  # EN: Standard table
    "table_communal": "Gemeenschappelijke tafel",  # EN: Communal table
    "table_special": "Speciale tafel",  # EN: Special table
    "table_default": "Tafel",  # EN: Table
    "table_desc": "{type}, {seats} zitplaatsen",  # EN: {type}, {seats} seats
    "owner_note": "Bericht van het café: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Bestelling ontvangen – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Je bestelling wacht op verwerking",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Bedankt! Je bestelling is geplaatst en wacht om door het café te worden bereid. Betalen doe je ter plaatse bij het afhalen.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Je kunt de bestelling in je account annuleren tot 30 minuten voor de afhaaltijd.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "In afwachting van verwerking",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Afhalen {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Bestelling voltooid – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Geniet ervan!",  # EN: Enjoy!
    "order_completed_body": "Je bestelling is voltooid. Bedankt en tot de volgende keer!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Voor deze bestelling hebben we automatisch {points} ptn. toegevoegd aan het loyaliteitsprogramma van het café.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Voltooid",  # EN: Completed
    "order_completed_preheader": "Je bestelling is voltooid. Bedankt!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Bestelling geannuleerd – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Je bestelling is geannuleerd",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Geannuleerd",  # EN: Cancelled
    "order_cancelled_by_client": "Je hebt deze bestelling geannuleerd.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "De bestelling is door het café geannuleerd.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "De bestelling is automatisch geannuleerd omdat het café deze niet op tijd heeft voltooid.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Herinnering voor afhalen bestelling – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Je bestelling staat klaar om af te halen",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Ter herinnering: je bestelling staat om {time} klaar om af te halen (over ongeveer 15 minuten).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Vandaag afhalen om {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Reservering bevestigd – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Reservering bevestigd",  # EN: Reservation confirmed
    "res_confirmed_badge": "Bevestigd",  # EN: Confirmed
    "res_confirmed_preheader": "Je tafel staat klaar: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Je tafelreservering is direct bevestigd. Tot snel!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Het café heeft je reservering bevestigd. Tot snel!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Je kunt de reservering in je account annuleren tot 30 minuten voor de begintijd.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Reservering verzonden – in afwachting van bevestiging – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Reserveringsaanvraag verzonden",  # EN: Reservation request sent
    "res_pending_body": "Je reserveringsaanvraag is naar het café verzonden. We laten je per e-mail weten zodra het café een beslissing heeft genomen.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Datum: {when}",  # EN: Date: {when}
    "res_declined_subject": "Reservering afgewezen – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Je reservering is afgewezen",  # EN: Your reservation was declined
    "res_declined_body": "Helaas kon het café je reservering voor dit tijdstip niet accepteren. Kies een ander tijdstip.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Afgewezen",  # EN: Declined
    "res_declined_preheader": "Het café kon de reservering voor dit tijdstip niet accepteren.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Reservering geannuleerd – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Je reservering is geannuleerd",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Geannuleerd",  # EN: Cancelled
    "res_cancelled_by_client": "Je hebt deze reservering geannuleerd.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "De reservering is door het café geannuleerd.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "De reservering is verlopen — het café heeft niet voor de datum gereageerd.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Herinnering voor reservering – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Je reservering komt eraan",  # EN: Your reservation is coming up
    "res_reminder_body": "Ter herinnering aan je tafelreservering vandaag om {time} — deze begint bijna.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Reservering vandaag om {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}