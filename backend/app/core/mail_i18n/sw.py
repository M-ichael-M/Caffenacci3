"""Maile — Swahili (Kiswahili). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Habari!",  # EN: Hi!
    "signoff": "Kwa heshima,\nTimu ya Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Jumla",  # EN: Total
    "auto": "Ujumbe huu umetumwa kiotomatiki — tafadhali usijibu.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Mikahawa, menyu na nafasi za meza mahali pamoja",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} saa {time}",  # EN: {date} at {time}
    "footer_local_time": "Saa zinaonyeshwa kwa muda wa eneo la mkahawa.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Tazama mkahawa",  # EN: View the café
    "label_cafe": "Mkahawa",  # EN: Café
    "label_address": "Anwani",  # EN: Address
    "label_pickup": "Kuchukua",  # EN: Pickup
    "label_term": "Tarehe na saa",  # EN: Date and time
    "label_guests": "Wageni",  # EN: Guests
    "label_table": "Meza",  # EN: Table
    "label_comment": "Maoni yako",  # EN: Your comment
    "label_status": "Hali",  # EN: Status
    "status_awaiting": "Inasubiri uthibitisho",  # EN: Awaiting confirmation
    "badge_reminder": "Ukumbusho",  # EN: Reminder
    "table_standard": "Meza ya kawaida",  # EN: Standard table
    "table_communal": "Meza ya pamoja",  # EN: Communal table
    "table_special": "Meza maalum",  # EN: Special table
    "table_default": "Meza",  # EN: Table
    "table_desc": "{type}, viti {seats}",  # EN: {type}, {seats} seats
    "owner_note": "Ujumbe kutoka kwa mkahawa: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Agizo limepokelewa – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Agizo lako linasubiri kukamilishwa",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Asante! Agizo lako limewekwa na linasubiri kutayarishwa na mkahawa. Malipo yanafanyika papo hapo, wakati wa kuchukua.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Unaweza kughairi agizo katika akaunti yako hadi dakika 30 kabla ya muda wa kuchukua.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Inasubiri kukamilishwa",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Kuchukua {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Agizo limekamilika – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Furahia!",  # EN: Enjoy!
    "order_completed_body": "Agizo lako limekamilika. Asante na tutaonana tena!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Kwa agizo hili tumeongeza kiotomatiki alama {points} kwenye mpango wa uaminifu wa mkahawa.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Imekamilika",  # EN: Completed
    "order_completed_preheader": "Agizo lako limekamilika. Asante!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Agizo limeghairiwa – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Agizo lako limeghairiwa",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Imeghairiwa",  # EN: Cancelled
    "order_cancelled_by_client": "Umeghairi agizo hili.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Agizo lilighairiwa na mkahawa.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Agizo lilighairiwa kiotomatiki kwa sababu mkahawa haukulikamilisha kwa wakati.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Ukumbusho wa kuchukua agizo – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Agizo lako linasubiri kuchukuliwa",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Ukumbusho kwamba agizo lako liko tayari kuchukuliwa saa {time} (baada ya takriban dakika 15).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Kuchukua leo saa {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Nafasi imethibitishwa – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Nafasi imethibitishwa",  # EN: Reservation confirmed
    "res_confirmed_badge": "Imethibitishwa",  # EN: Confirmed
    "res_confirmed_preheader": "Meza yako inakusubiri: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Nafasi yako ya meza ilithibitishwa mara moja. Tutaonana hivi karibuni!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Mkahawa umethibitisha nafasi yako. Tutaonana hivi karibuni!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Unaweza kughairi nafasi katika akaunti yako hadi dakika 30 kabla ya muda wa kuanza.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Nafasi imetumwa – inasubiri uthibitisho – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Ombi la nafasi limetumwa",  # EN: Reservation request sent
    "res_pending_body": "Ombi lako la nafasi limetumwa kwa mkahawa. Tutakujulisha kwa barua pepe mara mkahawa utakapofanya uamuzi.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Tarehe: {when}",  # EN: Date: {when}
    "res_declined_subject": "Nafasi imekataliwa – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Nafasi yako imekataliwa",  # EN: Your reservation was declined
    "res_declined_body": "Kwa bahati mbaya mkahawa haukuweza kukubali nafasi yako kwa muda huu. Tafadhali chagua muda mwingine.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Imekataliwa",  # EN: Declined
    "res_declined_preheader": "Mkahawa haukuweza kukubali nafasi kwa muda huu.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Nafasi imeghairiwa – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Nafasi yako imeghairiwa",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Imeghairiwa",  # EN: Cancelled
    "res_cancelled_by_client": "Umeghairi nafasi hii.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Nafasi ilighairiwa na mkahawa.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Muda wa nafasi umeisha — mkahawa haukujibu kabla ya tarehe.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Ukumbusho wa nafasi – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Nafasi yako inakaribia",  # EN: Your reservation is coming up
    "res_reminder_body": "Ukumbusho kuhusu nafasi yako ya meza leo saa {time} — inaanza hivi karibuni.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Nafasi leo saa {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}