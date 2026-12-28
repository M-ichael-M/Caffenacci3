"""Maile — Xhosa (isiXhosa). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Molo!",  # EN: Hi!
    "signoff": "Ngokuzithoba,\nIqela le-Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Isiyonke",  # EN: Total
    "auto": "Lo myalezo uthunyelwe ngokuzenzekelayo — nceda ungawuphenduli.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Iikhefi, iimenyu kunye nokubhukisha kwindawo enye",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} ngo-{time}",  # EN: {date} at {time}
    "footer_local_time": "Amaxesha aboniswe ngexesha lasekuhlaleni lekhefi.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Jonga ikhefi",  # EN: View the café
    "label_cafe": "Ikhefi",  # EN: Café
    "label_address": "Idilesi",  # EN: Address
    "label_pickup": "Ukuthatha",  # EN: Pickup
    "label_term": "Umhla nexesha",  # EN: Date and time
    "label_guests": "Iindwendwe",  # EN: Guests
    "label_table": "Itafile",  # EN: Table
    "label_comment": "Isimvo sakho",  # EN: Your comment
    "label_status": "Imeko",  # EN: Status
    "status_awaiting": "Ilindele ukuqinisekiswa",  # EN: Awaiting confirmation
    "badge_reminder": "Isikhumbuzo",  # EN: Reminder
    "table_standard": "Itafile eqhelekileyo",  # EN: Standard table
    "table_communal": "Itafile eqhelekileyo yoluntu",  # EN: Communal table
    "table_special": "Itafile ekhethekileyo",  # EN: Special table
    "table_default": "Itafile",  # EN: Table
    "table_desc": "{type}, izihlalo ezi-{seats}",  # EN: {type}, {seats} seats
    "owner_note": "Umyalezo ovela kwikhefi: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "I-odolo ifunyenwe – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "I-odolo yakho ilindele ukulungiswa",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Enkosi! I-odolo yakho ifakiwe kwaye ilindele ukulungiswa yikhefi. Intlawulo yenziwa apho, xa uthatha i-odolo.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Unokuyirhoxisa i-odolo kwi-akhawunti yakho ukuya kuthi ga kwimizuzu engama-30 phambi kwexesha lokuyithatha.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Ilindele ukulungiswa",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Ukuthatha {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "I-odolo igqityiwe – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Konwabele!",  # EN: Enjoy!
    "order_completed_body": "I-odolo yakho igqityiwe. Enkosi kwaye sobonana kwakhona!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Kule odolo songeze ngokuzenzekelayo amanqaku angama-{points} kwinkqubo yokuthembeka yekhefi.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Igqityiwe",  # EN: Completed
    "order_completed_preheader": "I-odolo yakho igqityiwe. Enkosi!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "I-odolo irhoxisiwe – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "I-odolo yakho irhoxisiwe",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Irhoxisiwe",  # EN: Cancelled
    "order_cancelled_by_client": "Uyirhoxisile le odolo.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "I-odolo irhoxiswe yikhefi.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "I-odolo irhoxiswe ngokuzenzekelayo kuba ikhefi ayiyigqibanga ngexesha.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Isikhumbuzo sokuthatha i-odolo – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "I-odolo yakho ilindele ukuthathwa",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Isikhumbuzo sokuba i-odolo yakho ilungele ukuthathwa ngo-{time} (malunga nemizuzu eli-15).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Ukuthatha namhlanje ngo-{time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Ukubhukisha kuqinisekisiwe – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Ukubhukisha kuqinisekisiwe",  # EN: Reservation confirmed
    "res_confirmed_badge": "Kuqinisekisiwe",  # EN: Confirmed
    "res_confirmed_preheader": "Itafile yakho ilindile: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Ukubhukisha kwakho itafile kuqinisekiswe ngokukhawuleza. Sobonana kungekudala!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Ikhefi ikuqinisekisile ukubhukisha kwakho. Sobonana kungekudala!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Unokukurhoxisa ukubhukisha kwi-akhawunti yakho ukuya kuthi ga kwimizuzu engama-30 phambi kwexesha lokuqala.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Ukubhukisha kuthunyelwe – kulindele ukuqinisekiswa – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Isicelo sokubhukisha sithunyelwe",  # EN: Reservation request sent
    "res_pending_body": "Isicelo sakho sokubhukisha sithunyelwe kwikhefi. Siya kukwazisa nge-imeyile xa ikhefi ithatha isigqibo.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Umhla: {when}",  # EN: Date: {when}
    "res_declined_subject": "Ukubhukisha kwaliwe – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Ukubhukisha kwakho kwaliwe",  # EN: Your reservation was declined
    "res_declined_body": "Ngelishwa, ikhefi ayikwazanga ukwamkela ukubhukisha kwakho ngeli xesha. Nceda khetha elinye ixesha.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Kwaliwe",  # EN: Declined
    "res_declined_preheader": "Ikhefi ayikwazanga ukwamkela ukubhukisha ngeli xesha.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Ukubhukisha kurhoxisiwe – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Ukubhukisha kwakho kurhoxisiwe",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Kurhoxisiwe",  # EN: Cancelled
    "res_cancelled_by_client": "Ukurhoxisile oku kubhukisha.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Ukubhukisha kurhoxiswe yikhefi.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Ukubhukisha kuphelelwe lixesha — ikhefi ayizange iphendule phambi komhla.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Isikhumbuzo sokubhukisha – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ukubhukisha kwakho kuyasondela",  # EN: Your reservation is coming up
    "res_reminder_body": "Isikhumbuzo malunga nokubhukisha kwakho itafile namhlanje ngo-{time} — kuza kuqala kungekudala.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Ukubhukisha namhlanje ngo-{time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}