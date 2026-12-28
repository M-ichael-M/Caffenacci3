"""Maile — Turkmen (Türkmençe). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Salam!",  # EN: Hi!
    "signoff": "Hormatlamak bilen,\nCaffenacci topary",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Jemi",  # EN: Total
    "auto": "Bu habar awtomatiki usulda iberildi — haýyş, oňa jogap bermäň.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafeler, menýular we bronlamalar bir ýerde",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} sagat {time}",  # EN: {date} at {time}
    "footer_local_time": "Wagtlar kafeniň ýerli wagty boýunça görkezilýär.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Kafeni görmek",  # EN: View the café
    "label_cafe": "Kafe",  # EN: Café
    "label_address": "Salgy",  # EN: Address
    "label_pickup": "Almak",  # EN: Pickup
    "label_term": "Sene we wagt",  # EN: Date and time
    "label_guests": "Myhmanlar",  # EN: Guests
    "label_table": "Stol",  # EN: Table
    "label_comment": "Siziň teswiriňiz",  # EN: Your comment
    "label_status": "Ýagdaýy",  # EN: Status
    "status_awaiting": "Tassyklaýşa garaşylýar",  # EN: Awaiting confirmation
    "badge_reminder": "Ýatlatma",  # EN: Reminder
    "table_standard": "Adaty stol",  # EN: Standard table
    "table_communal": "Umumy stol",  # EN: Communal table
    "table_special": "Ýörite stol",  # EN: Special table
    "table_default": "Stol",  # EN: Table
    "table_desc": "{type}, {seats} orun",  # EN: {type}, {seats} seats
    "owner_note": "Kafeden habar: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Sargyt kabul edildi – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Sargydyňyz ýerine ýetirilmegine garaşýar",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Sag boluň! Sargydyňyz ýerleşdirildi we kafe tarapyndan taýýarlanmagyna garaşylýar. Töleg sargyt alnanda ýerinde edilýär.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Sargydy hasabyňyzdan almak wagtyndan 30 minut öň ýatyryp bilersiňiz.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Ýerine ýetirilmegine garaşylýar",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Almak {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Sargyt tamamlandy – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Işdäňiz açyk bolsun!",  # EN: Enjoy!
    "order_completed_body": "Sargydyňyz tamamlandy. Sag boluň we ýene görüşýänçäk!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Bu sargyt üçin kafeniň wepalylyk programmasyna awtomatiki usulda {points} bal goşduk.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Tamamlandy",  # EN: Completed
    "order_completed_preheader": "Sargydyňyz tamamlandy. Sag boluň!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Sargyt ýatyryldy – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Sargydyňyz ýatyryldy",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Ýatyryldy",  # EN: Cancelled
    "order_cancelled_by_client": "Bu sargydy siz ýatyrdyňyz.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Sargyt kafe tarapyndan ýatyryldy.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Kafe sargydy wagtynda ýerine ýetirmändigi sebäpli ol awtomatiki usulda ýatyryldy.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Sargyt almak ýatlatmasy – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Sargydyňyz alynmagyna garaşýar",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Sargydyňyzyň sagat {time}-da (takmynan 15 minutdan) almaga taýýardygyny ýatladýarys.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Şu gün sagat {time}-da almak – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Bronlama tassyklandy – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Bronlama tassyklandy",  # EN: Reservation confirmed
    "res_confirmed_badge": "Tassyklandy",  # EN: Confirmed
    "res_confirmed_preheader": "Stoluňyz garaşýar: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Stol bronlamaňyz derrew tassyklandy. Tiz wagtda görüşeris!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafe bronlamaňyzy tassyklady. Tiz wagtda görüşeris!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Bronlamany hasabyňyzdan başlama wagtyndan 30 minut öň ýatyryp bilersiňiz.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Bronlama iberildi – tassyklaýşa garaşylýar – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Bronlama haýyşy iberildi",  # EN: Reservation request sent
    "res_pending_body": "Bronlama haýyşyňyz kafä iberildi. Kafe karar kabul edenden soň size e-poçta arkaly habar bereris.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Sene: {when}",  # EN: Date: {when}
    "res_declined_subject": "Bronlama ret edildi – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Bronlamaňyz ret edildi",  # EN: Your reservation was declined
    "res_declined_body": "Gynansak-da, kafe bu wagt üçin bronlamaňyzy kabul edip bilmedi. Haýyş, başga wagt saýlaň.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Ret edildi",  # EN: Declined
    "res_declined_preheader": "Kafe bu wagt üçin bronlamany kabul edip bilmedi.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Bronlama ýatyryldy – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Bronlamaňyz ýatyryldy",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Ýatyryldy",  # EN: Cancelled
    "res_cancelled_by_client": "Bu bronlamany siz ýatyrdyňyz.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Bronlama kafe tarapyndan ýatyryldy.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Bronlamanyň möhleti gutardy — kafe senä çenli jogap bermedi.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Bronlama ýatlatmasy – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Bronlamaňyz ýakynlaşýar",  # EN: Your reservation is coming up
    "res_reminder_body": "Şu gün sagat {time}-da stol bronlamaňyz barada ýatlatma — ol tiz başlar.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Şu gün sagat {time}-da bronlama – {cafe}",  # EN: Reservation today at {time} – {cafe}
}