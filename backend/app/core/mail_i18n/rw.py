"""Maile — Kinyarwanda (Ikinyarwanda). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Muraho!",  # EN: Hi!
    "signoff": "Murakoze,\nItsinda rya Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Igiteranyo",  # EN: Total
    "auto": "Ubu butumwa bwoherejwe mu buryo bwikora — nyamuneka ntubusubize.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Amakafe, amamenyu no gufata umwanya ahantu hamwe",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} saa {time}",  # EN: {date} at {time}
    "footer_local_time": "Amasaha agaragara mu isaha yo mu gace kafe iherereyemo.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Reba kafe",  # EN: View the café
    "label_cafe": "Kafe",  # EN: Café
    "label_address": "Aderesi",  # EN: Address
    "label_pickup": "Gufata",  # EN: Pickup
    "label_term": "Itariki n'isaha",  # EN: Date and time
    "label_guests": "Abashyitsi",  # EN: Guests
    "label_table": "Ameza",  # EN: Table
    "label_comment": "Igitekerezo cyawe",  # EN: Your comment
    "label_status": "Imimerere",  # EN: Status
    "status_awaiting": "Tegereza kwemezwa",  # EN: Awaiting confirmation
    "badge_reminder": "Urwibutso",  # EN: Reminder
    "table_standard": "Ameza asanzwe",  # EN: Standard table
    "table_communal": "Ameza rusange",  # EN: Communal table
    "table_special": "Ameza yihariye",  # EN: Special table
    "table_default": "Ameza",  # EN: Table
    "table_desc": "{type}, imyanya {seats}",  # EN: {type}, {seats} seats
    "owner_note": "Ubutumwa buturutse kuri kafe: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Komande yakiriwe – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Komande yawe irategereje gutegurwa",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Murakoze! Komande yawe yakiriwe kandi irategereje gutegurwa na kafe. Kwishyura bikorwa aho uhise ufata komande.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Ushobora guhagarika komande muri konti yawe kugeza ku minota 30 mbere y'isaha yo kuyifata.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Irategereje gutegurwa",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Gufata {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Komande yarangiye – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Muryoherwe!",  # EN: Enjoy!
    "order_completed_body": "Komande yawe yarangiye. Murakoze kandi tuzasubire kubonana!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Kuri iyi komande twongereyeho amanota {points} mu buryo bwikora muri gahunda yo gushimira abakiriya ba kafe.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Yarangiye",  # EN: Completed
    "order_completed_preheader": "Komande yawe yarangiye. Murakoze!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Komande yahagaritswe – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Komande yawe yahagaritswe",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Yahagaritswe",  # EN: Cancelled
    "order_cancelled_by_client": "Wahagaritse iyi komande.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Komande yahagaritswe na kafe.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Komande yahagaritswe mu buryo bwikora kuko kafe itayirangije ku gihe.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Urwibutso rwo gufata komande – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Komande yawe irategereje gufatwa",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Urwibutso rw'uko komande yawe izaba yiteguye gufatwa saa {time} (mu minota nka 15).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Gufata uyu munsi saa {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Gufata umwanya byemejwe – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Gufata umwanya byemejwe",  # EN: Reservation confirmed
    "res_confirmed_badge": "Byemejwe",  # EN: Confirmed
    "res_confirmed_preheader": "Ameza yawe aragutegereje: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Gufata ameza yawe byahise byemezwa ako kanya. Turabonana vuba!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafe yemeje umwanya wafashe. Turabonana vuba!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Ushobora guhagarika umwanya wafashe muri konti yawe kugeza ku minota 30 mbere y'isaha yo gutangira.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Icyifuzo cyo gufata umwanya cyoherejwe – gitegereje kwemezwa – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Icyifuzo cyo gufata umwanya cyoherejwe",  # EN: Reservation request sent
    "res_pending_body": "Icyifuzo cyawe cyo gufata umwanya cyoherejwe kuri kafe. Tuzakumenyesha kuri imeyili igihe kafe izafata icyemezo.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Itariki: {when}",  # EN: Date: {when}
    "res_declined_subject": "Gufata umwanya byanzwe – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Gufata umwanya kwawe kwanzwe",  # EN: Your reservation was declined
    "res_declined_body": "Ikibabaje ni uko kafe itashoboye kwemera umwanya wafashe kuri iri saha. Nyamuneka hitamo irindi saha.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Byanzwe",  # EN: Declined
    "res_declined_preheader": "Kafe ntiyashoboye kwemera umwanya wafashe kuri iri saha.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Gufata umwanya byahagaritswe – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Umwanya wafashe wahagaritswe",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Byahagaritswe",  # EN: Cancelled
    "res_cancelled_by_client": "Wahagaritse uyu mwanya wafashe.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Umwanya wafashe wahagaritswe na kafe.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Igihe cyo gufata umwanya cyarangiye — kafe ntiyashubije mbere y'itariki.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Urwibutso rwo gufata umwanya – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Isaha y'umwanya wafashe iregereje",  # EN: Your reservation is coming up
    "res_reminder_body": "Urwibutso ku meza wafashe uyu munsi saa {time} — biratangiye mu kanya.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Gufata umwanya uyu munsi saa {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}