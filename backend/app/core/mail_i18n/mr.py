"""Maile — Marathi (मराठी). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "नमस्कार!",  # EN: Hi!
    "signoff": "आपला नम्र,\nCaffenacci टीम",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "एकूण",  # EN: Total
    "auto": "हा संदेश आपोआप पाठवला गेला आहे — कृपया याला उत्तर देऊ नका.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "कॅफे, मेनू आणि आरक्षणे एकाच ठिकाणी",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} रोजी {time} वाजता",  # EN: {date} at {time}
    "footer_local_time": "वेळा कॅफेच्या स्थानिक वेळेनुसार दर्शविल्या आहेत.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "कॅफे पहा",  # EN: View the café
    "label_cafe": "कॅफे",  # EN: Café
    "label_address": "पत्ता",  # EN: Address
    "label_pickup": "पिकअप",  # EN: Pickup
    "label_term": "तारीख आणि वेळ",  # EN: Date and time
    "label_guests": "पाहुणे",  # EN: Guests
    "label_table": "टेबल",  # EN: Table
    "label_comment": "तुमची टिप्पणी",  # EN: Your comment
    "label_status": "स्थिती",  # EN: Status
    "status_awaiting": "पुष्टीकरणाची प्रतीक्षा आहे",  # EN: Awaiting confirmation
    "badge_reminder": "स्मरणपत्र",  # EN: Reminder
    "table_standard": "सामान्य टेबल",  # EN: Standard table
    "table_communal": "सामुदायिक टेबल",  # EN: Communal table
    "table_special": "विशेष टेबल",  # EN: Special table
    "table_default": "टेबल",  # EN: Table
    "table_desc": "{type}, {seats} जागा",  # EN: {type}, {seats} seats
    "owner_note": "कॅफेकडून संदेश: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ऑर्डर प्राप्त झाली – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "तुमची ऑर्डर तयार होण्याची प्रतीक्षा करत आहे",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "धन्यवाद! तुमची ऑर्डर नोंदवली गेली आहे आणि कॅफेमध्ये तयार होण्याची प्रतीक्षा करत आहे. पेमेंट पिकअपच्या वेळी जागेवरच करायचे आहे.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "तुम्ही पिकअपच्या वेळेच्या 30 मिनिटे आधीपर्यंत तुमच्या खात्यातून ऑर्डर रद्द करू शकता.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "तयार होण्याची प्रतीक्षा",  # EN: Awaiting fulfilment
    "order_pending_preheader": "पिकअप {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ऑर्डर पूर्ण झाली – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "आनंद घ्या!",  # EN: Enjoy!
    "order_completed_body": "तुमची ऑर्डर पूर्ण झाली आहे. धन्यवाद आणि पुन्हा भेटू!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "या ऑर्डरसाठी आम्ही कॅफेच्या लॉयल्टी प्रोग्राममध्ये आपोआप {points} पॉइंट्स जोडले आहेत.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "पूर्ण झाले",  # EN: Completed
    "order_completed_preheader": "तुमची ऑर्डर पूर्ण झाली आहे. धन्यवाद!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ऑर्डर रद्द केली – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "तुमची ऑर्डर रद्द करण्यात आली आहे",  # EN: Your order has been cancelled
    "order_cancelled_badge": "रद्द केले",  # EN: Cancelled
    "order_cancelled_by_client": "तुम्ही ही ऑर्डर रद्द केली आहे.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "कॅफेने ही ऑर्डर रद्द केली आहे.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "कॅफेने वेळेत पूर्ण न केल्यामुळे ऑर्डर आपोआप रद्द करण्यात आली.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ऑर्डर पिकअप स्मरणपत्र – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "तुमची ऑर्डर पिकअपसाठी तयार आहे",  # EN: Your order is waiting for pickup
    "order_reminder_body": "एक स्मरणपत्र: तुमची ऑर्डर {time} वाजता (सुमारे 15 मिनिटांत) पिकअपसाठी तयार असेल.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "आज {time} वाजता पिकअप – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "आरक्षण निश्चित झाले – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "आरक्षण निश्चित झाले",  # EN: Reservation confirmed
    "res_confirmed_badge": "निश्चित केले",  # EN: Confirmed
    "res_confirmed_preheader": "तुमचे टेबल तयार आहे: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "तुमचे टेबल आरक्षण लगेच निश्चित झाले आहे. लवकरच भेटू!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "कॅफेने तुमच्या आरक्षणाची पुष्टी केली आहे. लवकरच भेटू!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "तुम्ही सुरू होण्याच्या वेळेच्या 30 मिनिटे आधीपर्यंत तुमच्या खात्यातून आरक्षण रद्द करू शकता.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "आरक्षण पाठवले – पुष्टीकरणाची प्रतीक्षा – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "आरक्षण विनंती पाठवली",  # EN: Reservation request sent
    "res_pending_body": "तुमची आरक्षण विनंती कॅफेकडे पाठवली आहे. कॅफेने निर्णय घेतल्यावर आम्ही तुम्हाला ईमेलद्वारे कळवू.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "तारीख: {when}",  # EN: Date: {when}
    "res_declined_subject": "आरक्षण नाकारले – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "तुमचे आरक्षण नाकारण्यात आले",  # EN: Your reservation was declined
    "res_declined_body": "दुर्दैवाने, कॅफे या वेळेसाठी तुमचे आरक्षण स्वीकारू शकले नाही. कृपया दुसरी वेळ निवडा.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "नाकारले",  # EN: Declined
    "res_declined_preheader": "कॅफे या वेळेसाठी आरक्षण स्वीकारू शकले नाही.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "आरक्षण रद्द केले – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "तुमचे आरक्षण रद्द करण्यात आले आहे",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "रद्द केले",  # EN: Cancelled
    "res_cancelled_by_client": "तुम्ही हे आरक्षण रद्द केले आहे.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "कॅफेने हे आरक्षण रद्द केले आहे.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "आरक्षणाची मुदत संपली — कॅफेने तारखेपूर्वी प्रतिसाद दिला नाही.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "आरक्षण स्मरणपत्र – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "तुमच्या आरक्षणाची वेळ जवळ आली आहे",  # EN: Your reservation is coming up
    "res_reminder_body": "आज {time} वाजताच्या तुमच्या टेबल आरक्षणाबद्दल स्मरणपत्र — ते लवकरच सुरू होत आहे.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "आज {time} वाजता आरक्षण – {cafe}",  # EN: Reservation today at {time} – {cafe}
}