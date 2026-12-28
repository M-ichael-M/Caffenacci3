"""Maile — Italian (Italiano). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Ciao!",  # EN: Hi!
    "signoff": "Cordiali saluti,\nIl team Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Totale",  # EN: Total
    "auto": "Questo messaggio è stato inviato automaticamente — si prega di non rispondere.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Caffetterie, menu e prenotazioni in un unico posto",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} alle {time}",  # EN: {date} at {time}
    "footer_local_time": "Gli orari sono indicati nell'ora locale della caffetteria.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Visualizza la caffetteria",  # EN: View the café
    "label_cafe": "Caffetteria",  # EN: Café
    "label_address": "Indirizzo",  # EN: Address
    "label_pickup": "Ritiro",  # EN: Pickup
    "label_term": "Data e ora",  # EN: Date and time
    "label_guests": "Ospiti",  # EN: Guests
    "label_table": "Tavolo",  # EN: Table
    "label_comment": "Il tuo commento",  # EN: Your comment
    "label_status": "Stato",  # EN: Status
    "status_awaiting": "In attesa di conferma",  # EN: Awaiting confirmation
    "badge_reminder": "Promemoria",  # EN: Reminder
    "table_standard": "Tavolo standard",  # EN: Standard table
    "table_communal": "Tavolo condiviso",  # EN: Communal table
    "table_special": "Tavolo speciale",  # EN: Special table
    "table_default": "Tavolo",  # EN: Table
    "table_desc": "{type}, {seats} posti",  # EN: {type}, {seats} seats
    "owner_note": "Messaggio dalla caffetteria: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Ordine ricevuto – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Il tuo ordine è in attesa di preparazione",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Grazie! Il tuo ordine è stato effettuato ed è in attesa di essere preparato dalla caffetteria. Il pagamento si effettua sul posto, al momento del ritiro.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Puoi annullare l'ordine nel tuo account fino a 30 minuti prima dell'orario di ritiro.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "In attesa di preparazione",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Ritiro {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Ordine completato – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Buon appetito!",  # EN: Enjoy!
    "order_completed_body": "Il tuo ordine è stato completato. Grazie e a presto!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Per questo ordine abbiamo aggiunto automaticamente {points} pt al programma fedeltà della caffetteria.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Completato",  # EN: Completed
    "order_completed_preheader": "Il tuo ordine è stato completato. Grazie!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Ordine annullato – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Il tuo ordine è stato annullato",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Annullato",  # EN: Cancelled
    "order_cancelled_by_client": "Hai annullato questo ordine.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "L'ordine è stato annullato dalla caffetteria.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "L'ordine è stato annullato automaticamente perché la caffetteria non lo ha completato in tempo.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Promemoria ritiro ordine – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Il tuo ordine è pronto per il ritiro",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Ti ricordiamo che il tuo ordine sarà pronto per il ritiro alle {time} (tra circa 15 minuti).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Ritiro oggi alle {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Prenotazione confermata – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Prenotazione confermata",  # EN: Reservation confirmed
    "res_confirmed_badge": "Confermata",  # EN: Confirmed
    "res_confirmed_preheader": "Il tuo tavolo ti aspetta: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "La tua prenotazione del tavolo è stata confermata immediatamente. A presto!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "La caffetteria ha confermato la tua prenotazione. A presto!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Puoi annullare la prenotazione nel tuo account fino a 30 minuti prima dell'orario di inizio.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Prenotazione inviata – in attesa di conferma – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Richiesta di prenotazione inviata",  # EN: Reservation request sent
    "res_pending_body": "La tua richiesta di prenotazione è stata inviata alla caffetteria. Ti faremo sapere via email non appena la caffetteria avrà preso una decisione.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Data: {when}",  # EN: Date: {when}
    "res_declined_subject": "Prenotazione rifiutata – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "La tua prenotazione è stata rifiutata",  # EN: Your reservation was declined
    "res_declined_body": "Purtroppo la caffetteria non ha potuto accettare la tua prenotazione per questo orario. Si prega di scegliere un altro orario.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Rifiutata",  # EN: Declined
    "res_declined_preheader": "La caffetteria non ha potuto accettare la prenotazione per questo orario.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Prenotazione annullata – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "La tua prenotazione è stata annullata",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Annullata",  # EN: Cancelled
    "res_cancelled_by_client": "Hai annullato questa prenotazione.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "La prenotazione è stata annullata dalla caffetteria.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "La prenotazione è scaduta — la caffetteria non ha risposto prima della data.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Promemoria prenotazione – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "La tua prenotazione si avvicina",  # EN: Your reservation is coming up
    "res_reminder_body": "Ti ricordiamo la tua prenotazione del tavolo oggi alle {time} — inizierà tra poco.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Prenotazione oggi alle {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}