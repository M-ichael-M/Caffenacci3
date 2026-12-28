"""Maile — Shona (chiShona). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Mhoro!",  # EN: Hi!
    "signoff": "Nemufaro mukuru,\nChikwata cheCaffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Pamwe chete",  # EN: Total
    "auto": "Mharidzo iyi yatumirwa yega — ndapota usapindura kwairi.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Makafe, menyu nekubhuka panzvimbo imwe chete",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} na {time}",  # EN: {date} at {time}
    "footer_local_time": "Nguva dzinoratidzwa munguva yemuno yekafe.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Ona kafe",  # EN: View the café
    "label_cafe": "Kafe",  # EN: Café
    "label_address": "Kero",  # EN: Address
    "label_pickup": "Kutora",  # EN: Pickup
    "label_term": "Zuva nenguva",  # EN: Date and time
    "label_guests": "Vaenzi",  # EN: Guests
    "label_table": "Tafura",  # EN: Table
    "label_comment": "Mhinduro yako",  # EN: Your comment
    "label_status": "Chimiro",  # EN: Status
    "status_awaiting": "Yakamirira kusimbiswa",  # EN: Awaiting confirmation
    "badge_reminder": "Chiyeuchidzo",  # EN: Reminder
    "table_standard": "Tafura yakajairika",  # EN: Standard table
    "table_communal": "Tafura yemubatanidzwa",  # EN: Communal table
    "table_special": "Tafura yakakosha",  # EN: Special table
    "table_default": "Tafura",  # EN: Table
    "table_desc": "{type}, zvigaro {seats}",  # EN: {type}, {seats} seats
    "owner_note": "Mharidzo kubva kukafe: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Oda yagamuchirwa – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Oda yako yakamirira kugadzirwa",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Maita basa! Oda yako yatumirwa uye yakamirira kugadzirwa nekafe. Kubhadhara kunoitwa ipapo pakutora.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Unogona kukanzura oda muakaundi yako kusvika pamaminitsi makumi matatu pamberi penguva yekutora.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Yakamirira kugadzirwa",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Kutora {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Oda yapera – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Nakirwa!",  # EN: Enjoy!
    "order_completed_body": "Oda yako yapera. Maita basa uye tozozoonana zvakare!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Paoda iyi tawedzera poga mapoinzi {points} muchirongwa chekuvimbika chekafe.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Yapera",  # EN: Completed
    "order_completed_preheader": "Oda yako yapera. Maita basa!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Oda yakanzurwa – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Oda yako yakanzurwa",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Yakanzurwa",  # EN: Cancelled
    "order_cancelled_by_client": "Wakanzura oda iyi.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Oda yakanzurwa nekafe.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Oda yakanzurwa yega nekuti kafe haina kuipedza nenguva.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Chiyeuchidzo chekutora oda – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Oda yako yakamirira kutorwa",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Chiyeuchidzo chekuti oda yako yagadzirira kutorwa na {time} (mumaminitsi anenge gumi nemashanu).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Kutora nhasi na {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Kubhuka kwasimbiswa – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Kubhuka kwasimbiswa",  # EN: Reservation confirmed
    "res_confirmed_badge": "Kwasimbiswa",  # EN: Confirmed
    "res_confirmed_preheader": "Tafura yako yakakumirira: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Kubhuka kwako tafura kwasimbiswa ipapo ipapo. Tozoonana munguva pfupi!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafe yasimbisa kubhuka kwako. Tozoonana munguva pfupi!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Unogona kukanzura kubhuka muakaundi yako kusvika pamaminitsi makumi matatu pamberi penguva yekutanga.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Kubhuka kwatumirwa – kwakamirira kusimbiswa – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Chikumbiro chekubhuka chatumirwa",  # EN: Reservation request sent
    "res_pending_body": "Chikumbiro chako chekubhuka chatumirwa kukafe. Tichakuzivisa neemail kana kafe yaita sarudzo.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Zuva: {when}",  # EN: Date: {when}
    "res_declined_subject": "Kubhuka kwarambwa – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Kubhuka kwako kwarambwa",  # EN: Your reservation was declined
    "res_declined_body": "Nehurombo kafe haina kukwanisa kugamuchira kubhuka kwako kwenguva iyi. Ndapota sarudza imwe nguva.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Kwarambwa",  # EN: Declined
    "res_declined_preheader": "Kafe haina kukwanisa kugamuchira kubhuka kwenguva iyi.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Kubhuka kwakanzurwa – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Kubhuka kwako kwakanzurwa",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Kwakanzurwa",  # EN: Cancelled
    "res_cancelled_by_client": "Wakanzura kubhuka uku.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Kubhuka kwakanzurwa nekafe.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Kubhuka kwakapera nguva — kafe haina kupindura zuva risati rasvika.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Chiyeuchidzo chekubhuka – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Kubhuka kwako kwave kusvika",  # EN: Your reservation is coming up
    "res_reminder_body": "Chiyeuchidzo nezvekubhuka kwako tafura nhasi na {time} — kwave kuda kutanga.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Kubhuka nhasi na {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}