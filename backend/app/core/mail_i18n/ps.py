"""Maile — Pashto (پښتو). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "سلام!",  # EN: Hi!
    "signoff": "په درناوي،\nد کافیناچي ټیم",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "ټولټال",  # EN: Total
    "auto": "دا پیغام په اتوماتيک ډول لېږل شوی — مهرباني وکړئ ځواب یې مه ورکوئ.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "کافې، مېنوګانې او ریزرویشنونه په یوه ځای کې",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}/{m}/{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} په {time}",  # EN: {date} at {time}
    "footer_local_time": "وختونه د کافې په سیمه ییز وخت ښودل شوي دي.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "کافې وګورئ",  # EN: View the café
    "label_cafe": "کافې",  # EN: Café
    "label_address": "پته",  # EN: Address
    "label_pickup": "ترلاسه کول",  # EN: Pickup
    "label_term": "نېټه او وخت",  # EN: Date and time
    "label_guests": "مېلمانه",  # EN: Guests
    "label_table": "مېز",  # EN: Table
    "label_comment": "ستاسو نظر",  # EN: Your comment
    "label_status": "حالت",  # EN: Status
    "status_awaiting": "د تایید په تمه",  # EN: Awaiting confirmation
    "badge_reminder": "یادونه",  # EN: Reminder
    "table_standard": "معیاري مېز",  # EN: Standard table
    "table_communal": "ګډ مېز",  # EN: Communal table
    "table_special": "ځانګړی مېز",  # EN: Special table
    "table_default": "مېز",  # EN: Table
    "table_desc": "{type}، {seats} څوکۍ",  # EN: {type}, {seats} seats
    "owner_note": "د کافې له خوا پیغام: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "فرمایش ترلاسه شو – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "ستاسو فرمایش د چمتو کېدو په تمه دی",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "مننه! ستاسو فرمایش ثبت شوی او د کافې له خوا د چمتو کېدو په تمه دی. تادیه په ځای کې د ترلاسه کولو پر مهال ترسره کېږي.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "تاسو کولی شئ د ترلاسه کولو وخت څخه تر 30 دقیقو مخکې په خپل حساب کې فرمایش لغوه کړئ.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "د چمتو کېدو په تمه",  # EN: Awaiting fulfilment
    "order_pending_preheader": "ترلاسه کول {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "فرمایش بشپړ شو – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "نوش جان!",  # EN: Enjoy!
    "order_completed_body": "ستاسو فرمایش بشپړ شو. مننه او بیا لیدو ته سترګې په لار یو!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "د دې فرمایش لپاره مو په اتوماتيک ډول د کافې د وفادارۍ پروګرام ته {points} نمرې زیاتې کړې.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "بشپړ شوی",  # EN: Completed
    "order_completed_preheader": "ستاسو فرمایش بشپړ شو. مننه!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "فرمایش لغوه شو – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "ستاسو فرمایش لغوه شو",  # EN: Your order has been cancelled
    "order_cancelled_badge": "لغوه شوی",  # EN: Cancelled
    "order_cancelled_by_client": "تاسو دا فرمایش لغوه کړ.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "دا فرمایش د کافې له خوا لغوه شو.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "فرمایش په اتوماتيک ډول لغوه شو ځکه چې کافې پر وخت بشپړ نه کړ.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "د فرمایش ترلاسه کولو یادونه – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "ستاسو فرمایش د ترلاسه کولو لپاره چمتو دی",  # EN: Your order is waiting for pickup
    "order_reminder_body": "یوه یادونه چې ستاسو فرمایش په {time} (شاوخوا 15 دقیقو کې) د ترلاسه کولو لپاره چمتو دی.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "نن په {time} ترلاسه کول – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ریزرویشن تایید شو – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ریزرویشن تایید شو",  # EN: Reservation confirmed
    "res_confirmed_badge": "تایید شوی",  # EN: Confirmed
    "res_confirmed_preheader": "ستاسو مېز ستاسو په تمه دی: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "ستاسو د مېز ریزرویشن سمدستي تایید شو. ډېر ژر به مو وګورو!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "کافې ستاسو ریزرویشن تایید کړ. ډېر ژر به مو وګورو!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "تاسو کولی شئ د پیل وخت څخه تر 30 دقیقو مخکې په خپل حساب کې ریزرویشن لغوه کړئ.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ریزرویشن ولېږل شو – د تایید په تمه – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "د ریزرویشن غوښتنه ولېږل شوه",  # EN: Reservation request sent
    "res_pending_body": "ستاسو د ریزرویشن غوښتنه کافې ته ولېږل شوه. کله چې کافې پرېکړه وکړي، موږ به تاسو ته د ایمیل له لارې خبر درکړو.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "نېټه: {when}",  # EN: Date: {when}
    "res_declined_subject": "ریزرویشن رد شو – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "ستاسو ریزرویشن رد شو",  # EN: Your reservation was declined
    "res_declined_body": "له بده مرغه، کافې ونه شو کولی په دې وخت کې ستاسو ریزرویشن ومني. مهرباني وکړئ بل وخت وټاکئ.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "رد شوی",  # EN: Declined
    "res_declined_preheader": "کافې ونه شو کولی په دې وخت کې ریزرویشن ومني.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ریزرویشن لغوه شو – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ستاسو ریزرویشن لغوه شو",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "لغوه شوی",  # EN: Cancelled
    "res_cancelled_by_client": "تاسو دا ریزرویشن لغوه کړ.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "دا ریزرویشن د کافې له خوا لغوه شو.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "د ریزرویشن موده پای ته ورسېده — کافې له نېټې مخکې ځواب ورنه کړ.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "د ریزرویشن یادونه – {cafe}، {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "ستاسو ریزرویشن نږدې دی",  # EN: Your reservation is coming up
    "res_reminder_body": "نن په {time} ستاسو د مېز ریزرویشن په اړه یادونه — ډېر ژر پیلېږي.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "نن په {time} ریزرویشن – {cafe}",  # EN: Reservation today at {time} – {cafe}
}