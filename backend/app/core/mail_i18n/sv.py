"""Maile — Swedish (Svenska). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Hej!",  # EN: Hi!
    "signoff": "Med vänliga hälsningar,\nCaffenacci-teamet",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Totalt",  # EN: Total
    "auto": "Det här meddelandet skickades automatiskt — vänligen svara inte på det.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kaféer, menyer och bokningar på ett ställe",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} kl. {time}",  # EN: {date} at {time}
    "footer_local_time": "Tiderna visas i kaféets lokala tid.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Visa kaféet",  # EN: View the café
    "label_cafe": "Kafé",  # EN: Café
    "label_address": "Adress",  # EN: Address
    "label_pickup": "Avhämtning",  # EN: Pickup
    "label_term": "Datum och tid",  # EN: Date and time
    "label_guests": "Gäster",  # EN: Guests
    "label_table": "Bord",  # EN: Table
    "label_comment": "Din kommentar",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Väntar på bekräftelse",  # EN: Awaiting confirmation
    "badge_reminder": "Påminnelse",  # EN: Reminder
    "table_standard": "Standardbord",  # EN: Standard table
    "table_communal": "Gemensamt bord",  # EN: Communal table
    "table_special": "Specialbord",  # EN: Special table
    "table_default": "Bord",  # EN: Table
    "table_desc": "{type}, {seats} platser",  # EN: {type}, {seats} seats
    "owner_note": "Meddelande från kaféet: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Beställning mottagen – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Din beställning väntar på att bli klar",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Tack! Din beställning har lagts och väntar på att förberedas av kaféet. Betalning sker på plats vid avhämtning.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Du kan avboka beställningen i ditt konto fram till 30 minuter före avhämtningstiden.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Väntar på hantering",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Avhämtning {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Beställning slutförd – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Smaklig måltid!",  # EN: Enjoy!
    "order_completed_body": "Din beställning är klar. Tack och välkommen åter!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "För den här beställningen har vi automatiskt lagt till {points} poäng i kaféets lojalitetsprogram.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Slutförd",  # EN: Completed
    "order_completed_preheader": "Din beställning är klar. Tack!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Beställning avbokad – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Din beställning har avbokats",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Avbokad",  # EN: Cancelled
    "order_cancelled_by_client": "Du avbokade den här beställningen.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Beställningen avbokades av kaféet.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Beställningen avbokades automatiskt eftersom kaféet inte slutförde den i tid.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Påminnelse om avhämtning – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Din beställning väntar på avhämtning",  # EN: Your order is waiting for pickup
    "order_reminder_body": "En påminnelse om att din beställning är redo för avhämtning kl. {time} (om cirka 15 minuter).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Avhämtning idag kl. {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Bokning bekräftad – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Bokning bekräftad",  # EN: Reservation confirmed
    "res_confirmed_badge": "Bekräftad",  # EN: Confirmed
    "res_confirmed_preheader": "Ditt bord väntar: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Din bordsbokning bekräftades direkt. Vi ses snart!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kaféet har bekräftat din bokning. Vi ses snart!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Du kan avboka bokningen i ditt konto fram till 30 minuter före starttiden.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Bokning skickad – väntar på bekräftelse – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Bokningsförfrågan skickad",  # EN: Reservation request sent
    "res_pending_body": "Din bokningsförfrågan har skickats till kaféet. Vi meddelar dig via e-post när kaféet har fattat ett beslut.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Datum: {when}",  # EN: Date: {when}
    "res_declined_subject": "Bokning nekad – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Din bokning nekades",  # EN: Your reservation was declined
    "res_declined_body": "Tyvärr kunde kaféet inte ta emot din bokning för den här tiden. Vänligen välj en annan tid.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Nekad",  # EN: Declined
    "res_declined_preheader": "Kaféet kunde inte ta emot bokningen för den här tiden.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Bokning avbokad – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Din bokning har avbokats",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Avbokad",  # EN: Cancelled
    "res_cancelled_by_client": "Du avbokade den här bokningen.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Bokningen avbokades av kaféet.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Bokningen har löpt ut — kaféet svarade inte före datumet.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Påminnelse om bokning – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Din bokning närmar sig",  # EN: Your reservation is coming up
    "res_reminder_body": "En påminnelse om din bordsbokning idag kl. {time} — den börjar snart.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Bokning idag kl. {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}