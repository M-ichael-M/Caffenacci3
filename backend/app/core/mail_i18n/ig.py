"""Maile — Igbo (Asụsụ Igbo). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Ndewo!",  # EN: Hi!
    "signoff": "Ezigbo ekele,\nNdị otu Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Ngụkọta",  # EN: Total
    "auto": "Ezipụrụ ozi a na-akpaghị aka — biko azaghị ya.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Ụlọ kọfị, menu na ndokwa n'otu ebe",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} n'elekere {time}",  # EN: {date} at {time}
    "footer_local_time": "A na-egosi oge dịka oge mpaghara nke ụlọ kọfị si dị.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Lee ụlọ kọfị",  # EN: View the café
    "label_cafe": "Ụlọ kọfị",  # EN: Café
    "label_address": "Adreesị",  # EN: Address
    "label_pickup": "Nnapụta",  # EN: Pickup
    "label_term": "Ụbọchị na oge",  # EN: Date and time
    "label_guests": "Ndị ọbịa",  # EN: Guests
    "label_table": "Tebụl",  # EN: Table
    "label_comment": "Nkwupụta gị",  # EN: Your comment
    "label_status": "Ọnọdụ",  # EN: Status
    "status_awaiting": "Na-eche nkwenye",  # EN: Awaiting confirmation
    "badge_reminder": "Ncheta",  # EN: Reminder
    "table_standard": "Tebụl nkịtị",  # EN: Standard table
    "table_communal": "Tebụl ọha",  # EN: Communal table
    "table_special": "Tebụl pụrụ iche",  # EN: Special table
    "table_default": "Tebụl",  # EN: Table
    "table_desc": "{type}, oche {seats}",  # EN: {type}, {seats} seats
    "owner_note": "Ozi sitere n'ụlọ kọfị: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Anatala iwu – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Iwu gị na-eche ka e mezuo ya",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Daalụ! Edebela iwu gị ma na-eche ka ụlọ kọfị kwadebe ya. A na-akwụ ụgwọ n'ebe ahụ, mgbe ị na-abịa were ya.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Ị nwere ike ịkagbu iwu ahụ na akaụntụ gị ruo nkeji 30 tupu oge ị ga-abịa were ya.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Na-eche mmezu",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Nnapụta {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Emezuola iwu – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Nwee obi ụtọ!",  # EN: Enjoy!
    "order_completed_body": "Emezuola iwu gị. Daalụ, ka anyị hụkwa ọzọ!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Maka iwu a, anyị tinyere {points} isi na-akpaghị aka na mmemme iguzosi ike n'ihe nke ụlọ kọfị.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Emezuola",  # EN: Completed
    "order_completed_preheader": "Emezuola iwu gị. Daalụ!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Akagbuola iwu – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Akagbuola iwu gị",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Akagbuola",  # EN: Cancelled
    "order_cancelled_by_client": "Ị kagburu iwu a.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Ụlọ kọfị kagburu iwu a.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Akagburu iwu a na-akpaghị aka n'ihi na ụlọ kọfị emezughị ya n'oge.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Ncheta maka iwere iwu – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Iwu gị na-eche ka ị bịa were ya",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Ncheta na iwu gị dị njikere ka ị bịa were ya n'elekere {time} (n'ihe dị ka nkeji 15).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Nnapụta taa n'elekere {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Ekwenyela ndokwa – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Ekwenyela ndokwa",  # EN: Reservation confirmed
    "res_confirmed_badge": "Ekwenyela",  # EN: Confirmed
    "res_confirmed_preheader": "Tebụl gị na-eche: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Ekwenyere ndokwa tebụl gị ozugbo. Ka anyị hụ n'oge na-adịghị anya!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Ụlọ kọfị ekwenyela ndokwa gị. Ka anyị hụ n'oge na-adịghị anya!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Ị nwere ike ịkagbu ndokwa ahụ na akaụntụ gị ruo nkeji 30 tupu oge mmalite.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Ezipụla arịrịọ ndokwa – na-eche nkwenye – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Ezipụla arịrịọ ndokwa",  # EN: Reservation request sent
    "res_pending_body": "Ezipụla arịrịọ ndokwa gị na ụlọ kọfị. Anyị ga-eme ka ị mara site na email ozugbo ụlọ kọfị mere mkpebi.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Ụbọchị: {when}",  # EN: Date: {when}
    "res_declined_subject": "Ajụla ndokwa – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Ajụla ndokwa gị",  # EN: Your reservation was declined
    "res_declined_body": "Ọ dị mwute na ụlọ kọfị enweghị ike ịnabata ndokwa gị maka oge a. Biko họrọ oge ọzọ.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Ajụla",  # EN: Declined
    "res_declined_preheader": "Ụlọ kọfị enweghị ike ịnabata ndokwa maka oge a.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Akagbuola ndokwa – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Akagbuola ndokwa gị",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Akagbuola",  # EN: Cancelled
    "res_cancelled_by_client": "Ị kagburu ndokwa a.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Ụlọ kọfị kagburu ndokwa a.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Ndokwa a emebiela — ụlọ kọfị azaghị tupu ụbọchị ahụ.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Ncheta ndokwa – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ndokwa gị na-abịa nso",  # EN: Your reservation is coming up
    "res_reminder_body": "Ncheta maka ndokwa tebụl gị taa n'elekere {time} — ọ ga-amalite n'oge na-adịghị anya.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Ndokwa taa n'elekere {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}