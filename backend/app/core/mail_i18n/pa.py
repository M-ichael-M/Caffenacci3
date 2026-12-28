"""Maile — Punjabi (ਪੰਜਾਬੀ). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "ਸਤਿ ਸ੍ਰੀ ਅਕਾਲ!",  # EN: Hi!
    "signoff": "ਸ਼ੁਭਕਾਮਨਾਵਾਂ ਸਹਿਤ,\nਕੈਫੇਨਾਚੀ ਟੀਮ",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "ਕੁੱਲ",  # EN: Total
    "auto": "ਇਹ ਸੁਨੇਹਾ ਆਪਣੇ ਆਪ ਭੇਜਿਆ ਗਿਆ ਹੈ — ਕਿਰਪਾ ਕਰਕੇ ਇਸਦਾ ਜਵਾਬ ਨਾ ਦਿਓ।",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "ਕੈਫੇ, ਮੀਨੂ ਅਤੇ ਰਿਜ਼ਰਵੇਸ਼ਨ ਇੱਕੋ ਥਾਂ 'ਤੇ",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}-{m}-{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} ਨੂੰ {time} ਵਜੇ",  # EN: {date} at {time}
    "footer_local_time": "ਸਮਾਂ ਕੈਫੇ ਦੇ ਸਥਾਨਕ ਸਮੇਂ ਅਨੁਸਾਰ ਦਿਖਾਇਆ ਗਿਆ ਹੈ।",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "ਕੈਫੇ ਦੇਖੋ",  # EN: View the café
    "label_cafe": "ਕੈਫੇ",  # EN: Café
    "label_address": "ਪਤਾ",  # EN: Address
    "label_pickup": "ਪਿਕਅੱਪ",  # EN: Pickup
    "label_term": "ਮਿਤੀ ਅਤੇ ਸਮਾਂ",  # EN: Date and time
    "label_guests": "ਮਹਿਮਾਨ",  # EN: Guests
    "label_table": "ਟੇਬਲ",  # EN: Table
    "label_comment": "ਤੁਹਾਡੀ ਟਿੱਪਣੀ",  # EN: Your comment
    "label_status": "ਸਥਿਤੀ",  # EN: Status
    "status_awaiting": "ਪੁਸ਼ਟੀ ਦੀ ਉਡੀਕ",  # EN: Awaiting confirmation
    "badge_reminder": "ਯਾਦ-ਪੱਤਰ",  # EN: Reminder
    "table_standard": "ਆਮ ਟੇਬਲ",  # EN: Standard table
    "table_communal": "ਸਾਂਝਾ ਟੇਬਲ",  # EN: Communal table
    "table_special": "ਖ਼ਾਸ ਟੇਬਲ",  # EN: Special table
    "table_default": "ਟੇਬਲ",  # EN: Table
    "table_desc": "{type}, {seats} ਸੀਟਾਂ",  # EN: {type}, {seats} seats
    "owner_note": "ਕੈਫੇ ਵੱਲੋਂ ਸੁਨੇਹਾ: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ਆਰਡਰ ਪ੍ਰਾਪਤ ਹੋਇਆ – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "ਤੁਹਾਡਾ ਆਰਡਰ ਤਿਆਰ ਹੋਣ ਦੀ ਉਡੀਕ ਵਿੱਚ ਹੈ",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "ਧੰਨਵਾਦ! ਤੁਹਾਡਾ ਆਰਡਰ ਦਰਜ ਕਰ ਲਿਆ ਗਿਆ ਹੈ ਅਤੇ ਕੈਫੇ ਵੱਲੋਂ ਤਿਆਰ ਕੀਤੇ ਜਾਣ ਦੀ ਉਡੀਕ ਕਰ ਰਿਹਾ ਹੈ। ਭੁਗਤਾਨ ਪਿਕਅੱਪ ਵੇਲੇ ਮੌਕੇ 'ਤੇ ਕੀਤਾ ਜਾਵੇਗਾ।",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "ਤੁਸੀਂ ਪਿਕਅੱਪ ਸਮੇਂ ਤੋਂ 30 ਮਿੰਟ ਪਹਿਲਾਂ ਤੱਕ ਆਪਣੇ ਖਾਤੇ ਵਿੱਚ ਆਰਡਰ ਰੱਦ ਕਰ ਸਕਦੇ ਹੋ।",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "ਤਿਆਰ ਹੋਣ ਦੀ ਉਡੀਕ",  # EN: Awaiting fulfilment
    "order_pending_preheader": "ਪਿਕਅੱਪ {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ਆਰਡਰ ਪੂਰਾ ਹੋਇਆ – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "ਆਨੰਦ ਮਾਣੋ!",  # EN: Enjoy!
    "order_completed_body": "ਤੁਹਾਡਾ ਆਰਡਰ ਪੂਰਾ ਹੋ ਗਿਆ ਹੈ। ਧੰਨਵਾਦ ਅਤੇ ਫਿਰ ਮਿਲਾਂਗੇ!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "ਇਸ ਆਰਡਰ ਲਈ ਅਸੀਂ ਆਪਣੇ ਆਪ ਕੈਫੇ ਦੇ ਲਾਇਲਟੀ ਪ੍ਰੋਗਰਾਮ ਵਿੱਚ {points} ਪੁਆਇੰਟ ਜੋੜ ਦਿੱਤੇ ਹਨ।",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "ਪੂਰਾ ਹੋਇਆ",  # EN: Completed
    "order_completed_preheader": "ਤੁਹਾਡਾ ਆਰਡਰ ਪੂਰਾ ਹੋ ਗਿਆ ਹੈ। ਧੰਨਵਾਦ!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ਆਰਡਰ ਰੱਦ ਕੀਤਾ ਗਿਆ – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "ਤੁਹਾਡਾ ਆਰਡਰ ਰੱਦ ਕਰ ਦਿੱਤਾ ਗਿਆ ਹੈ",  # EN: Your order has been cancelled
    "order_cancelled_badge": "ਰੱਦ",  # EN: Cancelled
    "order_cancelled_by_client": "ਤੁਸੀਂ ਇਹ ਆਰਡਰ ਰੱਦ ਕਰ ਦਿੱਤਾ ਹੈ।",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "ਇਹ ਆਰਡਰ ਕੈਫੇ ਵੱਲੋਂ ਰੱਦ ਕਰ ਦਿੱਤਾ ਗਿਆ ਹੈ।",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "ਆਰਡਰ ਆਪਣੇ ਆਪ ਰੱਦ ਹੋ ਗਿਆ ਕਿਉਂਕਿ ਕੈਫੇ ਨੇ ਇਸਨੂੰ ਸਮੇਂ ਸਿਰ ਪੂਰਾ ਨਹੀਂ ਕੀਤਾ।",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ਆਰਡਰ ਪਿਕਅੱਪ ਯਾਦ-ਪੱਤਰ – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "ਤੁਹਾਡਾ ਆਰਡਰ ਪਿਕਅੱਪ ਲਈ ਤਿਆਰ ਹੈ",  # EN: Your order is waiting for pickup
    "order_reminder_body": "ਇਹ ਯਾਦ ਦਿਵਾਉਣ ਲਈ ਹੈ ਕਿ ਤੁਹਾਡਾ ਆਰਡਰ {time} ਵਜੇ (ਲਗਭਗ 15 ਮਿੰਟਾਂ ਵਿੱਚ) ਪਿਕਅੱਪ ਲਈ ਤਿਆਰ ਹੈ।",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "ਅੱਜ {time} ਵਜੇ ਪਿਕਅੱਪ – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ਰਿਜ਼ਰਵੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ਰਿਜ਼ਰਵੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ",  # EN: Reservation confirmed
    "res_confirmed_badge": "ਪੁਸ਼ਟੀ ਹੋਈ",  # EN: Confirmed
    "res_confirmed_preheader": "ਤੁਹਾਡਾ ਟੇਬਲ ਉਡੀਕ ਕਰ ਰਿਹਾ ਹੈ: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "ਤੁਹਾਡੇ ਟੇਬਲ ਰਿਜ਼ਰਵੇਸ਼ਨ ਦੀ ਤੁਰੰਤ ਪੁਸ਼ਟੀ ਹੋ ਗਈ ਹੈ। ਜਲਦੀ ਮਿਲਾਂਗੇ!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "ਕੈਫੇ ਨੇ ਤੁਹਾਡੇ ਰਿਜ਼ਰਵੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰ ਦਿੱਤੀ ਹੈ। ਜਲਦੀ ਮਿਲਾਂਗੇ!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "ਤੁਸੀਂ ਸ਼ੁਰੂਆਤੀ ਸਮੇਂ ਤੋਂ 30 ਮਿੰਟ ਪਹਿਲਾਂ ਤੱਕ ਆਪਣੇ ਖਾਤੇ ਵਿੱਚ ਰਿਜ਼ਰਵੇਸ਼ਨ ਰੱਦ ਕਰ ਸਕਦੇ ਹੋ।",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ਰਿਜ਼ਰਵੇਸ਼ਨ ਭੇਜੀ ਗਈ – ਪੁਸ਼ਟੀ ਦੀ ਉਡੀਕ – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "ਰਿਜ਼ਰਵੇਸ਼ਨ ਬੇਨਤੀ ਭੇਜੀ ਗਈ",  # EN: Reservation request sent
    "res_pending_body": "ਤੁਹਾਡੀ ਰਿਜ਼ਰਵੇਸ਼ਨ ਬੇਨਤੀ ਕੈਫੇ ਨੂੰ ਭੇਜ ਦਿੱਤੀ ਗਈ ਹੈ। ਕੈਫੇ ਦੇ ਫ਼ੈਸਲੇ ਤੋਂ ਬਾਅਦ ਅਸੀਂ ਤੁਹਾਨੂੰ ਈਮੇਲ ਰਾਹੀਂ ਸੂਚਿਤ ਕਰਾਂਗੇ।",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "ਮਿਤੀ: {when}",  # EN: Date: {when}
    "res_declined_subject": "ਰਿਜ਼ਰਵੇਸ਼ਨ ਨਾਮਨਜ਼ੂਰ – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "ਤੁਹਾਡੀ ਰਿਜ਼ਰਵੇਸ਼ਨ ਨਾਮਨਜ਼ੂਰ ਕਰ ਦਿੱਤੀ ਗਈ",  # EN: Your reservation was declined
    "res_declined_body": "ਅਫ਼ਸੋਸ, ਕੈਫੇ ਇਸ ਸਮੇਂ ਲਈ ਤੁਹਾਡੀ ਰਿਜ਼ਰਵੇਸ਼ਨ ਸਵੀਕਾਰ ਨਹੀਂ ਕਰ ਸਕਿਆ। ਕਿਰਪਾ ਕਰਕੇ ਕੋਈ ਹੋਰ ਸਮਾਂ ਚੁਣੋ।",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "ਨਾਮਨਜ਼ੂਰ",  # EN: Declined
    "res_declined_preheader": "ਕੈਫੇ ਇਸ ਸਮੇਂ ਲਈ ਰਿਜ਼ਰਵੇਸ਼ਨ ਸਵੀਕਾਰ ਨਹੀਂ ਕਰ ਸਕਿਆ।",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ਰਿਜ਼ਰਵੇਸ਼ਨ ਰੱਦ ਕੀਤੀ ਗਈ – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ਤੁਹਾਡੀ ਰਿਜ਼ਰਵੇਸ਼ਨ ਰੱਦ ਕਰ ਦਿੱਤੀ ਗਈ ਹੈ",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "ਰੱਦ",  # EN: Cancelled
    "res_cancelled_by_client": "ਤੁਸੀਂ ਇਹ ਰਿਜ਼ਰਵੇਸ਼ਨ ਰੱਦ ਕਰ ਦਿੱਤੀ ਹੈ।",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "ਇਹ ਰਿਜ਼ਰਵੇਸ਼ਨ ਕੈਫੇ ਵੱਲੋਂ ਰੱਦ ਕਰ ਦਿੱਤੀ ਗਈ ਹੈ।",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "ਰਿਜ਼ਰਵੇਸ਼ਨ ਦੀ ਮਿਆਦ ਪੁੱਗ ਗਈ — ਕੈਫੇ ਨੇ ਮਿਤੀ ਤੋਂ ਪਹਿਲਾਂ ਜਵਾਬ ਨਹੀਂ ਦਿੱਤਾ।",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "ਰਿਜ਼ਰਵੇਸ਼ਨ ਯਾਦ-ਪੱਤਰ – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "ਤੁਹਾਡੀ ਰਿਜ਼ਰਵੇਸ਼ਨ ਦਾ ਸਮਾਂ ਨੇੜੇ ਹੈ",  # EN: Your reservation is coming up
    "res_reminder_body": "ਅੱਜ {time} ਵਜੇ ਤੁਹਾਡੀ ਟੇਬਲ ਰਿਜ਼ਰਵੇਸ਼ਨ ਬਾਰੇ ਯਾਦ-ਪੱਤਰ — ਇਹ ਜਲਦੀ ਸ਼ੁਰੂ ਹੋਣ ਵਾਲੀ ਹੈ।",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "ਅੱਜ {time} ਵਜੇ ਰਿਜ਼ਰਵੇਸ਼ਨ – {cafe}",  # EN: Reservation today at {time} – {cafe}
}