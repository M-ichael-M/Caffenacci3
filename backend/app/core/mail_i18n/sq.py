"""Maile — Albanian (Shqip). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Përshëndetje!",  # EN: Hi!
    "signoff": "Me respekt,\nEkipi i Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Totali",  # EN: Total
    "auto": "Ky mesazh u dërgua automatikisht — ju lutemi mos iu përgjigjni.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafene, menu dhe rezervime në një vend",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} në {time}",  # EN: {date} at {time}
    "footer_local_time": "Oraret shfaqen sipas orës lokale të kafenesë.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Shiko kafenë",  # EN: View the café
    "label_cafe": "Kafeneja",  # EN: Café
    "label_address": "Adresa",  # EN: Address
    "label_pickup": "Marrja",  # EN: Pickup
    "label_term": "Data dhe ora",  # EN: Date and time
    "label_guests": "Të ftuar",  # EN: Guests
    "label_table": "Tavolina",  # EN: Table
    "label_comment": "Komenti juaj",  # EN: Your comment
    "label_status": "Statusi",  # EN: Status
    "status_awaiting": "Në pritje të konfirmimit",  # EN: Awaiting confirmation
    "badge_reminder": "Kujtesë",  # EN: Reminder
    "table_standard": "Tavolinë standarde",  # EN: Standard table
    "table_communal": "Tavolinë e përbashkët",  # EN: Communal table
    "table_special": "Tavolinë speciale",  # EN: Special table
    "table_default": "Tavolinë",  # EN: Table
    "table_desc": "{type}, {seats} vende",  # EN: {type}, {seats} seats
    "owner_note": "Mesazh nga kafeneja: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Porosia u pranua – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Porosia juaj është në pritje të realizimit",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Faleminderit! Porosia juaj është vendosur dhe është në pritje të përgatitjes nga kafeneja. Pagesa bëhet në vend, gjatë marrjes.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Mund ta anuloni porosinë në llogarinë tuaj deri në 30 minuta para orës së marrjes.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Në pritje të realizimit",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Marrja {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Porosia u përfundua – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Ju bëftë mirë!",  # EN: Enjoy!
    "order_completed_body": "Porosia juaj u përfundua. Faleminderit dhe shihemi përsëri!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Për këtë porosi kemi shtuar automatikisht {points} pikë në programin e besnikërisë së kafenesë.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "E përfunduar",  # EN: Completed
    "order_completed_preheader": "Porosia juaj u përfundua. Faleminderit!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Porosia u anulua – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Porosia juaj u anulua",  # EN: Your order has been cancelled
    "order_cancelled_badge": "E anuluar",  # EN: Cancelled
    "order_cancelled_by_client": "Ju e keni anuluar këtë porosi.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Porosia u anulua nga kafeneja.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Porosia u anulua automatikisht sepse kafeneja nuk e përfundoi në kohë.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Kujtesë për marrjen e porosisë – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Porosia juaj po pret për marrje",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Një kujtesë se porosia juaj është gati për marrje në orën {time} (përafërsisht pas 15 minutash).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Marrja sot në orën {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Rezervimi u konfirmua – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Rezervimi u konfirmua",  # EN: Reservation confirmed
    "res_confirmed_badge": "I konfirmuar",  # EN: Confirmed
    "res_confirmed_preheader": "Tavolina juaj po ju pret: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Rezervimi i tavolinës suaj u konfirmua menjëherë. Shihemi së shpejti!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafeneja ka konfirmuar rezervimin tuaj. Shihemi së shpejti!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Mund ta anuloni rezervimin në llogarinë tuaj deri në 30 minuta para orës së fillimit.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Rezervimi u dërgua – në pritje të konfirmimit – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Kërkesa për rezervim u dërgua",  # EN: Reservation request sent
    "res_pending_body": "Kërkesa juaj për rezervim i është dërguar kafenesë. Do t'ju njoftojmë me email sapo kafeneja të marrë një vendim.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Data: {when}",  # EN: Date: {when}
    "res_declined_subject": "Rezervimi u refuzua – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Rezervimi juaj u refuzua",  # EN: Your reservation was declined
    "res_declined_body": "Fatkeqësisht kafeneja nuk mundi ta pranonte rezervimin tuaj për këtë orar. Ju lutemi zgjidhni një orar tjetër.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "I refuzuar",  # EN: Declined
    "res_declined_preheader": "Kafeneja nuk mundi ta pranonte rezervimin për këtë orar.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Rezervimi u anulua – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Rezervimi juaj u anulua",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "I anuluar",  # EN: Cancelled
    "res_cancelled_by_client": "Ju e keni anuluar këtë rezervim.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Rezervimi u anulua nga kafeneja.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Rezervimi skadoi — kafeneja nuk u përgjigj para datës së caktuar.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Kujtesë për rezervimin – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Rezervimi juaj po afron",  # EN: Your reservation is coming up
    "res_reminder_body": "Një kujtesë për rezervimin e tavolinës suaj sot në orën {time} — po fillon së shpejti.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Rezervim sot në orën {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}