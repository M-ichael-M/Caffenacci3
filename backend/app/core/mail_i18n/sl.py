"""Maile — Slovenian (Slovenščina). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Pozdravljeni!",  # EN: Hi!
    "signoff": "Lep pozdrav,\nEkipa Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Skupaj",  # EN: Total
    "auto": "To sporočilo je bilo poslano samodejno — prosimo, ne odgovarjajte nanj.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kavarne, meniji in rezervacije na enem mestu",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}. {m}. {y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} ob {time}",  # EN: {date} at {time}
    "footer_local_time": "Časi so prikazani po lokalnem času kavarne.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Ogled kavarne",  # EN: View the café
    "label_cafe": "Kavarna",  # EN: Café
    "label_address": "Naslov",  # EN: Address
    "label_pickup": "Prevzem",  # EN: Pickup
    "label_term": "Datum in čas",  # EN: Date and time
    "label_guests": "Gostje",  # EN: Guests
    "label_table": "Miza",  # EN: Table
    "label_comment": "Vaš komentar",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Čaka na potrditev",  # EN: Awaiting confirmation
    "badge_reminder": "Opomnik",  # EN: Reminder
    "table_standard": "Standardna miza",  # EN: Standard table
    "table_communal": "Skupna miza",  # EN: Communal table
    "table_special": "Posebna miza",  # EN: Special table
    "table_default": "Miza",  # EN: Table
    "table_desc": "{type}, {seats} sedežev",  # EN: {type}, {seats} seats
    "owner_note": "Sporočilo kavarne: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Naročilo prejeto – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Vaše naročilo čaka na izpolnitev",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Hvala! Vaše naročilo je bilo oddano in čaka na pripravo v kavarni. Plačilo se izvede na kraju samem ob prevzemu.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Naročilo lahko prekličete v svojem računu do 30 minut pred časom prevzema.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Čaka na izpolnitev",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Prevzem {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Naročilo zaključeno – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Dober tek!",  # EN: Enjoy!
    "order_completed_body": "Vaše naročilo je bilo zaključeno. Hvala in se vidimo znova!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Za to naročilo smo samodejno dodali {points} točk v program zvestobe kavarne.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Zaključeno",  # EN: Completed
    "order_completed_preheader": "Vaše naročilo je bilo zaključeno. Hvala!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Naročilo preklicano – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Vaše naročilo je bilo preklicano",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Preklicano",  # EN: Cancelled
    "order_cancelled_by_client": "To naročilo ste preklicali.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Naročilo je preklicala kavarna.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Naročilo je bilo samodejno preklicano, ker ga kavarna ni zaključila pravočasno.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Opomnik za prevzem naročila – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Vaše naročilo čaka na prevzem",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Opomnik, da bo vaše naročilo pripravljeno za prevzem ob {time} (približno čez 15 minut).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Prevzem danes ob {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Rezervacija potrjena – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Rezervacija potrjena",  # EN: Reservation confirmed
    "res_confirmed_badge": "Potrjeno",  # EN: Confirmed
    "res_confirmed_preheader": "Vaša miza vas čaka: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Vaša rezervacija mize je bila takoj potrjena. Se vidimo kmalu!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kavarna je potrdila vašo rezervacijo. Se vidimo kmalu!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Rezervacijo lahko prekličete v svojem računu do 30 minut pred začetkom.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Rezervacija poslana – čaka na potrditev – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Zahteva za rezervacijo poslana",  # EN: Reservation request sent
    "res_pending_body": "Vaša zahteva za rezervacijo je bila poslana kavarni. O odločitvi kavarne vas bomo obvestili po e-pošti.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Datum: {when}",  # EN: Date: {when}
    "res_declined_subject": "Rezervacija zavrnjena – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Vaša rezervacija je bila zavrnjena",  # EN: Your reservation was declined
    "res_declined_body": "Na žalost kavarna ni mogla sprejeti vaše rezervacije za ta termin. Prosimo, izberite drug čas.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Zavrnjeno",  # EN: Declined
    "res_declined_preheader": "Kavarna ni mogla sprejeti rezervacije za ta termin.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Rezervacija preklicana – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Vaša rezervacija je bila preklicana",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Preklicano",  # EN: Cancelled
    "res_cancelled_by_client": "To rezervacijo ste preklicali.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Rezervacijo je preklicala kavarna.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Rezervacija je potekla — kavarna ni odgovorila pred datumom.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Opomnik za rezervacijo – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Vaša rezervacija se približuje",  # EN: Your reservation is coming up
    "res_reminder_body": "Opomnik o vaši rezervaciji mize danes ob {time} — kmalu se začne.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Rezervacija danes ob {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}