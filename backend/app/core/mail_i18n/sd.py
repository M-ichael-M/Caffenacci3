"""Maile — Sindhi (سنڌي). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "سلام!",  # EN: Hi!
    "signoff": "نئون سلامن سان،\nڪيفيناچي (Caffenacci) ٽيم",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "ڪل",  # EN: Total
    "auto": "هي پيغام پاڻمرادو موڪليو ويو آهي — مهرباني ڪري ان جو جواب نه ڏيو.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "ڪيفي، مينيو ۽ رزرويشن هڪ ئي جاءِ تي",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} تي {time}",  # EN: {date} at {time}
    "footer_local_time": "وقت ڪيفي جي مقامي وقت مطابق ڏيکاريا ويا آهن.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "ڪيفي ڏسو",  # EN: View the café
    "label_cafe": "ڪيفي",  # EN: Café
    "label_address": "پتو",  # EN: Address
    "label_pickup": "وٺڻ جو وقت",  # EN: Pickup
    "label_term": "تاريخ ۽ وقت",  # EN: Date and time
    "label_guests": "مهمان",  # EN: Guests
    "label_table": "ميز",  # EN: Table
    "label_comment": "توهان جو تبصرو",  # EN: Your comment
    "label_status": "حالت",  # EN: Status
    "status_awaiting": "تصديق جي انتظار ۾",  # EN: Awaiting confirmation
    "badge_reminder": "ياددهاني",  # EN: Reminder
    "table_standard": "عام ميز",  # EN: Standard table
    "table_communal": "گڏيل ميز",  # EN: Communal table
    "table_special": "خاص ميز",  # EN: Special table
    "table_default": "ميز",  # EN: Table
    "table_desc": "{type}، {seats} سيٽون",  # EN: {type}, {seats} seats
    "owner_note": "ڪيفي طرفان پيغام: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "آرڊر ملي ويو – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "توهان جو آرڊر مڪمل ٿيڻ جي انتظار ۾ آهي",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "مهرباني! توهان جو آرڊر موصول ٿي ويو آهي ۽ ڪيفي پاران تيار ٿيڻ جي انتظار ۾ آهي. ادائيگي موقعي تي، آرڊر وٺڻ وقت ڪئي ويندي.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "توهان آرڊر وٺڻ جي وقت کان 30 منٽ اڳ تائين پنهنجي اڪائونٽ ۾ آرڊر منسوخ ڪري سگهو ٿا.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "تڪميل جي انتظار ۾",  # EN: Awaiting fulfilment
    "order_pending_preheader": "وٺڻ جو وقت {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "آرڊر مڪمل ٿيو – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "مزا وٺو!",  # EN: Enjoy!
    "order_completed_body": "توهان جو آرڊر مڪمل ٿي چڪو آهي. مهرباني ۽ وري ملنداسين!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "هن آرڊر لاءِ اسان پاڻمرادو {points} پوائنٽس ڪيفي جي لائلٽي پروگرام ۾ شامل ڪيا آهن.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "مڪمل ٿيل",  # EN: Completed
    "order_completed_preheader": "توهان جو آرڊر مڪمل ٿي چڪو آهي. مهرباني!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "آرڊر منسوخ ڪيو ويو – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "توهان جو آرڊر منسوخ ڪيو ويو آهي",  # EN: Your order has been cancelled
    "order_cancelled_badge": "منسوخ ٿيل",  # EN: Cancelled
    "order_cancelled_by_client": "توهان هي آرڊر منسوخ ڪيو آهي.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "آرڊر ڪيفي پاران منسوخ ڪيو ويو آهي.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "آرڊر پاڻمرادو منسوخ ڪيو ويو ڇاڪاڻ ته ڪيفي ان کي وقت تي مڪمل نه ڪيو.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "آرڊر وٺڻ جي ياددهاني – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "توهان جو آرڊر وٺڻ لاءِ تيار آهي",  # EN: Your order is waiting for pickup
    "order_reminder_body": "ياددهاني ته توهان جو آرڊر {time} تي (تقريباً 15 منٽن ۾) وٺڻ لاءِ تيار آهي.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "اڄ {time} تي وٺڻو آهي – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "رزرويشن جي تصديق ٿي وئي – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "رزرويشن جي تصديق ٿي وئي",  # EN: Reservation confirmed
    "res_confirmed_badge": "تصديق ٿيل",  # EN: Confirmed
    "res_confirmed_preheader": "توهان جي ميز تيار آهي: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "توهان جي ميز جي رزرويشن جي فوري تصديق ٿي وئي آهي. جلد ملنداسين!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "ڪيفي توهان جي رزرويشن جي تصديق ڪئي آهي. جلد ملنداسين!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "توهان شروع ٿيڻ جي وقت کان 30 منٽ اڳ تائين پنهنجي اڪائونٽ ۾ رزرويشن منسوخ ڪري سگهو ٿا.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "رزرويشن موڪلي وئي – تصديق جي انتظار ۾ – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "رزرويشن جي درخواست موڪلي وئي",  # EN: Reservation request sent
    "res_pending_body": "توهان جي رزرويشن جي درخواست ڪيفي کي موڪلي وئي آهي. ڪيفي جي فيصلي کان پوءِ اسان توهان کي اي ميل ذريعي آگاهه ڪنداسين.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "تاريخ: {when}",  # EN: Date: {when}
    "res_declined_subject": "رزرويشن رد ڪئي وئي – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "توهان جي رزرويشن رد ڪئي وئي هئي",  # EN: Your reservation was declined
    "res_declined_body": "بدقسمتي سان ڪيفي هن وقت لاءِ توهان جي رزرويشن قبول نه ڪري سگهيو. مهرباني ڪري ٻيو وقت چونڊيو.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "رد ٿيل",  # EN: Declined
    "res_declined_preheader": "ڪيفي هن وقت لاءِ رزرويشن قبول نه ڪري سگهيو.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "رزرويشن منسوخ ڪئي وئي – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "توهان جي رزرويشن منسوخ ڪئي وئي آهي",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "منسوخ ٿيل",  # EN: Cancelled
    "res_cancelled_by_client": "توهان هي رزرويشن منسوخ ڪئي آهي.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "رزرويشن ڪيفي پاران منسوخ ڪئي وئي آهي.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "رزرويشن جي مدت ختم ٿي وئي — ڪيفي تاريخ کان اڳ جواب نه ڏنو.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "رزرويشن جي ياددهاني – {cafe}، {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "توهان جي رزرويشن جو وقت اچڻ وارو آهي",  # EN: Your reservation is coming up
    "res_reminder_body": "اڄ {time} تي توهان جي ميز جي رزرويشن بابت ياددهاني — اها جلد شروع ٿيڻ واري آهي.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "اڄ {time} تي رزرويشن – {cafe}",  # EN: Reservation today at {time} – {cafe}
}