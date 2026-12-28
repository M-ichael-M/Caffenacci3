"""Maile — Tamil (தமிழ்). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "வணக்கம்!",  # EN: Hi!
    "signoff": "அன்புடன்,\nCaffenacci குழுவினர்",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "மொத்தம்",  # EN: Total
    "auto": "இந்தச் செய்தி தானாகவே அனுப்பப்பட்டது — தயவுசெய்து இதற்குப் பதிலளிக்க வேண்டாம்.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "கஃபேக்கள், மெனுக்கள் மற்றும் முன்பதிவுகள் ஒரே இடத்தில்",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} அன்று {time} மணிக்கு",  # EN: {date} at {time}
    "footer_local_time": "நேரங்கள் கஃபேவின் உள்ளூர் நேரத்தில் காட்டப்படுகின்றன.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "கஃபேவைப் பார்க்கவும்",  # EN: View the café
    "label_cafe": "கஃபே",  # EN: Café
    "label_address": "முகவரி",  # EN: Address
    "label_pickup": "எடுத்துச் செல்லும் நேரம்",  # EN: Pickup
    "label_term": "தேதி மற்றும் நேரம்",  # EN: Date and time
    "label_guests": "விருந்தினர்கள்",  # EN: Guests
    "label_table": "மேசை",  # EN: Table
    "label_comment": "உங்கள் கருத்து",  # EN: Your comment
    "label_status": "நிலை",  # EN: Status
    "status_awaiting": "உறுதிப்படுத்தலுக்காகக் காத்திருக்கிறது",  # EN: Awaiting confirmation
    "badge_reminder": "நினைவூட்டல்",  # EN: Reminder
    "table_standard": "சாதாரண மேசை",  # EN: Standard table
    "table_communal": "பொது மேசை",  # EN: Communal table
    "table_special": "சிறப்பு மேசை",  # EN: Special table
    "table_default": "மேசை",  # EN: Table
    "table_desc": "{type}, {seats} இருக்கைகள்",  # EN: {type}, {seats} seats
    "owner_note": "கஃபேவின் செய்தி: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ஆர்டர் பெறப்பட்டது – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "உங்கள் ஆர்டர் நிறைவேற்றப்படக் காத்திருக்கிறது",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "நன்றி! உங்கள் ஆர்டர் பதிவு செய்யப்பட்டு, கஃபேயால் தயாரிக்கப்படக் காத்திருக்கிறது. ஆர்டரைப் பெறும்போது நேரில் பணம் செலுத்தலாம்.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "எடுத்துச் செல்லும் நேரத்திற்கு 30 நிமிடங்களுக்கு முன்பு வரை உங்கள் கணக்கில் ஆர்டரை ரத்து செய்யலாம்.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "நிறைவேற்றக் காத்திருக்கிறது",  # EN: Awaiting fulfilment
    "order_pending_preheader": "எடுத்துச் செல்லுதல் {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ஆர்டர் நிறைவடைந்தது – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "சுவைத்து மகிழுங்கள்!",  # EN: Enjoy!
    "order_completed_body": "உங்கள் ஆர்டர் நிறைவடைந்தது. நன்றி, மீண்டும் சந்திப்போம்!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "இந்த ஆர்டருக்காக கஃபேவின் விசுவாசத் திட்டத்தில் {points} புள்ளிகளைத் தானாகவே சேர்த்துள்ளோம்.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "நிறைவடைந்தது",  # EN: Completed
    "order_completed_preheader": "உங்கள் ஆர்டர் நிறைவடைந்தது. நன்றி!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ஆர்டர் ரத்து செய்யப்பட்டது – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "உங்கள் ஆர்டர் ரத்து செய்யப்பட்டுள்ளது",  # EN: Your order has been cancelled
    "order_cancelled_badge": "ரத்து செய்யப்பட்டது",  # EN: Cancelled
    "order_cancelled_by_client": "இந்த ஆர்டரை நீங்கள் ரத்து செய்தீர்கள்.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "இந்த ஆர்டர் கஃபேயால் ரத்து செய்யப்பட்டது.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "கஃபே சரியான நேரத்தில் ஆர்டரை நிறைவேற்றாததால் அது தானாகவே ரத்து செய்யப்பட்டது.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ஆர்டர் எடுத்துச் செல்வதற்கான நினைவூட்டல் – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "உங்கள் ஆர்டர் எடுத்துச் செல்லத் தயாராக உள்ளது",  # EN: Your order is waiting for pickup
    "order_reminder_body": "உங்கள் ஆர்டர் {time} மணிக்கு (சுமார் 15 நிமிடங்களில்) எடுத்துச் செல்லத் தயாராக இருக்கும் என்பதை நினைவூட்டுகிறோம்.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "இன்று {time} மணிக்கு எடுத்துச் செல்லுதல் – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "முன்பதிவு உறுதிசெய்யப்பட்டது – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "முன்பதிவு உறுதிசெய்யப்பட்டது",  # EN: Reservation confirmed
    "res_confirmed_badge": "உறுதிசெய்யப்பட்டது",  # EN: Confirmed
    "res_confirmed_preheader": "உங்கள் மேசை காத்திருக்கிறது: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "உங்கள் மேசை முன்பதிவு உடனடியாக உறுதிசெய்யப்பட்டது. விரைவில் சந்திப்போம்!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "கஃபே உங்கள் முன்பதிவை உறுதிசெய்துள்ளது. விரைவில் சந்திப்போம்!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "தொடங்கும் நேரத்திற்கு 30 நிமிடங்களுக்கு முன்பு வரை உங்கள் கணக்கில் முன்பதிவை ரத்து செய்யலாம்.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "முன்பதிவு அனுப்பப்பட்டது – உறுதிப்படுத்தலுக்காகக் காத்திருக்கிறது – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "முன்பதிவுக் கோரிக்கை அனுப்பப்பட்டது",  # EN: Reservation request sent
    "res_pending_body": "உங்கள் முன்பதிவுக் கோரிக்கை கஃபேவுக்கு அனுப்பப்பட்டுள்ளது. கஃபே முடிவெடுத்தவுடன் மின்னஞ்சல் மூலம் உங்களுக்குத் தெரிவிப்போம்.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "தேதி: {when}",  # EN: Date: {when}
    "res_declined_subject": "முன்பதிவு நிராகரிக்கப்பட்டது – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "உங்கள் முன்பதிவு நிராகரிக்கப்பட்டது",  # EN: Your reservation was declined
    "res_declined_body": "துரதிர்ஷ்டவசமாக, இந்த நேரத்திற்கான உங்கள் முன்பதிவைக் கஃபேயால் ஏற்க முடியவில்லை. தயவுசெய்து வேறு நேரத்தைத் தேர்ந்தெடுக்கவும்.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "நிராகரிக்கப்பட்டது",  # EN: Declined
    "res_declined_preheader": "இந்த நேரத்திற்கான முன்பதிவைக் கஃபேயால் ஏற்க முடியவில்லை.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "முன்பதிவு ரத்து செய்யப்பட்டது – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "உங்கள் முன்பதிவு ரத்து செய்யப்பட்டுள்ளது",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "ரத்து செய்யப்பட்டது",  # EN: Cancelled
    "res_cancelled_by_client": "இந்த முன்பதிவை நீங்கள் ரத்து செய்தீர்கள்.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "இந்த முன்பதிவு கஃபேயால் ரத்து செய்யப்பட்டது.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "முன்பதிவு காலாவதியானது — குறிப்பிட்ட தேதிக்கு முன்பு கஃபே பதிலளிக்கவில்லை.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "முன்பதிவு நினைவூட்டல் – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "உங்கள் முன்பதிவு நெருங்கிவிட்டது",  # EN: Your reservation is coming up
    "res_reminder_body": "இன்று {time} மணிக்கு உள்ள உங்கள் மேசை முன்பதிவை நினைவூட்டுகிறோம் — அது விரைவில் தொடங்கும்.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "இன்று {time} மணிக்கு முன்பதிவு – {cafe}",  # EN: Reservation today at {time} – {cafe}
}