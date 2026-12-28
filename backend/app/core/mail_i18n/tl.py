"""Maile — Tagalog (Tagalog). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Kumusta!",  # EN: Hi!
    "signoff": "Sumasainyo,\nAng koponan ng Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Kabuuan",  # EN: Total
    "auto": "Awtomatikong ipinadala ang mensaheng ito — mangyaring huwag itong sagutin.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Mga café, menu, at reserbasyon sa iisang lugar",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} nang {time}",  # EN: {date} at {time}
    "footer_local_time": "Ipinapakita ang mga oras sa lokal na oras ng café.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Tingnan ang café",  # EN: View the café
    "label_cafe": "Café",  # EN: Café
    "label_address": "Address",  # EN: Address
    "label_pickup": "Pagkuha",  # EN: Pickup
    "label_term": "Petsa at oras",  # EN: Date and time
    "label_guests": "Mga bisita",  # EN: Guests
    "label_table": "Mesa",  # EN: Table
    "label_comment": "Ang iyong komento",  # EN: Your comment
    "label_status": "Katayuan",  # EN: Status
    "status_awaiting": "Naghihintay ng kumpirmasyon",  # EN: Awaiting confirmation
    "badge_reminder": "Paalala",  # EN: Reminder
    "table_standard": "Karaniwang mesa",  # EN: Standard table
    "table_communal": "Pangkalahatang mesa",  # EN: Communal table
    "table_special": "Espesyal na mesa",  # EN: Special table
    "table_default": "Mesa",  # EN: Table
    "table_desc": "{type}, {seats} upuan",  # EN: {type}, {seats} seats
    "owner_note": "Mensahe mula sa café: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Natanggap ang order – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Naghihintay na maisakatuparan ang iyong order",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Salamat! Nailagay na ang iyong order at naghihintay na maihanda ng café. Ang bayad ay gagawin sa lugar, sa pagkuha.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Maaari mong kanselahin ang order sa iyong account hanggang 30 minuto bago ang oras ng pagkuha.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Naghihintay ng paghahanda",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Pagkuha {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Nakumpleto ang order – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Masiyahan!",  # EN: Enjoy!
    "order_completed_body": "Nakumpleto na ang iyong order. Salamat at magkita tayong muli!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Para sa order na ito, awtomatiko kaming nagdagdag ng {points} pts sa loyalty programme ng café.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Nakumpleto",  # EN: Completed
    "order_completed_preheader": "Nakumpleto na ang iyong order. Salamat!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Nakansela ang order – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Nakansela ang iyong order",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Nakansela",  # EN: Cancelled
    "order_cancelled_by_client": "Kinansela mo ang order na ito.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Kinansela ng café ang order.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Awtomatikong nakansela ang order dahil hindi ito nakumpleto ng café sa takdang oras.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Paalala sa pagkuha ng order – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Naghihintay na makuha ang iyong order",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Isang paalala na handa na ang iyong order para sa pagkuha sa {time} (sa loob ng humigit-kumulang 15 minuto).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Pagkuha ngayon nang {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Nakumpirma ang reserbasyon – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Nakumpirma ang reserbasyon",  # EN: Reservation confirmed
    "res_confirmed_badge": "Nakumpirma",  # EN: Confirmed
    "res_confirmed_preheader": "Naghihintay ang iyong mesa: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Agad na nakumpirma ang iyong reserbasyon ng mesa. Magkita tayo soon!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kinumpirma na ng café ang iyong reserbasyon. Magkita tayo soon!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Maaari mong kanselahin ang reserbasyon sa iyong account hanggang 30 minuto bago ang oras ng pagsisimula.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Naipadala ang reserbasyon – naghihintay ng kumpirmasyon – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Naipadala ang kahilingan sa reserbasyon",  # EN: Reservation request sent
    "res_pending_body": "Naipadala na sa café ang iyong kahilingan sa reserbasyon. Ipapaalam namin sa iyo sa pamamagitan ng email kapag nakapagdesisyon na ang café.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Petsa: {when}",  # EN: Date: {when}
    "res_declined_subject": "Tinanggihan ang reserbasyon – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Tinanggihan ang iyong reserbasyon",  # EN: Your reservation was declined
    "res_declined_body": "Sa kasamaang palad, hindi matanggap ng café ang iyong reserbasyon para sa oras na ito. Mangyaring pumili ng ibang oras.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Tinanggihan",  # EN: Declined
    "res_declined_preheader": "Hindi matanggap ng café ang reserbasyon para sa oras na ito.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Nakansela ang reserbasyon – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Nakansela ang iyong reserbasyon",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Nakansela",  # EN: Cancelled
    "res_cancelled_by_client": "Kinansela mo ang reserbasyong ito.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Kinansela ng café ang reserbasyon.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Nag-expire ang reserbasyon — hindi sumagot ang café bago ang petsa.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Paalala sa reserbasyon – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Nalalapit na ang iyong reserbasyon",  # EN: Your reservation is coming up
    "res_reminder_body": "Isang paalala tungkol sa iyong reserbasyon ng mesa ngayon nang {time} — malapit na itong magsimula.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Reserbasyon ngayon nang {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}