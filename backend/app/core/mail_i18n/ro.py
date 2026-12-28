"""Maile — Romanian (Română). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Salut!",  # EN: Hi!
    "signoff": "Cu stimă,\nEchipa Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Total",  # EN: Total
    "auto": "Acest mesaj a fost trimis automat — te rugăm să nu răspunzi la el.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Cafenele, meniuri și rezervări într-un singur loc",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} la {time}",  # EN: {date} at {time}
    "footer_local_time": "Orele sunt afișate în ora locală a cafenelei.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Vezi cafeneaua",  # EN: View the café
    "label_cafe": "Cafenea",  # EN: Café
    "label_address": "Adresă",  # EN: Address
    "label_pickup": "Ridicare",  # EN: Pickup
    "label_term": "Data și ora",  # EN: Date and time
    "label_guests": "Oaspeți",  # EN: Guests
    "label_table": "Masă",  # EN: Table
    "label_comment": "Comentariul tău",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "În așteptarea confirmării",  # EN: Awaiting confirmation
    "badge_reminder": "Memento",  # EN: Reminder
    "table_standard": "Masă standard",  # EN: Standard table
    "table_communal": "Masă comună",  # EN: Communal table
    "table_special": "Masă specială",  # EN: Special table
    "table_default": "Masă",  # EN: Table
    "table_desc": "{type}, {seats} locuri",  # EN: {type}, {seats} seats
    "owner_note": "Mesaj de la cafenea: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Comandă primită – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Comanda ta așteaptă să fie onorată",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Mulțumim! Comanda ta a fost plasată și așteaptă să fie pregătită de cafenea. Plata se face pe loc, la ridicare.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Poți anula comanda din contul tău cu până la 30 de minute înainte de ora de ridicare.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "În așteptarea onorării",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Ridicare {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Comandă finalizată – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Poftă bună!",  # EN: Enjoy!
    "order_completed_body": "Comanda ta a fost finalizată. Mulțumim și te mai așteptăm!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Pentru această comandă am adăugat automat {points} pct. în programul de fidelitate al cafenelei.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Finalizată",  # EN: Completed
    "order_completed_preheader": "Comanda ta a fost finalizată. Mulțumim!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Comandă anulată – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Comanda ta a fost anulată",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Anulată",  # EN: Cancelled
    "order_cancelled_by_client": "Ai anulat această comandă.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Comanda a fost anulată de cafenea.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Comanda a fost anulată automat deoarece cafeneaua nu a finalizat-o la timp.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Memento ridicare comandă – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Comanda ta așteaptă să fie ridicată",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Îți reamintim că comanda ta este gata pentru ridicare la {time} (în aproximativ 15 minute).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Ridicare astăzi la {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Rezervare confirmată – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Rezervare confirmată",  # EN: Reservation confirmed
    "res_confirmed_badge": "Confirmată",  # EN: Confirmed
    "res_confirmed_preheader": "Masa ta te așteaptă: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Rezervarea mesei tale a fost confirmată pe loc. Ne vedem curând!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Cafeneaua ți-a confirmat rezervarea. Ne vedem curând!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Poți anula rezervarea din contul tău cu până la 30 de minute înainte de ora de începere.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Rezervare trimisă – în așteptarea confirmării – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Cerere de rezervare trimisă",  # EN: Reservation request sent
    "res_pending_body": "Cererea ta de rezervare a fost trimisă către cafenea. Te vom anunța prin e-mail odată ce cafeneaua ia o decizie.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Data: {when}",  # EN: Date: {when}
    "res_declined_subject": "Rezervare refuzată – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Rezervarea ta a fost refuzată",  # EN: Your reservation was declined
    "res_declined_body": "Din păcate, cafeneaua nu a putut accepta rezervarea ta pentru această oră. Te rugăm să alegi o altă oră.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Refuzată",  # EN: Declined
    "res_declined_preheader": "Cafeneaua nu a putut accepta rezervarea pentru această oră.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Rezervare anulată – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Rezervarea ta a fost anulată",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Anulată",  # EN: Cancelled
    "res_cancelled_by_client": "Ai anulat această rezervare.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Rezervarea a fost anulată de cafenea.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Rezervarea a expirat — cafeneaua nu a răspuns înainte de dată.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Memento rezervare – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Rezervarea ta se apropie",  # EN: Your reservation is coming up
    "res_reminder_body": "Îți reamintim despre rezervarea mesei tale astăzi la {time} — începe în curând.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Rezervare astăzi la {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}