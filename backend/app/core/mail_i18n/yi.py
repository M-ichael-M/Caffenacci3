"""Maile — Yiddish (ייִדיש). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "אַ גוטן!",  # EN: Hi!
    "signoff": "מיט דרײַ-דרך-ארץ,\nדי Caffenacci מאַנשאַפֿט",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "סך-הכל",  # EN: Total
    "auto": "די דאָזיקע מעלדונג איז געשיקט געוואָרן אויטאָמאַטיש — ביטע נישט ענטפֿערן אויף איר.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "קאַפֿעען, מעניועס און רעזערוואַציעס אויף איין אָרט",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} אַ זייגער {time}",  # EN: {date} at {time}
    "footer_local_time": "די צײַטן ווערן געוויזן לויט דער אָרטיקער צײַט פֿונעם קאַפֿע.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "זעט דעם קאַפֿע",  # EN: View the café
    "label_cafe": "קאַפֿע",  # EN: Café
    "label_address": "אַדרעס",  # EN: Address
    "label_pickup": "אָפּנעמען",  # EN: Pickup
    "label_term": "דאַטע און צײַט",  # EN: Date and time
    "label_guests": "געסט",  # EN: Guests
    "label_table": "טיש",  # EN: Table
    "label_comment": "אײַער קאָמענטאַר",  # EN: Your comment
    "label_status": "סטאַטוס",  # EN: Status
    "status_awaiting": "וואַרט אויף באַשטעטיקונג",  # EN: Awaiting confirmation
    "badge_reminder": "דערמאָנונג",  # EN: Reminder
    "table_standard": "געוויינטלעכער טיש",  # EN: Standard table
    "table_communal": "געמיינזאַמער טיש",  # EN: Communal table
    "table_special": "ספּעציעלער טיש",  # EN: Special table
    "table_default": "טיש",  # EN: Table
    "table_desc": "{type}, {seats} פּלעצער",  # EN: {type}, {seats} seats
    "owner_note": "מעלדונג פֿונעם קאַפֿע: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "באַשטעלונג דערהאַלטן – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "אײַער באַשטעלונג וואַרט אויף דורכפֿירונג",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "אַ דאַנק! אײַער באַשטעלונג איז אַרײַנגעגעבן געוואָרן און וואַרט צו ווערן צוגעגרייט דורכן קאַפֿע. מע באַצאָלט אויפֿן אָרט, בײַם אָפּנעמען.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "איר קענט אָפּרופֿן די באַשטעלונג אין אײַער קאָנטע ביז 30 מינוט פֿאַר דער אָפּנעם-צײַט.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "וואַרט אויף דורכפֿירונג",  # EN: Awaiting fulfilment
    "order_pending_preheader": "אָפּנעמען {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "באַשטעלונג דורכגעפֿירט – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "געניסט!",  # EN: Enjoy!
    "order_completed_body": "אײַער באַשטעלונג איז דורכגעפֿירט געוואָרן. אַ דאַנק און ביז ווידער!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "פֿאַר דער דאָזיקער באַשטעלונג האָבן מיר אויטאָמאַטיש צוגעלייגט {points} פּונקטן צו דער לאָיאַליטעט-פּראָגראַם פֿונעם קאַפֿע.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "דורכגעפֿירט",  # EN: Completed
    "order_completed_preheader": "אײַער באַשטעלונג איז דורכגעפֿירט געוואָרן. אַ דאַנק!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "באַשטעלונג אָפּגערופֿן – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "אײַער באַשטעלונג איז אָפּגערופֿן געוואָרן",  # EN: Your order has been cancelled
    "order_cancelled_badge": "אָפּגערופֿן",  # EN: Cancelled
    "order_cancelled_by_client": "איר האָט אָפּגערופֿן די דאָזיקע באַשטעלונג.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "די באַשטעלונג איז אָפּגערופֿן געוואָרן דורכן קאַפֿע.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "די באַשטעלונג איז אָפּגערופֿן געוואָרן אויטאָמאַטיש, ווײַל דער קאַפֿע האָט זי נישט דורכגעפֿירט אין צײַט.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "דערמאָנונג וועגן אָפּנעמען די באַשטעלונג – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "אײַער באַשטעלונג וואַרט אויף אָפּנעמען",  # EN: Your order is waiting for pickup
    "order_reminder_body": "אַ דערמאָנונג אַז אײַער באַשטעלונג איז גרייט צום אָפּנעמען אַ זייגער {time} (אין אַרום 15 מינוט).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "אָפּנעמען הײַנט אַ זייגער {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "רעזערוואַציע באַשטעטיקט – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "רעזערוואַציע באַשטעטיקט",  # EN: Reservation confirmed
    "res_confirmed_badge": "באַשטעטיקט",  # EN: Confirmed
    "res_confirmed_preheader": "אײַער טיש וואַרט: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "אײַער טיש-רעזערוואַציע איז באַשטעטיקט געוואָרן גלײַך. ביז באַלד!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "דער קאַפֿע האָט באַשטעטיקט אײַער רעזערוואַציע. ביז באַלד!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "איר קענט אָפּרופֿן די רעזערוואַציע אין אײַער קאָנטע ביז 30 מינוט פֿאַר דער אָנהייב-צײַט.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "רעזערוואַציע געשיקט – וואַרט אויף באַשטעטיקונג – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "בקשה פֿאַר רעזערוואַציע געשיקט",  # EN: Reservation request sent
    "res_pending_body": "אײַער בקשה פֿאַר רעזערוואַציע איז געשיקט געוואָרן צום קאַפֿע. מיר וועלן אײַך לאָזן וויסן דורך בליצפּאָסט אַזוי גיך ווי דער קאַפֿע וועט באַשליסן.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "דאַטע: {when}",  # EN: Date: {when}
    "res_declined_subject": "רעזערוואַציע אָפּגעזאָגט – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "אײַער רעזערוואַציע איז אָפּגעזאָגט געוואָרן",  # EN: Your reservation was declined
    "res_declined_body": "ליידער האָט דער קאַפֿע נישט געקענט אָננעמען אײַער רעזערוואַציע אויף דער דאָזיקער צײַט. ביטע קלייבט אויס אַן אַנדער צײַט.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "אָפּגעזאָגט",  # EN: Declined
    "res_declined_preheader": "דער קאַפֿע האָט נישט געקענט אָננעמען די רעזערוואַציע אויף דער דאָזיקער צײַט.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "רעזערוואַציע אָפּגערופֿן – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "אײַער רעזערוואַציע איז אָפּגערופֿן געוואָרן",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "אָפּגערופֿן",  # EN: Cancelled
    "res_cancelled_by_client": "איר האָט אָפּגערופֿן די דאָזיקע רעזערוואַציע.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "די רעזערוואַציע איז אָפּגערופֿן געוואָרן דורכן קאַפֿע.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "די רעזערוואַציע איז אויסגעגאַנגען — דער קאַפֿע האָט נישט געענטפֿערט פֿאַר דער דאַטע.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "דערמאָנונג וועגן רעזערוואַציע – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "אײַער רעזערוואַציע קומט אָן באַלד",  # EN: Your reservation is coming up
    "res_reminder_body": "אַ דערמאָנונג וועגן אײַער טיש-רעזערוואַציע הײַנט אַ זייגער {time} — זי הייבט זיך באַלד אָן.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "רעזערוואַציע הײַנט אַ זייגער {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}