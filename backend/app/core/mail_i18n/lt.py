"""Maile — Lithuanian (Lietuvių kalba). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Sveiki!",  # EN: Hi!
    "signoff": "Pagarbiai,\nCaffenacci komanda",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Iš viso",  # EN: Total
    "auto": "Ši žinutė išsiųsta automatiškai — prašome į ją neatsakyti.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kavinės, meniu ir rezervacijos vienoje vietoje",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date}, {time}",  # EN: {date} at {time}
    "footer_local_time": "Laikas rodomas vietos kavinės laiku.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Peržiūrėti kavinę",  # EN: View the café
    "label_cafe": "Kavinė",  # EN: Café
    "label_address": "Adresas",  # EN: Address
    "label_pickup": "Atsiėmimas",  # EN: Pickup
    "label_term": "Data ir laikas",  # EN: Date and time
    "label_guests": "Svečiai",  # EN: Guests
    "label_table": "Staliukas",  # EN: Table
    "label_comment": "Jūsų komentaras",  # EN: Your comment
    "label_status": "Būsena",  # EN: Status
    "status_awaiting": "Laukiama patvirtinimo",  # EN: Awaiting confirmation
    "badge_reminder": "Priminimas",  # EN: Reminder
    "table_standard": "Standartinis staliukas",  # EN: Standard table
    "table_communal": "Bendras staliukas",  # EN: Communal table
    "table_special": "Specialus staliukas",  # EN: Special table
    "table_default": "Staliukas",  # EN: Table
    "table_desc": "{type}, {seats} viet.",  # EN: {type}, {seats} seats
    "owner_note": "Kavinės žinutė: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Užsakymas gautas – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Jūsų užsakymas laukia įvykdymo",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Ačiū! Jūsų užsakymas pateiktas ir laukia, kol kavinė jį paruoš. Apmokėjimas vyksta vietoje, atsiimant užsakymą.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Užsakymą galite atšaukti savo paskyroje likus ne mažiau kaip 30 minučių iki atsiėmimo laiko.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Laukiama įvykdymo",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Atsiėmimas {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Užsakymas įvykdytas – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Skanaus!",  # EN: Enjoy!
    "order_completed_body": "Jūsų užsakymas įvykdytas. Ačiū ir iki pasimatymo!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Už šį užsakymą automatiškai pridėjome {points} tašk. į kavinės lojalumo programą.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Įvykdyta",  # EN: Completed
    "order_completed_preheader": "Jūsų užsakymas įvykdytas. Ačiū!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Užsakymas atšauktas – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Jūsų užsakymas atšauktas",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Atšaukta",  # EN: Cancelled
    "order_cancelled_by_client": "Jūs atšaukėte šį užsakymą.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Užsakymą atšaukė kavinė.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Užsakymas buvo atšauktas automatiškai, nes kavinė jo laiku neįvykdė.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Priminimas apie užsakymo atsiėmimą – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Jūsų užsakymas laukia atsiėmimo",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Primename, kad jūsų užsakymas bus paruoštas atsiimti {time} (maždaug po 15 minučių).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Atsiėmimas šiandien {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Rezervacija patvirtinta – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Rezervacija patvirtinta",  # EN: Reservation confirmed
    "res_confirmed_badge": "Patvirtinta",  # EN: Confirmed
    "res_confirmed_preheader": "Jūsų staliukas laukia: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Jūsų staliuko rezervacija buvo patvirtinta iš karto. Iki greito pasimatymo!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kavinė patvirtino jūsų rezervaciją. Iki greito pasimatymo!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Rezervaciją galite atšaukti savo paskyroje likus ne mažiau kaip 30 minučių iki pradžios.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Rezervacija išsiųsta – laukiama patvirtinimo – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Rezervacijos užklausa išsiųsta",  # EN: Reservation request sent
    "res_pending_body": "Jūsų rezervacijos užklausa išsiųsta kavinei. Pranešime el. paštu, kai kavinė priims sprendimą.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Data: {when}",  # EN: Date: {when}
    "res_declined_subject": "Rezervacija atmesta – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Jūsų rezervacija atmesta",  # EN: Your reservation was declined
    "res_declined_body": "Deja, kavinė negalėjo priimti jūsų rezervacijos šiuo laiku. Prašome pasirinkti kitą laiką.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Atmesta",  # EN: Declined
    "res_declined_preheader": "Kavinė negalėjo priimti rezervacijos šiuo laiku.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Rezervacija atšaukta – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Jūsų rezervacija atšaukta",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Atšaukta",  # EN: Cancelled
    "res_cancelled_by_client": "Jūs atšaukėte šią rezervaciją.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Rezervaciją atšaukė kavinė.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Rezervacijos laikas pasibaigė — kavinė neatsakė iki nurodytos datos.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Priminimas apie rezervaciją – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Jūsų rezervacija jau greitai",  # EN: Your reservation is coming up
    "res_reminder_body": "Primename apie jūsų staliuko rezervaciją šiandien {time} — ji prasidės jau netrukus.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Rezervacija šiandien {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}