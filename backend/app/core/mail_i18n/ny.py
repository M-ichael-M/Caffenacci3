"""Maile — Chichewa (ChiCheŵa / Nyanja). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Moni!",  # EN: Hi!
    "signoff": "Zikomo kwambiri,\nGulu la Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Onse pamodzi",  # EN: Total
    "auto": "Uthengawu watumizidwa zokha — chonde musayankhe.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Makafeyi, menyu ndi malo osungitsidwa pamalo amodzi",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} pa {time}",  # EN: {date} at {time}
    "footer_local_time": "Nthawi ikuwonetsedwa malinga ndi nthawi ya m'kafeyi.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Onani kafeyi",  # EN: View the café
    "label_cafe": "Kafeyi",  # EN: Café
    "label_address": "Adilesi",  # EN: Address
    "label_pickup": "Kutenga",  # EN: Pickup
    "label_term": "Tsiku ndi nthawi",  # EN: Date and time
    "label_guests": "Alendo",  # EN: Guests
    "label_table": "Tebulo",  # EN: Table
    "label_comment": "Ndemanga yanu",  # EN: Your comment
    "label_status": "Mkhalidwe",  # EN: Status
    "status_awaiting": "Kudikira chitsimikizo",  # EN: Awaiting confirmation
    "badge_reminder": "Chikumbutso",  # EN: Reminder
    "table_standard": "Tebulo wamba",  # EN: Standard table
    "table_communal": "Tebulo la anthu onse",  # EN: Communal table
    "table_special": "Tebulo lapadera",  # EN: Special table
    "table_default": "Tebulo",  # EN: Table
    "table_desc": "{type}, mipando {seats}",  # EN: {type}, {seats} seats
    "owner_note": "Uthenga wochokera ku kafeyi: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Oda yalandiridwa – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Oda yanu ikudikira kukonzedwa",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Zikomo! Oda yanu yalowetsedwa ndipo ikudikira kukonzedwa ndi kafeyi. Malipiro amaperekedwa pomwepo mukamadzatenga.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Mutha kuletsa oda yanu mu akaunti yanu mpaka mphindi 30 nthawi yotengera isanakwane.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Kudikira kukonzedwa",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Kutenga {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Oda yakonzedwa – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Sankhulani bwino!",  # EN: Enjoy!
    "order_completed_body": "Oda yanu yatha kukonzedwa. Zikomo ndipo tidzaonananso!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Pa oda iyi tikuwonjezerani mapointi {points} mu pulogalamu ya kukhulupirika ya kafeyi.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Yatha",  # EN: Completed
    "order_completed_preheader": "Oda yanu yatha kukonzedwa. Zikomo!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Oda yaletsedwa – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Oda yanu yaletsedwa",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Yaletsedwa",  # EN: Cancelled
    "order_cancelled_by_client": "Munaletsa oda iyi.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Oda yaletsedwa ndi kafeyi.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Oda yaletsedwa zokha chifukwa kafeyi sanayimalize pa nthawi yake.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Chikumbutso chotenga oda – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Oda yanu ikukudikirirani kuti mutenge",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Chikumbutso chakuti oda yanu yakonzeka kutengedwa pa {time} (pafupifupi mphindi 15 kuchokera pano).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Kutenga lero pa {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Kusungitsa malo kwatsimikiziridwa – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Kusungitsa malo kwatsimikiziridwa",  # EN: Reservation confirmed
    "res_confirmed_badge": "Kwatsimikiziridwa",  # EN: Confirmed
    "res_confirmed_preheader": "Tebulo lanu likukudikirirani: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Kusungitsa kwanu tebulo kwatsimikiziridwa nthawi yomweyo. Tidzaonana posachedwa!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafeyi yatsimikizira kusungitsa kwanu malo. Tidzaonana posachedwa!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Mutha kuletsa kusungitsa malo mu akaunti yanu mpaka mphindi 30 nthawi yoyambira isanakwane.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Kusungitsa malo kwatumizidwa – kudikira chitsimikizo – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Pempho losungitsa malo latumizidwa",  # EN: Reservation request sent
    "res_pending_body": "Pempho lanu losungitsa malo latumizidwa ku kafeyi. Tidzakudziwitsani kudzera pa imelo kafeyi ikadzapanga chigamulo.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Tsiku: {when}",  # EN: Date: {when}
    "res_declined_subject": "Kusungitsa malo kwakanidwa – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Kusungitsa kwanu malo kwakanidwa",  # EN: Your reservation was declined
    "res_declined_body": "Mwatsoka, kafeyi sinathe kulandira kusungitsa kwanu malo pa nthawi iyi. Chonde sankhani nthawi ina.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Kwakanidwa",  # EN: Declined
    "res_declined_preheader": "Kafeyi sinathe kulandira kusungitsa malo pa nthawi iyi.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Kusungitsa malo kwaletsedwa – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Kusungitsa kwanu malo kwaletsedwa",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Kwaletsedwa",  # EN: Cancelled
    "res_cancelled_by_client": "Munaletsa kusungitsa malo uku.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Kusungitsa malo kwaletsedwa ndi kafeyi.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Kusungitsa malo kwatha ntchito — kafeyi sanayankhe tsikulo lisanafike.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Chikumbutso chosungitsa malo – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Nthawi yanu yosungitsa malo yayandikira",  # EN: Your reservation is coming up
    "res_reminder_body": "Chikumbutso cha kusungitsa kwanu tebulo lero pa {time} — kuyamba kwake kuli pafupi.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Kusungitsa malo lero pa {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}