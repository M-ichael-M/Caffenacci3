"""Maile — Hungarian (Magyar). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Szia!",  # EN: Hi!
    "signoff": "Üdvözlettel,\nA Caffenacci csapata",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Összesen",  # EN: Total
    "auto": "Ez az üzenet automatikusan lett elküldve — kérjük, ne válaszolj rá.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kávézók, étlapok és asztalfoglalások egy helyen",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}. {m}. {d}.",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} {time}-kor",  # EN: {date} at {time}
    "footer_local_time": "Az időpontok a kávézó helyi ideje szerint jelennek meg.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Kávézó megtekintése",  # EN: View the café
    "label_cafe": "Kávézó",  # EN: Café
    "label_address": "Cím",  # EN: Address
    "label_pickup": "Átvétel",  # EN: Pickup
    "label_term": "Dátum és időpont",  # EN: Date and time
    "label_guests": "Vendégek",  # EN: Guests
    "label_table": "Asztal",  # EN: Table
    "label_comment": "Megjegyzésed",  # EN: Your comment
    "label_status": "Állapot",  # EN: Status
    "status_awaiting": "Megerősítésre vár",  # EN: Awaiting confirmation
    "badge_reminder": "Emlékeztető",  # EN: Reminder
    "table_standard": "Normál asztal",  # EN: Standard table
    "table_communal": "Közösségi asztal",  # EN: Communal table
    "table_special": "Különleges asztal",  # EN: Special table
    "table_default": "Asztal",  # EN: Table
    "table_desc": "{type}, {seats} férőhely",  # EN: {type}, {seats} seats
    "owner_note": "Üzenet a kávézótól: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Rendelés megérkezett – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "A rendelésed teljesítésre vár",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Köszönjük! A rendelésedet rögzítettük, és arra vár, hogy a kávézó elkészítse. A fizetés a helyszínen, átvételkor történik.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "A rendelést a fiókodban az átvételi időpont előtt legfeljebb 30 perccel mondhatod le.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Teljesítésre vár",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Átvétel: {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Rendelés teljesítve – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Jó étvágyat!",  # EN: Enjoy!
    "order_completed_body": "A rendelésed teljesítve lett. Köszönjük, és várunk vissza máskor is!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Ehhez a rendeléshez automatikusan jóváírtunk {points} pontot a kávézó hűségprogramjában.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Teljesítve",  # EN: Completed
    "order_completed_preheader": "A rendelésed teljesítve lett. Köszönjük!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Rendelés lemondva – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "A rendelésedet lemondták",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Lemondva",  # EN: Cancelled
    "order_cancelled_by_client": "Lemondtad ezt a rendelést.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "A rendelést a kávézó lemondta.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "A rendelés automatikusan törölve lett, mert a kávézó nem teljesítette időben.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Rendelésátvételi emlékeztető – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "A rendelésed átvételre vár",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Emlékeztető: a rendelésed {time}-kor átvehető (kb. 15 perc múlva).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Átvétel ma {time}-kor – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Asztalfoglalás megerősítve – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Asztalfoglalás megerősítve",  # EN: Reservation confirmed
    "res_confirmed_badge": "Megerősítve",  # EN: Confirmed
    "res_confirmed_preheader": "Az asztalod vár rád: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Az asztalfoglalásodat azonnal megerősítettük. Hamarosan találkozunk!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "A kávézó megerősítette az asztalfoglalásodat. Hamarosan találkozunk!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "A foglalást a fiókodban a kezdési időpont előtt legfeljebb 30 perccel mondhatod le.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Foglalási kérés elküldve – megerősítésre vár – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Foglalási kérés elküldve",  # EN: Reservation request sent
    "res_pending_body": "Az asztalfoglalási kérésedet elküldtük a kávézónak. E-mailben értesítünk, amint a kávézó döntést hozott.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Dátum: {when}",  # EN: Date: {when}
    "res_declined_subject": "Foglalás elutasítva – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "A foglalásodat elutasították",  # EN: Your reservation was declined
    "res_declined_body": "Sajnos a kávézó nem tudta elfogadni a foglalásodat erre az időpontra. Kérjük, válassz másik időpontot.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Elutasítva",  # EN: Declined
    "res_declined_preheader": "A kávézó nem tudta elfogadni a foglalást erre az időpontra.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Foglalás lemondva – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "A foglalásodat lemondták",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Lemondva",  # EN: Cancelled
    "res_cancelled_by_client": "Lemondtad ezt a foglalást.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "A foglalást a kávézó lemondta.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "A foglalás lejárt — a kávézó nem válaszolt az időpont előtt.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Foglalási emlékeztető – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Közeleg a foglalásod",  # EN: Your reservation is coming up
    "res_reminder_body": "Emlékeztető a mai, {time}-kor kezdődő asztalfoglalásodról — hamarosan kezdődik.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Foglalás ma {time}-kor – {cafe}",  # EN: Reservation today at {time} – {cafe}
}