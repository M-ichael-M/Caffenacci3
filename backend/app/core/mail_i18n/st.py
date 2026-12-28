"""Maile — Sesotho (Sesotho). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Lumela!",  # EN: Hi!
    "signoff": "Ka litumeliso tse mofuthu,\nSehlopha sa Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Kakaretso",  # EN: Total
    "auto": "Molaetsa ona o rometsoe ka bo oona — ka kopo u se ke oa o araba.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Likhefi, limenyu le li-reservation sebakeng se le seng",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} ka {time}",  # EN: {date} at {time}
    "footer_local_time": "Linako li bontšoa ka nako ea sebaka sa khefi.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Sheba khefi",  # EN: View the café
    "label_cafe": "Khefi",  # EN: Café
    "label_address": "Aterese",  # EN: Address
    "label_pickup": "Ho lata",  # EN: Pickup
    "label_term": "Letsatsi le nako",  # EN: Date and time
    "label_guests": "Baeti",  # EN: Guests
    "label_table": "Tafole",  # EN: Table
    "label_comment": "Maikutlo a hau",  # EN: Your comment
    "label_status": "Boemo",  # EN: Status
    "status_awaiting": "E emetse netefatso",  # EN: Awaiting confirmation
    "badge_reminder": "Khopotso",  # EN: Reminder
    "table_standard": "Tafole e tloaelehileng",  # EN: Standard table
    "table_communal": "Tafole ea kopanelo",  # EN: Communal table
    "table_special": "Tafole e khethehileng",  # EN: Special table
    "table_default": "Tafole",  # EN: Table
    "table_desc": "{type}, litulo tse {seats}",  # EN: {type}, {seats} seats
    "owner_note": "Molaetsa o tsoang khefing: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Ota e amohetsoe – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Ota ea hau e emetse ho lokisoa",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Kea leboha! Ota ea hau e rometsoe 'me e emetse ho lokisoa ke khefi. Tefo e etsoa hang-hang, ha u e lata.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "U ka hlakola ota akhaonteng ea hau ho fihlela metsotso e 30 pele ho nako ea ho lata.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "E emetse ho lokisoa",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Ho lata {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Ota e phethiloe – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Natefeloa!",  # EN: Enjoy!
    "order_completed_body": "Ota ea hau e phethiloe. Kea leboha, re tla bonana hape!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Bakeng sa ota ena re kentse ka bo rona lintlha tse {points} lenaneong la botšepehi la khefi.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "E phethiloe",  # EN: Completed
    "order_completed_preheader": "Ota ea hau e phethiloe. Kea leboha!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Ota e hlakotsoe – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Ota ea hau e hlakotsoe",  # EN: Your order has been cancelled
    "order_cancelled_badge": "E hlakotsoe",  # EN: Cancelled
    "order_cancelled_by_client": "U hlakotse ota ena.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Ota e hlakotsoe ke khefi.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Ota e hlakotsoe ka bo eona hobane khefi ha ea ka ea e phetha ka nako.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Khopotso ea ho lata ota – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Ota ea hau e emetse ho latoa",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Khopotso ea hore ota ea hau e loketse ho latoa ka {time} (ka metsotso e ka bang 15).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Ho lata kajeno ka {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Reservation e netefalitsoe – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Reservation e netefalitsoe",  # EN: Reservation confirmed
    "res_confirmed_badge": "E netefalitsoe",  # EN: Confirmed
    "res_confirmed_preheader": "Tafole ea hau e u emetse: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Reservation ea hau ea tafole e netefalitsoe hang-hang. Re tla bonana haufinyane!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Khefi e netefalitse reservation ea hau. Re tla bonana haufinyane!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "U ka hlakola reservation akhaonteng ea hau ho fihlela metsotso e 30 pele ho nako ea ho qala.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Reservation e rometsoe – e emetse netefatso – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Kopo ea reservation e rometsoe",  # EN: Reservation request sent
    "res_pending_body": "Kopo ea hau ea reservation e rometsoe khefing. Re tla u tsebisa ka imeile hang ha khefi e nka qeto.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Letsatsi: {when}",  # EN: Date: {when}
    "res_declined_subject": "Reservation e hanoe – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Reservation ea hau e hanoe",  # EN: Your reservation was declined
    "res_declined_body": "Ka bomalimabe khefi ha ea ka ea khona ho amohela reservation ea hau bakeng sa nako ena. Ka kopo khetha nako e 'ngoe.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "E hanoe",  # EN: Declined
    "res_declined_preheader": "Khefi ha ea ka ea khona ho amohela reservation bakeng sa nako ena.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Reservation e hlakotsoe – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Reservation ea hau e hlakotsoe",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "E hlakotsoe",  # EN: Cancelled
    "res_cancelled_by_client": "U hlakotse reservation ena.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Reservation e hlakotsoe ke khefi.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Reservation e feletsoe ke nako — khefi ha ea ka ea araba pele ho letsatsi.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Khopotso ea reservation – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Reservation ea hau e se e le haufi",  # EN: Your reservation is coming up
    "res_reminder_body": "Khopotso mabapi le reservation ea hau ea tafole kajeno ka {time} — e se e tla qala.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Reservation kajeno ka {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}