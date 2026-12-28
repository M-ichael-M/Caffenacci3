"""Maile — Samoan (Gagana Sāmoa). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Tālofa!",  # EN: Hi!
    "signoff": "Ma le faʻaaloalo,\nLe ʻau a le Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Aofaʻi",  # EN: Total
    "auto": "O lenei feʻau na lafoina otometi — faʻamolemole ʻaua neʻi tali i ai.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Fale kofe, lisi o meaʻai ma faʻatonuga i le nofoaga e tasi",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} i le {time}",  # EN: {date} at {time}
    "footer_local_time": "O taimi o loʻo faʻaalia i le taimi faʻalotoifale o le fale kofe.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Vaʻai i le fale kofe",  # EN: View the café
    "label_cafe": "Fale kofe",  # EN: Café
    "label_address": "Tuātusi",  # EN: Address
    "label_pickup": "Piki",  # EN: Pickup
    "label_term": "Aso ma le taimi",  # EN: Date and time
    "label_guests": "Mālō",  # EN: Guests
    "label_table": "Laulau",  # EN: Table
    "label_comment": "Lau faʻamatalaga",  # EN: Your comment
    "label_status": "Tulaga",  # EN: Status
    "status_awaiting": "O loʻo faʻatali le faʻamaoniga",  # EN: Awaiting confirmation
    "badge_reminder": "Faʻamanatu",  # EN: Reminder
    "table_standard": "Laulau masani",  # EN: Standard table
    "table_communal": "Laulau faʻatasi",  # EN: Communal table
    "table_special": "Laulau faʻapitoa",  # EN: Special table
    "table_default": "Laulau",  # EN: Table
    "table_desc": "{type}, {seats} nofoa",  # EN: {type}, {seats} seats
    "owner_note": "Feʻau mai le fale kofe: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Ua maua le oka – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "O loʻo faʻatali lau oka e saunia",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Faʻafetai! Ua tuʻuina atu lau oka ma o loʻo faʻatali e saunia e le fale kofe. E totogi i le nofoaga lava lea pe a piki.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "E mafai ona e faʻaleaogāina le oka i lau teugātupe e oʻo atu i le 30 minute aʻo leʻi oʻo i le taimi e piki ai.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "O loʻo faʻatali",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Piki {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Ua maeʻa le oka – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Ia manuia!",  # EN: Enjoy!
    "order_completed_body": "Ua maeʻa lau oka. Faʻafetai ma toe feiloaʻi!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Mo lenei oka, ua matou faʻaopoopo otometi {points} ʻai i le polokalame faʻamaoni a le fale kofe.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Ua maeʻa",  # EN: Completed
    "order_completed_preheader": "Ua maeʻa lau oka. Faʻafetai!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Ua faʻaleaogāina le oka – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Ua faʻaleaogāina lau oka",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Ua faʻaleaogāina",  # EN: Cancelled
    "order_cancelled_by_client": "Na e faʻaleaogāina lenei oka.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Na faʻaleaogāina le oka e le fale kofe.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Na faʻaleaogāina otometi le oka ona e leʻi faʻamaeʻaina e le fale kofe i le taimi tonu.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Faʻamanatu e piki le oka – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "O loʻo faʻatali lau oka e piki",  # EN: Your order is waiting for pickup
    "order_reminder_body": "O se faʻamanatu ua sauni lau oka e piki i le {time} (pe ā ma le 15 minute).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Piki i le asō i le {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Ua faʻamaonia le faʻatonuga – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Ua faʻamaonia le faʻatonuga",  # EN: Reservation confirmed
    "res_confirmed_badge": "Ua faʻamaonia",  # EN: Confirmed
    "res_confirmed_preheader": "O loʻo faʻatali lau laulau: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Na faʻamaonia vave lava lau faʻatonuga o le laulau. Toe feiloaʻi lata mai!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Ua faʻamaonia e le fale kofe lau faʻatonuga. Toe feiloaʻi lata mai!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "E mafai ona e faʻaleaogāina le faʻatonuga i lau teugātupe e oʻo atu i le 30 minute aʻo leʻi amataina.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Ua lafo le faʻatonuga – o loʻo faʻatali le faʻamaoniga – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Ua lafo le talosaga mo le faʻatonuga",  # EN: Reservation request sent
    "res_pending_body": "Ua lafo atu lau talosaga mo le faʻatonuga i le fale kofe. Matou te faʻailoa atu ia te oe i le imeli pe a faia se faʻaiʻuga a le fale kofe.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Aso: {when}",  # EN: Date: {when}
    "res_declined_subject": "Ua teʻena le faʻatonuga – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Ua teʻena lau faʻatonuga",  # EN: Your reservation was declined
    "res_declined_body": "Ae pagā lea, e leʻi mafai e le fale kofe ona talia lau faʻatonuga mo lenei taimi. Faʻamolemole filifili se isi taimi.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Ua teʻena",  # EN: Declined
    "res_declined_preheader": "E leʻi mafai e le fale kofe ona talia le faʻatonuga mo lenei taimi.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Ua faʻaleaogāina le faʻatonuga – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Ua faʻaleaogāina lau faʻatonuga",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Ua faʻaleaogāina",  # EN: Cancelled
    "res_cancelled_by_client": "Na e faʻaleaogāina lenei faʻatonuga.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Na faʻaleaogāina le faʻatonuga e le fale kofe.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Ua maeʻa le taimi o le faʻatonuga — e leʻi tali mai le fale kofe aʻo leʻi oʻo i le aso.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Faʻamanatu o le faʻatonuga – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ua latalata mai lau faʻatonuga",  # EN: Your reservation is coming up
    "res_reminder_body": "O se faʻamanatu e uiga i lau faʻatonuga o le laulau i le asō i le {time} — ua lata ona amata.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Faʻatonuga i le asō i le {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}