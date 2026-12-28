"""Maile — Afrikaans (Afrikaans). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
# -*- coding: utf-8 -*-
STRINGS = {
    "hello": "Hallo!",  # EN: Hi!
    "signoff": "Vriendelike groete,\nDie Caffenacci-span",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Totaal",  # EN: Total
    "auto": "Hierdie boodskap is outomaties gestuur — moet asseblief nie daarop antwoord nie.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafees, spyskaarte en besprekings op een plek",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} om {time}",  # EN: {date} at {time}
    "footer_local_time": "Tye word in die kafee se plaaslike tyd gewys.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Bekyk die kafee",  # EN: View the café
    "label_cafe": "Kafee",  # EN: Café
    "label_address": "Adres",  # EN: Address
    "label_pickup": "Afhaal",  # EN: Pickup
    "label_term": "Datum en tyd",  # EN: Date and time
    "label_guests": "Gaste",  # EN: Guests
    "label_table": "Tafel",  # EN: Table
    "label_comment": "Jou opmerking",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Wag vir bevestiging",  # EN: Awaiting confirmation
    "badge_reminder": "Herinnering",  # EN: Reminder
    "table_standard": "Standaardtafel",  # EN: Standard table
    "table_communal": "Gemeenskaplike tafel",  # EN: Communal table
    "table_special": "Spesiale tafel",  # EN: Special table
    "table_default": "Tafel",  # EN: Table
    "table_desc": "{type}, {seats} sitplekke",  # EN: {type}, {seats} seats
    "owner_note": "Boodskap van die kafee: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Bestelling ontvang – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Jou bestelling wag om voorberei te word",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Dankie! Jou bestelling is geplaas en wag om deur die kafee voorberei te word. Betaling geskied op die plek met afhaal.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Jy kan die bestelling in jou rekening kanselleer tot 30 minute voor die afhaaltyd.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Wag vir verwerking",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Afhaal {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Bestelling voltooi – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Geniet dit!",  # EN: Enjoy!
    "order_completed_body": "Jou bestelling is voltooi. Dankie en tot siens!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Vir hierdie bestelling het ons outomaties {points} punte by die kafee se lojaliteitsprogram gevoeg.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Voltooi",  # EN: Completed
    "order_completed_preheader": "Jou bestelling is voltooi. Dankie!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Bestelling gekanselleer – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Jou bestelling is gekanselleer",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Gekanselleer",  # EN: Cancelled
    "order_cancelled_by_client": "Jy het hierdie bestelling gekanselleer.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Die bestelling is deur die kafee gekanselleer.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Die bestelling is outomaties gekanselleer omdat die kafee dit nie betyds voltooi het nie.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Herinnering vir bestellingafhaal – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Jou bestelling wag om afgehaal te word",  # EN: Your order is waiting for pickup
    "order_reminder_body": "'n Herinnering dat jou bestelling om {time} (oor ongeveer 15 minute) gereed is om afgehaal te word.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Afhaal vandag om {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Bespreking bevestig – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Bespreking bevestig",  # EN: Reservation confirmed
    "res_confirmed_badge": "Bevestig",  # EN: Confirmed
    "res_confirmed_preheader": "Jou tafel wag: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Jou tafelbespreking is dadelik bevestig. Sien jou binnekort!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Die kafee het jou bespreking bevestig. Sien jou binnekort!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Jy kan die bespreking in jou rekening kanselleer tot 30 minute voor die begintyd.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Bespreking gestuur – wag vir bevestiging – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Besprekingsversoek gestuur",  # EN: Reservation request sent
    "res_pending_body": "Jou besprekingsversoek is na die kafee gestuur. Ons sal jou per e-pos laat weet sodra die kafee 'n besluit neem.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Datum: {when}",  # EN: Date: {when}
    "res_declined_subject": "Bespreking afgekeur – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Jou bespreking is afgekeur",  # EN: Your reservation was declined
    "res_declined_body": "Ongelukkig kon die kafee nie jou bespreking vir hierdie tyd aanvaar nie. Kies asseblief 'n ander tyd.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Afgekeur",  # EN: Declined
    "res_declined_preheader": "Die kafee kon nie die bespreking vir hierdie tyd aanvaar nie.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Bespreking gekanselleer – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Jou bespreking is gekanselleer",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Gekanselleer",  # EN: Cancelled
    "res_cancelled_by_client": "Jy het hierdie bespreking gekanselleer.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Die bespreking is deur die kafee gekanselleer.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Die bespreking het verval — die kafee het nie voor die datum gereageer nie.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Besprekingsherinnering – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Jou bespreking kom nader",  # EN: Your reservation is coming up
    "res_reminder_body": "'n Herinnering oor jou tafelbespreking vandag om {time} — dit begin binnekort.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Bespreking vandag om {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}