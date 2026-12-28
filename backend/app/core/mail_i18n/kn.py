"""Maile — Kannada (ಕನ್ನಡ). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "ನಮಸ್ಕಾರ!",  # EN: Hi!
    "signoff": "ವಂದನೆಗಳೊಂದಿಗೆ,\nCaffenacci ತಂಡ",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "ಒಟ್ಟು",  # EN: Total
    "auto": "ಈ ಸಂದೇಶವನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಕಳುಹಿಸಲಾಗಿದೆ — ದಯವಿಟ್ಟು ಇದಕ್ಕೆ ಉತ್ತರಿಸಬೇಡಿ.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "ಕೆಫೆಗಳು, ಮೆನುಗಳು ಮತ್ತು ಮೀಸಲಾತಿಗಳು ಒಂದೇ ಸ್ಥಳದಲ್ಲಿ",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} ರಂದು {time} ಕ್ಕೆ",  # EN: {date} at {time}
    "footer_local_time": "ಸಮಯಗಳನ್ನು ಕೆಫೆಯ ಸ್ಥಳೀಯ ಸಮಯದಲ್ಲಿ ತೋರಿಸಲಾಗಿದೆ.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "ಕೆಫೆ ವೀಕ್ಷಿಸಿ",  # EN: View the café
    "label_cafe": "ಕೆಫೆ",  # EN: Café
    "label_address": "ವಿಳಾಸ",  # EN: Address
    "label_pickup": "ಪಿಕಪ್",  # EN: Pickup
    "label_term": "ದಿನಾಂಕ ಮತ್ತು ಸಮಯ",  # EN: Date and time
    "label_guests": "ಅತಿಥಿಗಳು",  # EN: Guests
    "label_table": "ಟೇಬಲ್",  # EN: Table
    "label_comment": "ನಿಮ್ಮ ಕಾಮೆಂಟ್",  # EN: Your comment
    "label_status": "ಸ್ಥಿತಿ",  # EN: Status
    "status_awaiting": "ದೃಢೀಕರಣಕ್ಕಾಗಿ ಕಾಯುತ್ತಿದೆ",  # EN: Awaiting confirmation
    "badge_reminder": "ಜ್ಞಾಪನೆ",  # EN: Reminder
    "table_standard": "ಸಾಮಾನ್ಯ ಟೇಬಲ್",  # EN: Standard table
    "table_communal": "ಹಂಚಿದ ಟೇಬಲ್",  # EN: Communal table
    "table_special": "ವಿಶೇಷ ಟೇಬಲ್",  # EN: Special table
    "table_default": "ಟೇಬಲ್",  # EN: Table
    "table_desc": "{type}, {seats} ಆಸನಗಳು",  # EN: {type}, {seats} seats
    "owner_note": "ಕೆಫೆಯಿಂದ ಸಂದೇಶ: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ಆರ್ಡರ್ ಸ್ವೀಕರಿಸಲಾಗಿದೆ – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "ನಿಮ್ಮ ಆರ್ಡರ್ ಪೂರೈಕೆಗಾಗಿ ಕಾಯುತ್ತಿದೆ",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "ಧನ್ಯವಾದಗಳು! ನಿಮ್ಮ ಆರ್ಡರ್ ಅನ್ನು ಸಲ್ಲಿಸಲಾಗಿದೆ ಮತ್ತು ಕೆಫೆಯಿಂದ ಸಿದ್ಧವಾಗಲು ಕಾಯುತ್ತಿದೆ. ಪಾವತಿಯನ್ನು ಪಿಕಪ್ ಸಮಯದಲ್ಲಿ ಸ್ಥಳದಲ್ಲೇ ಮಾಡಬೇಕು.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "ಪಿಕಪ್ ಸಮಯಕ್ಕಿಂತ 30 ನಿಮಿಷಗಳ ಮೊದಲು ನಿಮ್ಮ ಖಾತೆಯಲ್ಲಿ ಆರ್ಡರ್ ಅನ್ನು ರದ್ದುಗೊಳಿಸಬಹುದು.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "ಪೂರೈಕೆಗಾಗಿ ಕಾಯುತ್ತಿದೆ",  # EN: Awaiting fulfilment
    "order_pending_preheader": "ಪಿಕಪ್ {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ಆರ್ಡರ್ ಪೂರ್ಣಗೊಂಡಿದೆ – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "ಆನಂದಿಸಿ!",  # EN: Enjoy!
    "order_completed_body": "ನಿಮ್ಮ ಆರ್ಡರ್ ಪೂರ್ಣಗೊಂಡಿದೆ. ಧನ್ಯವಾದಗಳು ಮತ್ತು ಮತ್ತೆ ಭೇಟಿಯಾಗೋಣ!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "ಈ ಆರ್ಡರ್‌ಗಾಗಿ ನಾವು ಕೆಫೆಯ ಲಾಯಲ್ಟಿ ಪ್ರೋಗ್ರಾಂಗೆ ಸ್ವಯಂಚಾಲಿತವಾಗಿ {points} ಪಾಯಿಂಟ್‌ಗಳನ್ನು ಸೇರಿಸಿದ್ದೇವೆ.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "ಪೂರ್ಣಗೊಂಡಿದೆ",  # EN: Completed
    "order_completed_preheader": "ನಿಮ್ಮ ಆರ್ಡರ್ ಪೂರ್ಣಗೊಂಡಿದೆ. ಧನ್ಯವಾದಗಳು!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ಆರ್ಡರ್ ರದ್ದಾಗಿದೆ – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "ನಿಮ್ಮ ಆರ್ಡರ್ ಅನ್ನು ರದ್ದುಗೊಳಿಸಲಾಗಿದೆ",  # EN: Your order has been cancelled
    "order_cancelled_badge": "ರದ್ದಾಗಿದೆ",  # EN: Cancelled
    "order_cancelled_by_client": "ನೀವು ಈ ಆರ್ಡರ್ ಅನ್ನು ರದ್ದುಗೊಳಿಸಿದ್ದೀರಿ.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "ಕೆಫೆಯು ಈ ಆರ್ಡರ್ ಅನ್ನು ರದ್ದುಗೊಳಿಸಿದೆ.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "ಕೆಫೆಯು ಸಮಯಕ್ಕೆ ಸರಿಯಾಗಿ ಆರ್ಡರ್ ಪೂರ್ಣಗೊಳಿಸದ ಕಾರಣ ಅದನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರದ್ದುಗೊಳಿಸಲಾಗಿದೆ.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ಆರ್ಡರ್ ಪಿಕಪ್ ಜ್ಞಾಪನೆ – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "ನಿಮ್ಮ ಆರ್ಡರ್ ಪಿಕಪ್‌ಗಾಗಿ ಕಾಯುತ್ತಿದೆ",  # EN: Your order is waiting for pickup
    "order_reminder_body": "ನಿಮ್ಮ ಆರ್ಡರ್ {time} ಕ್ಕೆ ಪಿಕಪ್‌ಗೆ ಸಿದ್ಧವಾಗಿದೆ ಎಂಬುದನ್ನು ನೆನಪಿಸುತ್ತಿದ್ದೇವೆ (ಸುಮಾರು 15 ನಿಮಿಷಗಳಲ್ಲಿ).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "ಇಂದು {time} ಕ್ಕೆ ಪಿಕಪ್ – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ಮೀಸಲಾತಿ ದೃಢೀಕರಿಸಲಾಗಿದೆ – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ಮೀಸಲಾತಿ ದೃಢೀಕರಿಸಲಾಗಿದೆ",  # EN: Reservation confirmed
    "res_confirmed_badge": "ದೃಢೀಕರಿಸಲಾಗಿದೆ",  # EN: Confirmed
    "res_confirmed_preheader": "ನಿಮ್ಮ ಟೇಬಲ್ ಕಾಯುತ್ತಿದೆ: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "ನಿಮ್ಮ ಟೇಬಲ್ ಮೀಸಲಾತಿಯನ್ನು ತಕ್ಷಣವೇ ದೃಢೀಕರಿಸಲಾಗಿದೆ. ಶೀಘ್ರದಲ್ಲೇ ಭೇಟಿಯಾಗೋಣ!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "ಕೆಫೆಯು ನಿಮ್ಮ ಮೀಸಲಾತಿಯನ್ನು ದೃಢೀಕರಿಸಿದೆ. ಶೀಘ್ರದಲ್ಲೇ ಭೇಟಿಯಾಗೋಣ!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "ಪ್ರಾರಂಭವಾಗುವ ಸಮಯಕ್ಕಿಂತ 30 ನಿಮಿಷಗಳ ಮೊದಲು ನಿಮ್ಮ ಖಾತೆಯಲ್ಲಿ ಮೀಸಲಾತಿಯನ್ನು ರದ್ದುಗೊಳಿಸಬಹುದು.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ಮೀಸಲಾತಿ ಕಳುಹಿಸಲಾಗಿದೆ – ದೃಢೀಕರಣಕ್ಕಾಗಿ ಕಾಯುತ್ತಿದೆ – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "ಮೀಸಲಾತಿ ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸಲಾಗಿದೆ",  # EN: Reservation request sent
    "res_pending_body": "ನಿಮ್ಮ ಮೀಸಲಾತಿ ವಿನಂತಿಯನ್ನು ಕೆಫೆಗೆ ಕಳುಹಿಸಲಾಗಿದೆ. ಕೆಫೆಯು ನಿರ್ಧಾರ ತೆಗೆದುಕೊಂಡ ನಂತರ ನಾವು ನಿಮಗೆ ಇಮೇಲ್ ಮೂಲಕ ತಿಳಿಸುತ್ತೇವೆ.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "ದಿನಾಂಕ: {when}",  # EN: Date: {when}
    "res_declined_subject": "ಮೀಸಲಾತಿ ತಿರಸ್ಕರಿಸಲಾಗಿದೆ – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "ನಿಮ್ಮ ಮೀಸಲಾತಿಯನ್ನು ತಿರಸ್ಕರಿಸಲಾಗಿದೆ",  # EN: Your reservation was declined
    "res_declined_body": "ದುರದೃಷ್ಟವಶಾತ್, ಈ ಸಮಯಕ್ಕೆ ಕೆಫೆಯು ನಿಮ್ಮ ಮೀಸಲಾತಿಯನ್ನು ಸ್ವೀಕರಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ದಯವಿಟ್ಟು ಬೇರೆ ಸಮಯವನ್ನು ಆಯ್ಕೆಮಾಡಿ.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "ತಿರಸ್ಕರಿಸಲಾಗಿದೆ",  # EN: Declined
    "res_declined_preheader": "ಈ ಸಮಯಕ್ಕೆ ಕೆಫೆಯು ಮೀಸಲಾತಿಯನ್ನು ಸ್ವೀಕರಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ಮೀಸಲಾತಿ ರದ್ದಾಗಿದೆ – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ನಿಮ್ಮ ಮೀಸಲಾತಿಯನ್ನು ರದ್ದುಗೊಳಿಸಲಾಗಿದೆ",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "ರದ್ದಾಗಿದೆ",  # EN: Cancelled
    "res_cancelled_by_client": "ನೀವು ಈ ಮೀಸಲಾತಿಯನ್ನು ರದ್ದುಗೊಳಿಸಿದ್ದೀರಿ.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "ಕೆಫೆಯು ಈ ಮೀಸಲಾತಿಯನ್ನು ರದ್ದುಗೊಳಿಸಿದೆ.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "ಮೀಸಲಾತಿ ಅವಧಿ ಮುಗಿದಿದೆ — ದಿನಾಂಕದ ಮೊದಲು ಕೆಫೆಯು ಪ್ರತಿಕ್ರಿಯಿಸಲಿಲ್ಲ.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "ಮೀಸಲಾತಿ ಜ್ಞಾಪನೆ – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "ನಿಮ್ಮ ಮೀಸಲಾತಿ ಸಮಯ ಹತ್ತಿರವಾಗುತ್ತಿದೆ",  # EN: Your reservation is coming up
    "res_reminder_body": "ಇಂದು {time} ಕ್ಕೆ ಇರುವ ನಿಮ್ಮ ಟೇಬಲ್ ಮೀಸಲಾತಿಯ ಕುರಿತು ಜ್ಞಾಪನೆ — ಅದು ಶೀಘ್ರದಲ್ಲೇ ಪ್ರಾರಂಭವಾಗಲಿದೆ.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "ಇಂದು {time} ಕ್ಕೆ ಮೀಸಲಾತಿ – {cafe}",  # EN: Reservation today at {time} – {cafe}
}