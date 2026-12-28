"""Maile — Kurdish (Kurdî). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Silav!",  # EN: Hi!
    "signoff": "Bi silavên germ,\nTîma Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Tevahî",  # EN: Total
    "auto": "Ev peyam bi xweber hate şandin — ji kerema xwe bersivê nedinê.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Qehwexane, menû û rezervasyon li yek cihî",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} saet {time}",  # EN: {date} at {time}
    "footer_local_time": "Dem li gorî dema herêmî ya qehwexaneyê tên nîşandan.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Qehwexaneyê bibîne",  # EN: View the café
    "label_cafe": "Qehwexane",  # EN: Café
    "label_address": "Navnîşan",  # EN: Address
    "label_pickup": "Wergirtin",  # EN: Pickup
    "label_term": "Dîrok û dem",  # EN: Date and time
    "label_guests": "Mêvan",  # EN: Guests
    "label_table": "Mase",  # EN: Table
    "label_comment": "Şîroveya we",  # EN: Your comment
    "label_status": "Rewş",  # EN: Status
    "status_awaiting": "Li benda erêkirinê ye",  # EN: Awaiting confirmation
    "badge_reminder": "Bîranîn",  # EN: Reminder
    "table_standard": "Maseya standard",  # EN: Standard table
    "table_communal": "Maseya hevbeş",  # EN: Communal table
    "table_special": "Maseya taybet",  # EN: Special table
    "table_default": "Mase",  # EN: Table
    "table_desc": "{type}, {seats} kursî",  # EN: {type}, {seats} seats
    "owner_note": "Peyam ji qehwexaneyê: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Siparîş hate wergirtin – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Siparîşa we li benda amadekirinê ye",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Spas! Siparîşa we hate dayîn û li benda amadekirina qehwexaneyê ye. Dravdan li cih, di dema wergirtinê de tê kirin.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Hûn dikarin siparîşê di hesabê xwe de heta 30 deqîqeyan berî dema wergirtinê betal bikin.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Li benda amadekirinê",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Wergirtin {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Siparîş hate temamkirin – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Noşî can be!",  # EN: Enjoy!
    "order_completed_body": "Siparîşa we hate temamkirin. Spas û heta dîtinê!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Ji bo vê siparîşê me bi xweber {points} puan li bernameya dilsoziyê ya qehwexaneyê zêde kirin.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Hate temamkirin",  # EN: Completed
    "order_completed_preheader": "Siparîşa we hate temamkirin. Spas!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Siparîş hate betalkirin – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Siparîşa we hate betalkirin",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Hate betalkirin",  # EN: Cancelled
    "order_cancelled_by_client": "We ev siparîş betal kir.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Siparîş ji aliyê qehwexaneyê ve hate betalkirin.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Siparîş bi xweber hate betalkirin ji ber ku qehwexaneyê di wextê xwe de temam nekir.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Bîranîna wergirtina siparîşê – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Siparîşa we li benda wergirtinê ye",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Bîranîn ku siparîşa we saet {time} ji bo wergirtinê amade ye (nêzîkî 15 deqîqeyan şûnda).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Wergirtin îro saet {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Rezervasyon hate erêkirin – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Rezervasyon hate erêkirin",  # EN: Reservation confirmed
    "res_confirmed_badge": "Hate erêkirin",  # EN: Confirmed
    "res_confirmed_preheader": "Maseya we li benda we ye: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Rezervasyona maseya we yekser hate erêkirin. Em ê di demek nêzîk de hev bibînin!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Qehwexaneyê rezervasyona we erê kir. Em ê di demek nêzîk de hev bibînin!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Hûn dikarin rezervasyonê di hesabê xwe de heta 30 deqîqeyan berî dema destpêkirinê betal bikin.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Rezervasyon hate şandin – li benda erêkirinê ye – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Daxwaza rezervasyonê hate şandin",  # EN: Reservation request sent
    "res_pending_body": "Daxwaza rezervasyona we ji qehwexaneyê re hate şandin. Gava qehwexane biryarê bide, em ê bi e-peyaman we agahdar bikin.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Dîrok: {when}",  # EN: Date: {when}
    "res_declined_subject": "Rezervasyon hate redkirin – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Rezervasyona we hate redkirin",  # EN: Your reservation was declined
    "res_declined_body": "Mixabin qehwexaneyê nekarî rezervasyona we ji bo vê demê qebûl bike. Ji kerema xwe demeke din hilbijêrin.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Hate redkirin",  # EN: Declined
    "res_declined_preheader": "Qehwexaneyê nekarî rezervasyonê ji bo vê demê qebûl bike.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Rezervasyon hate betalkirin – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Rezervasyona we hate betalkirin",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Hate betalkirin",  # EN: Cancelled
    "res_cancelled_by_client": "We ev rezervasyon betal kir.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Rezervasyon ji aliyê qehwexaneyê ve hate betalkirin.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Dema rezervasyonê qediya — qehwexaneyê berî dîrokê bersiv neda.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Bîranîna rezervasyonê – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Dema rezervasyona we nêzîk dibe",  # EN: Your reservation is coming up
    "res_reminder_body": "Bîranîn li ser rezervasyona maseya we ya îro saet {time} — ew ê di demek nêzîk de dest pê bike.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Rezervasyon îro saet {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}