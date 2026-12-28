# -*- coding: utf-8 -*-
STRINGS = {
    "hello": "ሰላም!",  # EN: Hi!
    "signoff": "ከሰላምታ ጋር፣\nየካፌናቺ ቡድን",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "ጠቅላላ",  # EN: Total
    "auto": "ይህ መልእክት በራስ-ሰር የተላከ ነው — እባክዎ አይመልሱ።",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "ካፌዎች፣ ምናሌዎች እና ቦታ ማስያዝ በአንድ ቦታ",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} በ{time}",  # EN: {date} at {time}
    "footer_local_time": "ሰዓቶች በካፌው የአካባቢ ሰዓት ይታያሉ።",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "ካፌውን ይመልከቱ",  # EN: View the café
    "label_cafe": "ካፌ",  # EN: Café
    "label_address": "አድራሻ",  # EN: Address
    "label_pickup": "መውሰጃ",  # EN: Pickup
    "label_term": "ቀን እና ሰዓት",  # EN: Date and time
    "label_guests": "እንግዶች",  # EN: Guests
    "label_table": "ጠረጴዛ",  # EN: Table
    "label_comment": "የእርስዎ አስተያየት",  # EN: Your comment
    "label_status": "ሁኔታ",  # EN: Status
    "status_awaiting": "ማረጋገጫ በመጠባበቅ ላይ",  # EN: Awaiting confirmation
    "badge_reminder": "ማስታወሻ",  # EN: Reminder
    "table_standard": "መደበኛ ጠረጴዛ",  # EN: Standard table
    "table_communal": "የጋራ ጠረጴዛ",  # EN: Communal table
    "table_special": "ልዩ ጠረጴዛ",  # EN: Special table
    "table_default": "ጠረጴዛ",  # EN: Table
    "table_desc": "{type}፣ {seats} መቀመጫዎች",  # EN: {type}, {seats} seats
    "owner_note": "መልእክት ከካፌው: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ትዕዛዝ ደርሷል – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "ትዕዛዝዎ ለመዘጋጀት በመጠባበቅ ላይ ነው",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "እናመሰግናለን! ትዕዛዝዎ ተመዝግቧል እና በካፌው ለመዘጋጀት በመጠባበቅ ላይ ነው። ክፍያ የሚፈጸመው ትዕዛዙን ሲወስዱ በቦታው ነው።",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "ከመውሰጃ ሰዓቱ 30 ደቂቃ በፊት ትዕዛዝዎን በመለያዎ ውስጥ መሰረዝ ይችላሉ።",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "በመጠባበቅ ላይ",  # EN: Awaiting fulfilment
    "order_pending_preheader": "መውሰጃ {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ትዕዛዝ ተጠናቅቋል – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "መልካም ቆይታ!",  # EN: Enjoy!
    "order_completed_body": "ትዕዛዝዎ ተጠናቅቋል። እናመሰግናለን፣ በድጋሚ እንጠብቅዎታለን!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "ለዚህ ትዕዛዝ በካፌው የታማኝነት ፕሮግራም ላይ {points} ነጥቦችን በራስ-ሰር ጨምረናል።",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "ተጠናቅቋል",  # EN: Completed
    "order_completed_preheader": "ትዕዛዝዎ ተጠናቅቋል። እናመሰግናለን!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ትዕዛዝ ተሰርዟል – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "ትዕዛዝዎ ተሰርዟል",  # EN: Your order has been cancelled
    "order_cancelled_badge": "ተሰርዟል",  # EN: Cancelled
    "order_cancelled_by_client": "ይህን ትዕዛዝ እርስዎ ሰርዘውታል።",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "ትዕዛዙ በካፌው ተሰርዟል።",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "ካፌው በሰዓቱ ስላላጠናቀቀው ትዕዛዙ በራስ-ሰር ተሰርዟል።",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "የትዕዛዝ መውሰጃ ማስታወሻ – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "ትዕዛዝዎ ለመወሰድ ዝግጁ ነው",  # EN: Your order is waiting for pickup
    "order_reminder_body": "ትዕዛዝዎ በ{time} (በግምት ከ15 ደቂቃ በኋላ) ለመወሰድ ዝግጁ መሆኑን እናስታውሳለን።",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "ዛሬ መውሰጃ በ{time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ቦታ ማስያዝ ተረጋግጧል – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ቦታ ማስያዝ ተረጋግጧል",  # EN: Reservation confirmed
    "res_confirmed_badge": "ተረጋግጧል",  # EN: Confirmed
    "res_confirmed_preheader": "ጠረጴዛዎ እየጠበቀዎት ነው: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "የጠረጴዛ ማስያዝዎ ወዲያውኑ ተረጋግጧል። በቅርቡ እንገናኛለን!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "ካፌው የእርስዎን ቦታ ማስያዝ አረጋግጧል። በቅርቡ እንገናኛለን!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "ከመጀመሪያው ሰዓት 30 ደቂቃ በፊት የቦታ ማስያዝዎን በመለያዎ ውስጥ መሰረዝ ይችላሉ።",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ቦታ ማስያዝ ተልኳል – ማረጋገጫ በመጠባበቅ ላይ – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "የቦታ ማስያዝ ጥያቄ ተልኳል",  # EN: Reservation request sent
    "res_pending_body": "የቦታ ማስያዝ ጥያቄዎ ወደ ካፌው ተልኳል። ካፌው ውሳኔ ሲሰጥ በኢሜይል እናሳውቅዎታለን።",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "ቀን: {when}",  # EN: Date: {when}
    "res_declined_subject": "ቦታ ማስያዝ ተቀባይነት አላገኘም – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "የቦታ ማስያዝ ጥያቄዎ ተቀባይነት አላገኘም",  # EN: Your reservation was declined
    "res_declined_body": "እንደ አለመታደል ሆኖ ካፌው ለዚህ ሰዓት የቦታ ማስያዝ ጥያቄዎን መቀበል አልቻለም። እባክዎ ሌላ ሰዓት ይምረጡ።",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "ውድቅ ተደርጓል",  # EN: Declined
    "res_declined_preheader": "ካፌው ለዚህ ሰዓት የቦታ ማስያዝ ጥያቄውን መቀበል አልቻለም።",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ቦታ ማስያዝ ተሰርዟል – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ቦታ ማስያዝዎ ተሰርዟል",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "ተሰርዟል",  # EN: Cancelled
    "res_cancelled_by_client": "ይህን ቦታ ማስያዝ እርስዎ ሰርዘውታል።",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "ቦታ ማስያዙ በካፌው ተሰርዟል።",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "ቦታ ማስያዙ ጊዜው አልፎበታል — ካፌው ከቀኑ በፊት ምላሽ አልሰጠም።",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "የቦታ ማስያዝ ማስታወሻ – {cafe}፣ {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "የቦታ ማስያዝ ሰዓትዎ ደርሷል",  # EN: Your reservation is coming up
    "res_reminder_body": "ዛሬ በ{time} ስላለዎት የጠረጴዛ ማስያዝ ማስታወሻ — በቅርቡ ይጀምራል።",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "ዛሬ ቦታ ማስያዝ በ{time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}