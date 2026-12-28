"""Maile — Icelandic (Íslenska). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Hæ!",  # EN: Hi!
    "signoff": "Bestu kveðjur,\nCaffenacci teymið",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Samtals",  # EN: Total
    "auto": "Þessi skilaboð voru send sjálfkrafa — vinsamlegast svaraðu þeim ekki.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kaffihús, matseðlar og borðapantanir á einum stað",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} kl. {time}",  # EN: {date} at {time}
    "footer_local_time": "Tímar eru sýndir á staðartíma kaffihússins.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Skoða kaffihúsið",  # EN: View the café
    "label_cafe": "Kaffihús",  # EN: Café
    "label_address": "Heimilisfang",  # EN: Address
    "label_pickup": "Sótthreint / Sótt",  # EN: Pickup
    "label_term": "Dagsetning og tími",  # EN: Date and time
    "label_guests": "Gestir",  # EN: Guests
    "label_table": "Borð",  # EN: Table
    "label_comment": "Athugasemd þín",  # EN: Your comment
    "label_status": "Staða",  # EN: Status
    "status_awaiting": "Bíður staðfestingar",  # EN: Awaiting confirmation
    "badge_reminder": "Áminning",  # EN: Reminder
    "table_standard": "Venjulegt borð",  # EN: Standard table
    "table_communal": "Sameiginlegt borð",  # EN: Communal table
    "table_special": "Sérstakt borð",  # EN: Special table
    "table_default": "Borð",  # EN: Table
    "table_desc": "{type}, {seats} sæti",  # EN: {type}, {seats} seats
    "owner_note": "Skilaboð frá kaffihúsinu: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Pöntun móttekin – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Pöntunin þín bíður afgreiðslu",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Takk fyrir! Pöntunin þín hefur verið lögð inn og bíður þess að verða tilbúin hjá kaffihúsinu. Greiðsla fer fram á staðnum þegar pöntunin er sótt.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Þú getur hætt við pöntunina á reikningnum þínum allt að 30 mínútum fyrir áætlaðan sóknartíma.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Bíður afgreiðslu",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Sótt {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Pöntun tilbúin / lokið – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Verði þér að góðu!",  # EN: Enjoy!
    "order_completed_body": "Pöntun þinni er lokið. Takk fyrir og sjáumst aftur!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Fyrir þessa pöntun bættum við sjálfkrafa {points} punktum við vildarkerfi kaffihússins.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Lokið",  # EN: Completed
    "order_completed_preheader": "Pöntun þinni er lokið. Takk fyrir!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Pöntun aflýst – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Pöntun þinni hefur verið aflýst",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Aflýst",  # EN: Cancelled
    "order_cancelled_by_client": "Þú aflýstir þessari pöntun.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Kaffihúsið aflýsti pöntuninni.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Pöntuninni var aflýst sjálfkrafa þar sem kaffihúsið náði ekki að afgreiða hana á réttum tíma.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Áminning um að sækja pöntun – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Pöntunin þín bíður þess að verða sótt",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Áminning um að pöntunin þín verður tilbúin til afhendingar kl. {time} (eftir um 15 mínútur).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Sótt í dag kl. {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Borðapöntun staðfest – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Borðapöntun staðfest",  # EN: Reservation confirmed
    "res_confirmed_badge": "Staðfest",  # EN: Confirmed
    "res_confirmed_preheader": "Borðið þitt bíður: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Borðapöntunin þín var staðfest samstundis. Sjáumst bráðum!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kaffihúsið hefur staðfest borðapöntunina þína. Sjáumst bráðum!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Þú getur aflýst borðapöntuninni á reikningnum þínum allt að 30 mínútum fyrir upphafstíma.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Borðapöntun send – bíður staðfestingar – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Beiðni um borðapöntun send",  # EN: Reservation request sent
    "res_pending_body": "Beiðni þín um borðapöntun hefur verið send til kaffihússins. Við látum þig vita í tölvupósti um leið og kaffihúsið tekur ákvörðun.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Dagsetning: {when}",  # EN: Date: {when}
    "res_declined_subject": "Borðapöntun hafnað – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Borðapöntun þinni var hafnað",  # EN: Your reservation was declined
    "res_declined_body": "Því miður gat kaffihúsið ekki samþykkt borðapöntunina þína á þessum tíma. Vinsamlegast veldu annan tíma.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Hafnað",  # EN: Declined
    "res_declined_preheader": "Kaffihúsið gat ekki samþykkt borðapöntunina á þessum tíma.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Borðapöntun aflýst – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Borðapöntun þinni hefur verið aflýst",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Aflýst",  # EN: Cancelled
    "res_cancelled_by_client": "Þú aflýstir þessari borðapöntun.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Kaffihúsið aflýsti borðapöntuninni.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Borðapöntunin rann út — kaffihúsið svaraði ekki fyrir áætlaðan tíma.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Áminning um borðapöntun – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Borðapöntunin þín nálgast",  # EN: Your reservation is coming up
    "res_reminder_body": "Áminning um borðapöntunina þína í dag kl. {time} — hún hefst bráðum.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Borðapöntun í dag kl. {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}