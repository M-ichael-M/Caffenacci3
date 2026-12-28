"""Maile — Luxembourgish (Lëtzebuergesch). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Moien!",  # EN: Hi!
    "signoff": "Mat beschte Gréiss,\nÄert Caffenacci-Team",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Total",  # EN: Total
    "auto": "Dës Noriicht gouf automatesch geschéckt — äntwert wgl. net dorop.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Caféen, Menue a Reservatiounen op enger Plaz",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} um {time}",  # EN: {date} at {time}
    "footer_local_time": "D'Zäite ginn an der lokaler Zäit vum Café ugewisen.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "De Café ukucken",  # EN: View the café
    "label_cafe": "Café",  # EN: Café
    "label_address": "Adress",  # EN: Address
    "label_pickup": "Ofhuelen",  # EN: Pickup
    "label_term": "Datum an Zäit",  # EN: Date and time
    "label_guests": "Gäscht",  # EN: Guests
    "label_table": "Dësch",  # EN: Table
    "label_comment": "Äre Kommentar",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Waart op Bestätegung",  # EN: Awaiting confirmation
    "badge_reminder": "Erënnerung",  # EN: Reminder
    "table_standard": "Standarddësch",  # EN: Standard table
    "table_communal": "Gemeinschaftsdësch",  # EN: Communal table
    "table_special": "Spezialdësch",  # EN: Special table
    "table_default": "Dësch",  # EN: Table
    "table_desc": "{type}, {seats} Plazen",  # EN: {type}, {seats} seats
    "owner_note": "Noriicht vum Café: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Bestellung kritt – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Är Bestellung waart op d'Zoubereedung",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Merci! Är Bestellung gouf ofginn a waart drop, vum Café virbereet ze ginn. Bezuelt gëtt op der Plaz, beim Ofhuelen.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Dir kënnt d'Bestellung an Ärem Kont bis zu 30 Minutte virun der Ofhuelzäit annuléieren.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Waart op Zoubereedung",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Ofhuelen {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Bestellung fäerdeg – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Gudden Appetit!",  # EN: Enjoy!
    "order_completed_body": "Är Bestellung ass fäerdeg. Merci a bis geschwënn!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Fir dës Bestellung hu mir automatesch {points} Punkten an de Loyalitéitsprogramm vum Café bäigefüügt.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Fäerdeg",  # EN: Completed
    "order_completed_preheader": "Är Bestellung ass fäerdeg. Merci!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Bestellung annuléiert – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Är Bestellung gouf annuléiert",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Annuléiert",  # EN: Cancelled
    "order_cancelled_by_client": "Dir hutt dës Bestellung annuléiert.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "D'Bestellung gouf vum Café annuléiert.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "D'Bestellung gouf automatesch annuléiert, well de Café se net mat Zäit fäerdeg gemaach huet.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Erënnerung un d'Ofhuelen – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Är Bestellung waart op d'Ofhuelen",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Eng Erënnerung, datt Är Bestellung um {time} prett ass fir ofzehuelen (a ronn 15 Minutten).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Ofhuelen haut um {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Reservatioun bestätegt – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Reservatioun bestätegt",  # EN: Reservation confirmed
    "res_confirmed_badge": "Bestätegt",  # EN: Confirmed
    "res_confirmed_preheader": "Ären Dësch waart: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Är Dëschreservatioun gouf direkt bestätegt. Bis geschwënn!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "De Café huet Är Reservatioun bestätegt. Bis geschwënn!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Dir kënnt d'Reservatioun an Ärem Kont bis zu 30 Minutte virum Ufank annuléieren.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Reservatioun geschéckt – waart op Bestätegung – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Reservatiounsufro geschéckt",  # EN: Reservation request sent
    "res_pending_body": "Är Reservatiounsufro gouf un de Café geschéckt. Mir ginn Iech per E-Mail Bescheed, soubal de Café eng Decisioun geholl huet.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Datum: {when}",  # EN: Date: {when}
    "res_declined_subject": "Reservatioun refuséiert – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Är Reservatioun gouf refuséiert",  # EN: Your reservation was declined
    "res_declined_body": "Leider konnt de Café Är Reservatioun fir dës Zäit net unhuelen. Wielt wgl. eng aner Zäit.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Refuséiert",  # EN: Declined
    "res_declined_preheader": "De Café konnt d'Reservatioun fir dës Zäit net unhuelen.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Reservatioun annuléiert – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Är Reservatioun gouf annuléiert",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Annuléiert",  # EN: Cancelled
    "res_cancelled_by_client": "Dir hutt dës Reservatioun annuléiert.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "D'Reservatioun gouf vum Café annuléiert.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "D'Reservatioun ass ofgelaf — de Café huet virum Datum net geäntwert.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Erënnerung un Är Reservatioun – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Är Reservatioun ass geschwënn",  # EN: Your reservation is coming up
    "res_reminder_body": "Eng Erënnerung un Är Dëschreservatioun haut um {time} — et geet geschwënn lass.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Reservatioun haut um {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}