"""Maile — Uyghur (ئۇيغۇرچە). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "ياخشىمۇسىز!",  # EN: Hi!
    "signoff": "ھۆرمەت بىلەن،\nCaffenacci گۇرۇپپىسى",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "جەمئىي",  # EN: Total
    "auto": "بۇ ئۇچۇر ئاپتوماتىك ئەۋەتىلگەن — ئۇنىڭغا جاۋاب قايتۇرماڭ.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "قەھۋەخانىلار، تىزىملىكلەر ۋە زاكازلار بىر جايدا",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} سائەت {time} دە",  # EN: {date} at {time}
    "footer_local_time": "ۋاقىتلار قەھۋەخانىنىڭ يەرلىك ۋاقتى بويىچە كۆرسىتىلىدۇ.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "قەھۋەخانىنى كۆرۈش",  # EN: View the café
    "label_cafe": "قەھۋەخانا",  # EN: Café
    "label_address": "ئادرېس",  # EN: Address
    "label_pickup": "ئۆزى ئېلىش",  # EN: Pickup
    "label_term": "چېسلا ۋە ۋاقىت",  # EN: Date and time
    "label_guests": "مېھمانلار",  # EN: Guests
    "label_table": "ئۈستەل",  # EN: Table
    "label_comment": "سىزنىڭ ئىزاھىڭىز",  # EN: Your comment
    "label_status": "ھالەت",  # EN: Status
    "status_awaiting": "جەزملەشتۈرۈشنى كۈتمەكتە",  # EN: Awaiting confirmation
    "badge_reminder": "ئەسكەرتىش",  # EN: Reminder
    "table_standard": "ئادەتتىكى ئۈستەل",  # EN: Standard table
    "table_communal": "ئورتاق ئۈستەل",  # EN: Communal table
    "table_special": "ئالاھىدە ئۈستەل",  # EN: Special table
    "table_default": "ئۈستەل",  # EN: Table
    "table_desc": "{type}، {seats} ئورۇندۇق",  # EN: {type}, {seats} seats
    "owner_note": "قەھۋەخانىدىن كەلگەن ئۇچۇر: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "زاكاز قوبۇل قىلىندى – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "زاكازىڭىز ئىجرا قىلىنىشنى كۈتمەكتە",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "رەھمەت! زاكازىڭىز يوللاندى ۋە قەھۋەخانا تەرىپىدىن تەييارلىنىشنى كۈتمەكتە. پۇل نەق مەيداندا، ئېلىش ۋاقتىدا تۆلىنىدۇ.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "ئېلىش ۋاقتىدىن 30 مىنۇت بۇرۇنغىچە ھېساباتىڭىزدا زاكازنى بىكار قىلالايسىز.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "ئىجرا قىلىنىشنى كۈتمەكتە",  # EN: Awaiting fulfilment
    "order_pending_preheader": "ئۆزى ئېلىش {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "زاكاز تاماملاندى – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "يېقىملىق ئىشتىھا!",  # EN: Enjoy!
    "order_completed_body": "زاكازىڭىز تاماملاندى. رەھمەت، يەنە كۆرۈشەيلى!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "بۇ زاكاز ئۈچۈن قەھۋەخانىنىڭ سادىقلىق پىروگراممىسىغا ئاپتوماتىك {points} نومۇر قوشتۇق.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "تاماملاندى",  # EN: Completed
    "order_completed_preheader": "زاكازىڭىز تاماملاندى. رەھمەت!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "زاكاز بىكار قىلىندى – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "زاكازىڭىز بىكار قىلىندى",  # EN: Your order has been cancelled
    "order_cancelled_badge": "بىكار قىلىندى",  # EN: Cancelled
    "order_cancelled_by_client": "سىز بۇ زاكازنى بىكار قىلدىڭىز.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "زاكاز قەھۋەخانا تەرىپىدىن بىكار قىلىندى.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "قەھۋەخانا ۋاقتىدا تاماملىمىغانلىقى ئۈچۈن زاكاز ئاپتوماتىك بىكار قىلىندى.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "زاكاز ئېلىش ئەسكەرتىشى – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "زاكازىڭىز ئېلىشنى كۈتمەكتە",  # EN: Your order is waiting for pickup
    "order_reminder_body": "زاكازىڭىزنىڭ سائەت {time} دە (تەخمىنەن 15 مىنۇتتىن كېيىن) ئېلىشقا تەييار بولىدىغانلىقىنى ئەسكەرتىمىز.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "بۈگۈن سائەت {time} دە ئۆزى ئېلىش – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ئورۇن زاكاز قىلىش جەزملەشتۈرۈلدى – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ئورۇن زاكاز قىلىش جەزملەشتۈرۈلدى",  # EN: Reservation confirmed
    "res_confirmed_badge": "جەزملەشتۈرۈلدى",  # EN: Confirmed
    "res_confirmed_preheader": "ئۈستىلىڭىز سىزنى كۈتمەكتە: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "ئۈستەل زاكازىڭىز دەرھال جەزملەشتۈرۈلدى. پات ئارىدا كۆرۈشەيلى!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "قەھۋەخانا ئورۇن زاكازىڭىزنى جەزملەشتۈردى. پات ئارىدا كۆرۈشەيلى!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "باشلىنىش ۋاقتىدىن 30 مىنۇت بۇرۇنغىچە ھېساباتىڭىزدا ئورۇن زاكازىنى بىكار قىلالايسىز.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ئورۇن زاكازى يوللاندى – جەزملەشتۈرۈشنى كۈتمەكتە – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "ئورۇن زاكاز قىلىش ئىلتىماسى يوللاندى",  # EN: Reservation request sent
    "res_pending_body": "ئورۇن زاكاز قىلىش ئىلتىماسىڭىز قەھۋەخانىغا يوللاندى. قەھۋەخانا قارار چىقارغان ھامان ئېلخەت ئارقىلىق خەۋەر قىلىمىز.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "چېسلا: {when}",  # EN: Date: {when}
    "res_declined_subject": "ئورۇن زاكازى رەت قىلىندى – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "ئورۇن زاكازىڭىز رەت قىلىندى",  # EN: Your reservation was declined
    "res_declined_body": "ئەپسۇسكى، قەھۋەخانا بۇ ۋاقىتتىكى ئورۇن زاكازىڭىزنى قوبۇل قىلالمىدى. باشقا ۋاقىتنى تاللاڭ.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "رەت قىلىندى",  # EN: Declined
    "res_declined_preheader": "قەھۋەخانا بۇ ۋاقىتتىكى ئورۇن زاكازىنى قوبۇل قىلالمىدى.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ئورۇن زاكازى بىكار قىلىندى – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ئورۇن زاكازىڭىز بىكار قىلىندى",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "بىكار قىلىندى",  # EN: Cancelled
    "res_cancelled_by_client": "سىز بۇ ئورۇن زاكازىنى بىكار قىلدىڭىز.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "ئورۇن زاكازى قەھۋەخانا تەرىپىدىن بىكار قىلىندى.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "ئورۇن زاكازىنىڭ ۋاقتى ئۆتۈپ كەتتى — قەھۋەخانا بەلگىلەنگەن چېسلادىن بۇرۇن جاۋاب بەرمىدى.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "ئورۇن زاكازى ئەسكەرتىشى – {cafe}، {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "ئورۇن زاكازىڭىز پات ئارىدا باشلىنىدۇ",  # EN: Your reservation is coming up
    "res_reminder_body": "بۈگۈن سائەت {time} دىكى ئۈستەل زاكازىڭىزنى ئەسكەرتىمىز — ئۇ پات ئارىدا باشلىنىدۇ.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "بۈگۈن سائەت {time} دىكى ئورۇن زاكازى – {cafe}",  # EN: Reservation today at {time} – {cafe}
}