"""Maile — Telugu (తెలుగు). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "నమస్కారం!",  # EN: Hi!
    "signoff": "భవదీయులు,\nCaffenacci బృందం",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "మొత్తం",  # EN: Total
    "auto": "ఈ సందేశం స్వయంచాలకంగా పంపబడింది — దయచేసి దీనికి ప్రత్యుత్తరం ఇవ్వవద్దు.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "కేఫ్‌లు, మెనూలు మరియు రిజర్వేషన్లు ఒకే చోట",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date}న {time} గంటలకు",  # EN: {date} at {time}
    "footer_local_time": "సమయాలు కేఫ్ యొక్క స్థానిక సమయంలో చూపబడతాయి.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "కేఫ్‌ను చూడండి",  # EN: View the café
    "label_cafe": "కేఫ్",  # EN: Café
    "label_address": "చిరునామా",  # EN: Address
    "label_pickup": "పికప్ సమయం",  # EN: Pickup
    "label_term": "తేదీ మరియు సమయం",  # EN: Date and time
    "label_guests": "అతిథులు",  # EN: Guests
    "label_table": "టేబుల్",  # EN: Table
    "label_comment": "మీ వ్యాఖ్య",  # EN: Your comment
    "label_status": "స్థితి",  # EN: Status
    "status_awaiting": "నిర్ధారణ కోసం వేచి ఉంది",  # EN: Awaiting confirmation
    "badge_reminder": "రిమైండర్",  # EN: Reminder
    "table_standard": "సాధారణ టేబుల్",  # EN: Standard table
    "table_communal": "ఉమ్మడి టేబుల్",  # EN: Communal table
    "table_special": "ప్రత్యేక టేబుల్",  # EN: Special table
    "table_default": "టేబుల్",  # EN: Table
    "table_desc": "{type}, {seats} సీట్లు",  # EN: {type}, {seats} seats
    "owner_note": "కేఫ్ నుండి సందేశం: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ఆర్డర్ అందింది – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "మీ ఆర్డర్ సిద్ధం కావడానికి వేచి ఉంది",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "ధన్యవాదాలు! మీ ఆర్డర్ నమోదు చేయబడింది మరియు కేఫ్ ద్వారా సిద్ధం కావడానికి వేచి ఉంది. పికప్ సమయంలో నేరుగా చెల్లింపు చేయవచ్చు.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "పికప్ సమయానికి 30 నిమిషాల ముందు వరకు మీరు మీ ఖాతాలో ఆర్డర్‌ను రద్దు చేయవచ్చు.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "పూర్తి కావడానికి వేచి ఉంది",  # EN: Awaiting fulfilment
    "order_pending_preheader": "పికప్ {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ఆర్డర్ పూర్తయింది – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "ఆస్వాదించండి!",  # EN: Enjoy!
    "order_completed_body": "మీ ఆర్డర్ పూర్తయింది. ధన్యవాదాలు, మళ్లీ కలుద్దాం!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "ఈ ఆర్డర్ కోసం కేఫ్ యొక్క లాయల్టీ ప్రోగ్రామ్‌కు మేము స్వయంచాలకంగా {points} పాయింట్లను జోడించాము.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "పూర్తయింది",  # EN: Completed
    "order_completed_preheader": "మీ ఆర్డర్ పూర్తయింది. ధన్యవాదాలు!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ఆర్డర్ రద్దు చేయబడింది – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "మీ ఆర్డర్ రద్దు చేయబడింది",  # EN: Your order has been cancelled
    "order_cancelled_badge": "రద్దు చేయబడింది",  # EN: Cancelled
    "order_cancelled_by_client": "ఈ ఆర్డర్‌ను మీరు రద్దు చేశారు.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "ఈ ఆర్డర్ కేఫ్ ద్వారా రద్దు చేయబడింది.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "కేఫ్ సకాలంలో ఆర్డర్‌ను పూర్తి చేయనందున ఇది స్వయంచాలకంగా రద్దు చేయబడింది.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ఆర్డర్ పికప్ రిమైండర్ – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "మీ ఆర్డర్ పికప్ కోసం సిద్ధంగా ఉంది",  # EN: Your order is waiting for pickup
    "order_reminder_body": "మీ ఆర్డర్ {time} గంటలకు (సుమారు 15 నిమిషాల్లో) పికప్ కోసం సిద్ధంగా ఉంటుందని గుర్తు చేస్తున్నాము.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "ఈరోజు {time} గంటలకు పికప్ – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "రిజర్వేషన్ నిర్ధారించబడింది – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "రిజర్వేషన్ నిర్ధారించబడింది",  # EN: Reservation confirmed
    "res_confirmed_badge": "నిర్ధారించబడింది",  # EN: Confirmed
    "res_confirmed_preheader": "మీ టేబుల్ వేచి ఉంది: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "మీ టేబుల్ రిజర్వేషన్ వెంటనే నిర్ధారించబడింది. త్వరలో కలుద్దాం!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "కేఫ్ మీ రిజర్వేషన్‌ను నిర్ధారించింది. త్వరలో కలుద్దాం!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "ప్రారంభ సమయానికి 30 నిమిషాల ముందు వరకు మీరు మీ ఖాతాలో రిజర్వేషన్‌ను రద్దు చేయవచ్చు.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "రిజర్వేషన్ పంపబడింది – నిర్ధారణ కోసం వేచి ఉంది – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "రిజర్వేషన్ అభ్యర్థన పంపబడింది",  # EN: Reservation request sent
    "res_pending_body": "మీ రిజర్వేషన్ అభ్యర్థన కేఫ్‌కు పంపబడింది. కేఫ్ నిర్ణయం తీసుకున్న వెంటనే మేము మీకు ఇమెయిల్ ద్వారా తెలియజేస్తాము.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "తేదీ: {when}",  # EN: Date: {when}
    "res_declined_subject": "రిజర్వేషన్ తిరస్కరించబడింది – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "మీ రిజర్వేషన్ తిరస్కరించబడింది",  # EN: Your reservation was declined
    "res_declined_body": "దురదృష్టవశాత్తు, ఈ సమయానికి మీ రిజర్వేషన్‌ను కేఫ్ అంగీకరించలేకపోయింది. దయచేసి వేరే సమయాన్ని ఎంచుకోండి.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "తిరస్కరించబడింది",  # EN: Declined
    "res_declined_preheader": "ఈ సమయానికి కేఫ్ రిజర్వేషన్‌ను అంగీకరించలేకపోయింది.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "రిజర్వేషన్ రద్దు చేయబడింది – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "మీ రిజర్వేషన్ రద్దు చేయబడింది",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "రద్దు చేయబడింది",  # EN: Cancelled
    "res_cancelled_by_client": "ఈ రిజర్వేషన్‌ను మీరు రద్దు చేశారు.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "ఈ రిజర్వేషన్ కేఫ్ ద్వారా రద్దు చేయబడింది.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "రిజర్వేషన్ గడువు ముగిసింది — తేదీకి ముందు కేఫ్ స్పందించలేదు.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "రిజర్వేషన్ రిమైండర్ – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "మీ రిజర్వేషన్ సమీపిస్తోంది",  # EN: Your reservation is coming up
    "res_reminder_body": "ఈరోజు {time} గంటలకు ఉన్న మీ టేబుల్ రిజర్వేషన్ గురించి రిమైండర్ — ఇది త్వరలో ప్రారంభమవుతుంది.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "ఈరోజు {time} గంటలకు రిజర్వేషన్ – {cafe}",  # EN: Reservation today at {time} – {cafe}
}