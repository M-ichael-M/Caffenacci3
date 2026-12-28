"""Maile — Somali (Soomaali). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Haye!",  # EN: Hi!
    "signoff": "Mahadsanid,\nKooxda Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Wadarta",  # EN: Total
    "auto": "Fariintan si otomaatig ah ayaa loo soo diray — fadlan ha ka jawaabin.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafateeriyooyin, liisaska cuntada iyo boos-qabsasho hal meel ah",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} saacadda {time}",  # EN: {date} at {time}
    "footer_local_time": "Waqtiyada waxaa lagu muujiyay waqtiga maxalliga ah ee kafateeriyada.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Eeg kafateeriyada",  # EN: View the café
    "label_cafe": "Kafateeriyo",  # EN: Café
    "label_address": "Cinwaan",  # EN: Address
    "label_pickup": "Soo qaadis",  # EN: Pickup
    "label_term": "Taariikhda iyo waqtiga",  # EN: Date and time
    "label_guests": "Martida",  # EN: Guests
    "label_table": "Miiska",  # EN: Table
    "label_comment": "Faalladaada",  # EN: Your comment
    "label_status": "Xaaladda",  # EN: Status
    "status_awaiting": "Sugaya xaqiijin",  # EN: Awaiting confirmation
    "badge_reminder": "Xusuusin",  # EN: Reminder
    "table_standard": "Miis caadi ah",  # EN: Standard table
    "table_communal": "Miis wadajir ah",  # EN: Communal table
    "table_special": "Miis gaar ah",  # EN: Special table
    "table_default": "Miis",  # EN: Table
    "table_desc": "{type}, {seats} kursi",  # EN: {type}, {seats} seats
    "owner_note": "Fariin ka timid kafateeriyada: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Dalabka waa la helay – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Dalabkaagu wuxuu sugayaa in la diyaariyo",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Mahadsanid! Dalabkaagii waa la gudbiyay wuxuuna sugayaa in ay diyaariso kafateeriyadu. Lacag bixinta waxaa lagu sameeyaa goobta, marka la soo qaadayo.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Waxaad ku baajin kartaa dalabka akoonkaaga ilaa 30 daqiiqo ka hor waqtiga soo qaadista.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Sugaya diyaarin",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Soo qaadis {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Dalabkii waa la dhammaystiray – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Ku raaxayso!",  # EN: Enjoy!
    "order_completed_body": "Dalabkaagii waa la dhammaystiray. Mahadsanid, dib ayaan u kulmi doonnaa!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Dalabkan waxaan si otomaatig ah ugu darnay {points} dhibcood barnaamijka daacadnimada ee kafateeriyada.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "La dhammaystiray",  # EN: Completed
    "order_completed_preheader": "Dalabkaagii waa la dhammaystiray. Mahadsanid!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Dalabkii waa la baajiyay – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Dalabkaagii waa la baajiyay",  # EN: Your order has been cancelled
    "order_cancelled_badge": "La baajiyay",  # EN: Cancelled
    "order_cancelled_by_client": "Adiga ayaa baajiyay dalabkan.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Dalabka waxaa baajiyay kafateeriyada.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Dalabka si otomaatig ah ayaa loo baajiyay sababtoo ah kafateeriyadu kuma aysan dhammaystirin waqtigii loogu talagalay.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Xusuusin soo qaadista dalabka – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Dalabkaagu wuxuu sugayaa soo qaadis",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Xusuusin ah in dalabkaagu diyaar u yahay in la soo qaado saacadda {time} (qiyaastii 15 daqiiqo gudahood).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Soo qaadis maanta saacadda {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Boos-qabsashada waa la xaqiijiyay – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Boos-qabsashada waa la xaqiijiyay",  # EN: Reservation confirmed
    "res_confirmed_badge": "La xaqiijiyay",  # EN: Confirmed
    "res_confirmed_preheader": "Miiskaagu wuu ku sugayaa: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Boos-qabsashadaada miiska isla markiiba waa la xaqiijiyay. Dhawaan ayaan is arki doonnaa!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafateeriyadu way xaqiijisay boos-qabsashadaada. Dhawaan ayaan is arki doonnaa!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Waxaad ku baajin kartaa boos-qabsashada akoonkaaga ilaa 30 daqiiqo ka hor waqtiga bilowga.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Boos-qabsashada waa la diray – sugaysa xaqiijin – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Codsiga boos-qabsashada waa la diray",  # EN: Reservation request sent
    "res_pending_body": "Codsigaaga boos-qabsashada waxaa loo diray kafateeriyada. Waxaan kuugu soo sheegi doonnaa iimayl marka kafateeriyadu go'aan gaarto.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Taariikhda: {when}",  # EN: Date: {when}
    "res_declined_subject": "Boos-qabsashada waa la diiday – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Boos-qabsashadaada waa la diiday",  # EN: Your reservation was declined
    "res_declined_body": "Nasiib darro kafateeriyadu ma aysan aqbali karin boos-qabsashadaada waqtigan. Fadlan dooro waqti kale.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "La diiday",  # EN: Declined
    "res_declined_preheader": "Kafateeriyadu ma aysan aqbali karin boos-qabsashada waqtigan.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Boos-qabsashada waa la baajiyay – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Boos-qabsashadaada waa la baajiyay",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "La baajiyay",  # EN: Cancelled
    "res_cancelled_by_client": "Adiga ayaa baajiyay boos-qabsashadan.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Boos-qabsashada waxaa baajiyay kafateeriyada.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Boos-qabsashadii way dhacday — kafateeriyadu kama aysan jawaabin ka hor taariikhda.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Xusuusin boos-qabsasho – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Boos-qabsashadaada way soo dhowdahay",  # EN: Your reservation is coming up
    "res_reminder_body": "Xusuusin ku saabsan boos-qabsashadaada miiska maanta saacadda {time} — dhawaan ayay bilaabanaysaa.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Boos-qabsasho maanta saacadda {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}