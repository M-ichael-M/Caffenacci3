"""Maile — Malagasy (Malagasy). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Salama!",  # EN: Hi!
    "signoff": "Mirary soa, \nNy ekipan'ny Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Totaly",  # EN: Total
    "auto": "Nalefa ho azy ity hafatra ity — azafady, aza mamaly azy.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafe, lisitry ny sakafo ary famandrihana toerana ao amin'ny toerana iray",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} amin'ny {time}",  # EN: {date} at {time}
    "footer_local_time": "Aseho amin'ny ora eo an-toerana ao amin'ny kafe ny ora.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Hijery ny kafe",  # EN: View the café
    "label_cafe": "Kafe",  # EN: Café
    "label_address": "Adiresy",  # EN: Address
    "label_pickup": "Fakana ny kaomandy",  # EN: Pickup
    "label_term": "Daty sy ora",  # EN: Date and time
    "label_guests": "Mpanjifa",  # EN: Guests
    "label_table": "Latabatra",  # EN: Table
    "label_comment": "Ny fanamarihanao",  # EN: Your comment
    "label_status": "Sata",  # EN: Status
    "status_awaiting": "Miandry fanamafisana",  # EN: Awaiting confirmation
    "badge_reminder": "Fampahatsiahivana",  # EN: Reminder
    "table_standard": "Latabatra mahazatra",  # EN: Standard table
    "table_communal": "Latabatra iraisana",  # EN: Communal table
    "table_special": "Latabatra manokana",  # EN: Special table
    "table_default": "Latabatra",  # EN: Table
    "table_desc": "{type}, seza {seats}",  # EN: {type}, {seats} seats
    "owner_note": "Hafatra avy amin'ny kafe: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Voaray ny kaomandy – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Miandry fanomanana ny kaomandinao",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Misaotra! Voaray ny kaomandinao ary miandry ny fikarakaran'ny kafe azy. Eo an-toerana no atao ny fandoavam-bola, rehefa maka ny kaomandy.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Azonao foanana ao amin'ny kaontinao ny kaomandy hatramin'ny 30 minitra alohan'ny fotoana fakana azy.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Miandry fanomanana",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Fakana {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Vita ny kaomandy – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Mazotoa homana!",  # EN: Enjoy!
    "order_completed_body": "Vita ny kaomandinao. Misaotra indrindra ary mandra-pihaona!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Ho an'ity kaomandy ity dia nampidirinay ho azy ny isa {points} tao amin'ny fandaharan'asa fanomezana valisoa an'ny kafe.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Vita",  # EN: Completed
    "order_completed_preheader": "Vita ny kaomandinao. Misaotra!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Nofoanana ny kaomandy – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Nofoanana ny kaomandinao",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Nofoanana",  # EN: Cancelled
    "order_cancelled_by_client": "Nofoananao ity kaomandy ity.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Nofoanan'ny kafe ny kaomandy.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Nofoanana ho azy ny kaomandy satria tsy nahavita izany ara-potoana ny kafe.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Fampahatsiahivana ny fakana kaomandy – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Miandry hokainina ny kaomandinao",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Fampahatsiahivana fa vonona hokainina amin'ny {time} ny kaomandinao (afaka 15 minitra eo ho eo).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Fakana anio amin'ny {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Voamarina ny famandrihana – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Voamarina ny famandrihana",  # EN: Reservation confirmed
    "res_confirmed_badge": "Voamarina",  # EN: Confirmed
    "res_confirmed_preheader": "Miandry anao ny latabatrao: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Voamarina avy hatrany ny famandrihana latabatra nataonao. Mandra-pihaona tsy ho ela!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Nanamafy ny famandrihanao ny kafe. Mandra-pihaona tsy ho ela!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Azonao foanana ao amin'ny kaontinao ny famandrihana hatramin'ny 30 minitra alohan'ny ora fanombohana.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Nalefa ny famandrihana – miandry fanamafisana – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Nalefa ny fangatahana famandrihana",  # EN: Reservation request sent
    "res_pending_body": "Nalefa any amin'ny kafe ny fangatahana famandrihana nataonao. Hampandre anao amin'ny alalan'ny mailaka izahay rehefa manapa-kevitra ny kafe.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Daty: {when}",  # EN: Date: {when}
    "res_declined_subject": "Nolavina ny famandrihana – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Nolavina ny famandrihanao",  # EN: Your reservation was declined
    "res_declined_body": "Indrisy fa tsy afaka nanaiky ny famandrihanao ho an'io ora io ny kafe. Azafady, misafidiana ora hafa.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Nolavina",  # EN: Declined
    "res_declined_preheader": "Tsy afaka nanaiky ny famandrihana ho an'io ora io ny kafe.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Nofoanana ny famandrihana – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Nofoanana ny famandrihanao",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Nofoanana",  # EN: Cancelled
    "res_cancelled_by_client": "Nofoananao ity famandrihana ity.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Nofoanan'ny kafe ny famandrihana.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Lany daty ny famandrihana — tsy namaly ny kafe talohan'ny daty voatondro.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Fampahatsiahivana famandrihana – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ho avy tsy ho ela ny famandrihanao",  # EN: Your reservation is coming up
    "res_reminder_body": "Fampahatsiahivana momba ny famandrihana latabatra nataonao anio amin'ny {time} — efa hanomboka tsy ho ela izany.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Famandrihana anio amin'ny {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}