"""Maile — Hebrew (עברית). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "שלום!",  # EN: Hi!
    "signoff": "בברכה,\nצוות Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "סה\"כ",  # EN: Total
    "auto": "הודעה זו נשלחה באופן אוטומטי — נא לא להשיב לה.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "בתי קפה, תפריטים והזמנות במקום אחד",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} בשעה {time}",  # EN: {date} at {time}
    "footer_local_time": "השעות מוצגות לפי השעון המקומי של בית הקפה.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "לצפייה בבית הקפה",  # EN: View the café
    "label_cafe": "בית קפה",  # EN: Café
    "label_address": "כתובת",  # EN: Address
    "label_pickup": "איסוף עצמי",  # EN: Pickup
    "label_term": "תאריך ושעה",  # EN: Date and time
    "label_guests": "סועדים",  # EN: Guests
    "label_table": "שולחן",  # EN: Table
    "label_comment": "ההערה שלך",  # EN: Your comment
    "label_status": "סטטוס",  # EN: Status
    "status_awaiting": "ממתין לאישור",  # EN: Awaiting confirmation
    "badge_reminder": "תזכורת",  # EN: Reminder
    "table_standard": "שולחן רגיל",  # EN: Standard table
    "table_communal": "שולחן משותף",  # EN: Communal table
    "table_special": "שולחן מיוחד",  # EN: Special table
    "table_default": "שולחן",  # EN: Table
    "table_desc": "{type}, {seats} מקומות",  # EN: {type}, {seats} seats
    "owner_note": "הודעה מבית הקפה: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ההזמנה התקבלה – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "ההזמנה שלך ממתינה להכנה",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "תודה! ההזמנה שלך בוצעה וממתינה להכנה על ידי בית הקפה. התשלום מתבצע במקום, בעת האיסוף.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "ניתן לבטל את ההזמנה בחשבון שלך עד 30 דקות לפני שעת האיסוף.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "ממתין להכנה",  # EN: Awaiting fulfilment
    "order_pending_preheader": "איסוף ב-{when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ההזמנה הושלמה – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "בתיאבון!",  # EN: Enjoy!
    "order_completed_body": "ההזמנה שלך הושלמה. תודה ונתראה שוב!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "עבור הזמנה זו הוספנו אוטומטית {points} נקודות לתוכנית הנאמנות של בית הקפה.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "הושלמה",  # EN: Completed
    "order_completed_preheader": "ההזמנה שלך הושלמה. תודה!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ההזמנה בוטלה – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "ההזמנה שלך בוטלה",  # EN: Your order has been cancelled
    "order_cancelled_badge": "בוטלה",  # EN: Cancelled
    "order_cancelled_by_client": "ביטלת הזמנה זו.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "ההזמנה בוטלה על ידי בית הקפה.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "ההזמנה בוטלה באופן אוטומטי מכיוון שבית הקפה לא השלים אותה בזמן.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "תזכורת לאיסוף הזמנה – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "ההזמנה שלך ממתינה לאיסוף",  # EN: Your order is waiting for pickup
    "order_reminder_body": "תזכורת שההזמנה שלך תהיה מוכנה לאיסוף בשעה {time} (בעוד כ-15 דקות).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "איסוף היום בשעה {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ההזמנה אושרה – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ההזמנה אושרה",  # EN: Reservation confirmed
    "res_confirmed_badge": "אושרה",  # EN: Confirmed
    "res_confirmed_preheader": "השולחן שלך מחכה: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "הזמנת השולחן שלך אושרה מיד. נתראה בקרוב!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "בית הקפה אישר את ההזמנה שלך. נתראה בקרוב!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "ניתן לבטל את ההזמנה בחשבון שלך עד 30 דקות לפני שעת ההתחלה.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "הבקשה להזמנה נשלחה – ממתינה לאישור – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "הבקשה להזמנה נשלחה",  # EN: Reservation request sent
    "res_pending_body": "הבקשה שלך להזמנת שולחן נשלחה לבית הקפה. נודיע לך באימייל ברגע שבית הקפה יקבל החלטה.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "תאריך: {when}",  # EN: Date: {when}
    "res_declined_subject": "ההזמנה נדחתה – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "ההזמנה שלך נדחתה",  # EN: Your reservation was declined
    "res_declined_body": "למרבה הצער, בית הקפה לא יכול היה לקבל את ההזמנה שלך למועד זה. אנא בחר מועד אחר.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "נדחתה",  # EN: Declined
    "res_declined_preheader": "בית הקפה לא יכול היה לקבל את ההזמנה למועד זה.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ההזמנה בוטלה – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ההזמנה שלך בוטלה",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "בוטלה",  # EN: Cancelled
    "res_cancelled_by_client": "ביטלת הזמנה זו.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "ההזמנה בוטלה על ידי בית הקפה.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "תוקף ההזמנה פג — בית הקפה לא השיב לפני המועד.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "תזכורת להזמנה – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "ההזמנה שלך מתקרבת",  # EN: Your reservation is coming up
    "res_reminder_body": "תזכורת לגבי הזמנת השולחן שלך היום בשעה {time} — היא מתחילה בקרוב.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "הזמנה היום בשעה {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}