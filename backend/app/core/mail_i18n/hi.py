"""Maile — Hindi (हिन्दी). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "नमस्ते!",  # EN: Hi!
    "signoff": "सादर,\nCaffenacci टीम",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "कुल",  # EN: Total
    "auto": "यह संदेश स्वचालित रूप से भेजा गया है — कृपया इसका उत्तर न दें।",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "कैफ़े, मेन्यू और रिज़र्वेशन एक ही जगह पर",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}-{m}-{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} को {time} बजे",  # EN: {date} at {time}
    "footer_local_time": "समय कैफ़े के स्थानीय समय के अनुसार दिखाए गए हैं।",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "कैफ़े देखें",  # EN: View the café
    "label_cafe": "कैफ़े",  # EN: Café
    "label_address": "पता",  # EN: Address
    "label_pickup": "पिकअप",  # EN: Pickup
    "label_term": "तारीख़ और समय",  # EN: Date and time
    "label_guests": "मेहमान",  # EN: Guests
    "label_table": "टेबल",  # EN: Table
    "label_comment": "आपकी टिप्पणी",  # EN: Your comment
    "label_status": "स्थिति",  # EN: Status
    "status_awaiting": "पुष्टि की प्रतीक्षा में",  # EN: Awaiting confirmation
    "badge_reminder": "रिमाइंडर",  # EN: Reminder
    "table_standard": "सामान्य टेबल",  # EN: Standard table
    "table_communal": "साझा टेबल",  # EN: Communal table
    "table_special": "विशेष टेबल",  # EN: Special table
    "table_default": "टेबल",  # EN: Table
    "table_desc": "{type}, {seats} सीटें",  # EN: {type}, {seats} seats
    "owner_note": "कैफ़े की ओर से संदेश: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ऑर्डर प्राप्त हुआ – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "आपका ऑर्डर तैयार होने की प्रतीक्षा में है",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "धन्यवाद! आपका ऑर्डर दर्ज हो गया है और कैफ़े द्वारा तैयार किए जाने की प्रतीक्षा में है। भुगतान पिकअप के समय वहीं पर किया जाता है।",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "आप पिकअप के समय से 30 मिनट पहले तक अपने खाते में ऑर्डर रद्द कर सकते हैं।",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "तैयारी की प्रतीक्षा में",  # EN: Awaiting fulfilment
    "order_pending_preheader": "पिकअप {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ऑर्डर पूरा हुआ – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "आनंद लें!",  # EN: Enjoy!
    "order_completed_body": "आपका ऑर्डर पूरा हो गया है। धन्यवाद और फिर मिलते हैं!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "इस ऑर्डर के लिए हमने कैफ़े के लॉयल्टी प्रोग्राम में स्वचालित रूप से {points} अंक जोड़ दिए हैं।",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "पूरा हुआ",  # EN: Completed
    "order_completed_preheader": "आपका ऑर्डर पूरा हो गया है। धन्यवाद!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ऑर्डर रद्द किया गया – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "आपका ऑर्डर रद्द कर दिया गया है",  # EN: Your order has been cancelled
    "order_cancelled_badge": "रद्द",  # EN: Cancelled
    "order_cancelled_by_client": "आपने यह ऑर्डर रद्द कर दिया है।",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "यह ऑर्डर कैफ़े द्वारा रद्द कर दिया गया है।",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "यह ऑर्डर स्वचालित रूप से रद्द हो गया क्योंकि कैफ़े ने इसे समय पर पूरा नहीं किया।",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ऑर्डर पिकअप रिमाइंडर – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "आपका ऑर्डर पिकअप के लिए तैयार है",  # EN: Your order is waiting for pickup
    "order_reminder_body": "रिमाइंडर: आपका ऑर्डर {time} बजे पिकअप के लिए तैयार है (लगभग 15 मिनट में)।",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "आज {time} बजे पिकअप – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "रिज़र्वेशन की पुष्टि हुई – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "रिज़र्वेशन की पुष्टि हुई",  # EN: Reservation confirmed
    "res_confirmed_badge": "पुष्ट",  # EN: Confirmed
    "res_confirmed_preheader": "आपकी टेबल तैयार है: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "आपके टेबल रिज़र्वेशन की तुरंत पुष्टि हो गई है। जल्द ही मिलते हैं!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "कैफ़े ने आपके रिज़र्वेशन की पुष्टि कर दी है। जल्द ही मिलते हैं!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "आप शुरू होने के समय से 30 मिनट पहले तक अपने खाते में रिज़र्वेशन रद्द कर सकते हैं।",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "रिज़र्वेशन अनुरोध भेजा गया – पुष्टि की प्रतीक्षा में – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "रिज़र्वेशन अनुरोध भेजा गया",  # EN: Reservation request sent
    "res_pending_body": "आपका रिज़र्वेशन अनुरोध कैफ़े को भेज दिया गया है। जैसे ही कैफ़े कोई निर्णय लेगा, हम आपको ईमेल द्वारा सूचित करेंगे।",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "तारीख़: {when}",  # EN: Date: {when}
    "res_declined_subject": "रिज़र्वेशन अस्वीकार किया गया – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "आपका रिज़र्वेशन अस्वीकार कर दिया गया",  # EN: Your reservation was declined
    "res_declined_body": "खेद है, कैफ़े इस समय के लिए आपका रिज़र्वेशन स्वीकार नहीं कर सका। कृपया कोई अन्य समय चुनें।",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "अस्वीकृत",  # EN: Declined
    "res_declined_preheader": "कैफ़े इस समय के लिए रिज़र्वेशन स्वीकार नहीं कर सका।",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "रिज़र्वेशन रद्द किया गया – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "आपका रिज़र्वेशन रद्द कर दिया गया है",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "रद्द",  # EN: Cancelled
    "res_cancelled_by_client": "आपने यह रिज़र्वेशन रद्द कर दिया है।",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "यह रिज़र्वेशन कैफ़े द्वारा रद्द कर दिया गया है।",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "रिज़र्वेशन की समय-सीमा समाप्त हो गई — कैफ़े ने तारीख़ से पहले जवाब नहीं दिया।",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "रिज़र्वेशन रिमाइंडर – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "आपका रिज़र्वेशन जल्द ही है",  # EN: Your reservation is coming up
    "res_reminder_body": "आज {time} बजे आपके टेबल रिज़र्वेशन के बारे में रिमाइंडर — यह जल्द ही शुरू हो रहा है।",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "आज {time} बजे रिज़र्वेशन – {cafe}",  # EN: Reservation today at {time} – {cafe}
}