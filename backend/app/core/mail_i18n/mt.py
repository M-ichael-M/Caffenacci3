"""Maile — Maltese (Malti). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Bongu!",  # EN: Hi!
    "signoff": "Dejjem tiegħek,\nIt-tim ta' Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Total",  # EN: Total
    "auto": "Dan il-messaġġ intbagħat awtomatikament — jekk jogħġbok twieġebx għalih.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafetteriji, menus u riservazzjonijiet f'post wieħed",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} fi {time}",  # EN: {date} at {time}
    "footer_local_time": "Il-ħinijiet jintwerew skont il-ħin lokali tal-kafetterija.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Ara l-kafetterija",  # EN: View the café
    "label_cafe": "Kafetterija",  # EN: Café
    "label_address": "Indirizz",  # EN: Address
    "label_pickup": "Ġbir",  # EN: Pickup
    "label_term": "Data u ħin",  # EN: Date and time
    "label_guests": "Mistednin",  # EN: Guests
    "label_table": "Mejda",  # EN: Table
    "label_comment": "Il-kumment tiegħek",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Tistenna konferma",  # EN: Awaiting confirmation
    "badge_reminder": "Tfakkira",  # EN: Reminder
    "table_standard": "Mejda standard",  # EN: Standard table
    "table_communal": "Mejda komuni",  # EN: Communal table
    "table_special": "Mejda speċjali",  # EN: Special table
    "table_default": "Mejda",  # EN: Table
    "table_desc": "{type}, {seats} siġġijiet",  # EN: {type}, {seats} seats
    "owner_note": "Messaġġ mill-kafetterija: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Ordnijiet riċevuta – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "L-ordni tiegħek qed tistenna li tiġi ppreparata",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Grazzi! L-ordni tiegħek tpoġġiet u qed tistenna li tiġi ppreparata mill-kafetterija. Il-ħlas isir fuq il-post, meta tiġborha.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Tista' tikkanċella l-ordni fil-kont tiegħek sa 30 minuta qabel il-ħin tal-ġbir.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Tistenna preparazzjoni",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Ġbir {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Ordni lesta – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Ħu pjaċir!",  # EN: Enjoy!
    "order_completed_body": "L-ordni tiegħek tlestiet. Grazzi u narawk terġa'!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Għal din l-ordni żidna awtomatikament {points} punti mal-programm ta' lealtà tal-kafetterija.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Lesta",  # EN: Completed
    "order_completed_preheader": "L-ordni tiegħek tlestiet. Grazzi!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Ordni kkanċellata – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "L-ordni tiegħek ġiet ikkanċellata",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Ikkanċellata",  # EN: Cancelled
    "order_cancelled_by_client": "Inti kkanċellajt din l-ordni.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "L-ordni ġiet ikkanċellata mill-kafetterija.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "L-ordni ġiet ikkanċellata awtomatikament għax il-kafetterija ma lestietx fil-ħin.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Tfakkira għall-ġbir tal-ordni – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "L-ordni tiegħek qed tistenna għall-ġbir",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Tfakkira li l-ordni tiegħek hija lesta għall-ġbir fi {time} (f'madwar 15-il minuta).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Ġbir illum fi {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Riservazzjoni kkonfermata – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Riservazzjoni kkonfermata",  # EN: Reservation confirmed
    "res_confirmed_badge": "Ikkonfermata",  # EN: Confirmed
    "res_confirmed_preheader": "Il-mejda tiegħek qed tistenna: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Ir-riservazzjoni tal-mejda tiegħek ġiet ikkonfermata minnufih. Narawk dalwaqt!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Il-kafetterija kkonfermat ir-riservazzjoni tiegħek. Narawk dalwaqt!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Tista' tikkanċella r-riservazzjoni fil-kont tiegħek sa 30 minuta qabel il-ħin tal-bidu.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Riservazzjoni mibgħuta – tistenna konferma – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Talba għal riservazzjoni mibgħuta",  # EN: Reservation request sent
    "res_pending_body": "It-talba tiegħek għal riservazzjoni ntbagħtet lill-kafetterija. Navżawk bl-email ladarba l-kafetterija tieħu deċiżjoni.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Data: {when}",  # EN: Date: {when}
    "res_declined_subject": "Riservazzjoni rrifjutata – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Ir-riservazzjoni tiegħek ġiet irrifjutata",  # EN: Your reservation was declined
    "res_declined_body": "Sfortunatament il-kafetterija ma setgħetx taċċetta r-riservazzjoni tiegħek għal dan il-ħin. Jekk jogħġbok agħżel ħin ieħor.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Irrifjutata",  # EN: Declined
    "res_declined_preheader": "Il-kafetterija ma setgħetx taċċetta r-riservazzjoni għal dan il-ħin.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Riservazzjoni kkanċellata – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Ir-riservazzjoni tiegħek ġiet ikkanċellata",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Ikkanċellata",  # EN: Cancelled
    "res_cancelled_by_client": "Inti kkanċellajt din ir-riservazzjoni.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Ir-riservazzjoni ġiet ikkanċellata mill-kafetterija.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Ir-riservazzjoni skadiet — il-kafetterija ma wieġbitx qabel id-data.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Tfakkira ta' riservazzjoni – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ir-riservazzjoni tiegħek dalwaqt",  # EN: Your reservation is coming up
    "res_reminder_body": "Tfakkira dwar ir-riservazzjoni tal-mejda tiegħek illum fi {time} — dalwaqt tibda.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Riservazzjoni illum fi {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}