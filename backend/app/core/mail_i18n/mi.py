"""Maile — Māori (Te Reo Māori). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Kia ora!",  # EN: Hi!
    "signoff": "Ngā mihi nui,\nTe tīma o Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Tapeke",  # EN: Total
    "auto": "I tukuna aunoatia tēnei karere — kaua e whakautu ki tēnei.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Ngā kawhe, ngā rārangi kai me ngā rahui ki te wāhi kotahi",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} i te {time}",  # EN: {date} at {time}
    "footer_local_time": "E whakaatuhia ana ngā wā i te wā ā-rohe o te kawhe.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Tirohia te kawhe",  # EN: View the café
    "label_cafe": "Kawhe",  # EN: Café
    "label_address": "Wāhi noho",  # EN: Address
    "label_pickup": "Tiki",  # EN: Pickup
    "label_term": "Te rā me te wā",  # EN: Date and time
    "label_guests": "Manuhiri",  # EN: Guests
    "label_table": "Tēpu",  # EN: Table
    "label_comment": "Tō kōrero",  # EN: Your comment
    "label_status": "Tūnga",  # EN: Status
    "status_awaiting": "E tatari ana ki te whakau",  # EN: Awaiting confirmation
    "badge_reminder": "Whakamaumahara",  # EN: Reminder
    "table_standard": "Tēpu paerewa",  # EN: Standard table
    "table_communal": "Tēpu tōpū",  # EN: Communal table
    "table_special": "Tēpu motuhake",  # EN: Special table
    "table_default": "Tēpu",  # EN: Table
    "table_desc": "{type}, {seats} ngā tūru",  # EN: {type}, {seats} seats
    "owner_note": "He karere mai i te kawhe: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Kua tae mai te ota – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "E tatari ana tō ota kia whakaritea",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Ngā mihi! Kua tukuna tō ota, ā, e tatari ana kia whakaritea e te kawhe. Ka utua ki te wāhi i te wā e tiki ana.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Ka taea e koe te whakakore i te ota i roto i tō pūkete tae noa ki te 30 meneti i mua i te wā tiki.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "E tatari ana kia whakaritea",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Tiki {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Kua oti te ota – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Kia pai tō kai!",  # EN: Enjoy!
    "order_completed_body": "Kua oti tō ota. Ngā mihi nui, ā, ka kite anō!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Mō tēnei ota i tāpirihia aunoatia e mātou {points} ngā piro ki te hōtaka pono o te kawhe.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Kua oti",  # EN: Completed
    "order_completed_preheader": "Kua oti tō ota. Ngā mihi!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Kua whakakorehia te ota – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Kua whakakorehia tō ota",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Kua whakakorehia",  # EN: Cancelled
    "order_cancelled_by_client": "I whakakorehia e koe tēnei ota.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "I whakakorehia te ota e te kawhe.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "I whakakorehia aunoatia te ota nā te mea kāore te kawhe i whakaoti i te wā tika.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Whakamaumahara tiki ota – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "E tatari ana tō ota kia tikina",  # EN: Your order is waiting for pickup
    "order_reminder_body": "He whakamaumahara kei te reri tō ota kia tikina i te {time} (ā te 15 meneti pea).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Tiki i tēnei rā i te {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Kua whakauhia te rahui – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Kua whakauhia te rahui",  # EN: Reservation confirmed
    "res_confirmed_badge": "Kua whakauhia",  # EN: Confirmed
    "res_confirmed_preheader": "E tatari ana tō tēpu: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "I whakauhia tonutia tō rahui tēpu. Ka kite wawe!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kua whakauhia tō rahui e te kawhe. Ka kite wawe!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Ka taea e koe te whakakore i te rahui i roto i tō pūkete tae noa ki te 30 meneti i mua i te wā tīmata.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Kua tukuna te rahui – e tatari ana ki te whakau – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Kua tukuna te tono rahui",  # EN: Reservation request sent
    "res_pending_body": "Kua tukuna tō tono rahui ki te kawhe. Ka whakamōhiotia atu koe mā te īmēra ina whakatauhia e te kawhe.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Te rā: {when}",  # EN: Date: {when}
    "res_declined_subject": "Kua whakakāhoretia te rahui – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Kua whakakāhoretia tō rahui",  # EN: Your reservation was declined
    "res_declined_body": "Kāore i taea e te kawhe te whakaae ki tō rahui mō tēnei wā. Tēnā koa, kōwhiria he wā kē atu.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Kua whakakāhoretia",  # EN: Declined
    "res_declined_preheader": "Kāore i taea e te kawhe te whakaae ki te rahui mō tēnei wā.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Kua whakakorehia te rahui – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Kua whakakorehia tō rahui",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Kua whakakorehia",  # EN: Cancelled
    "res_cancelled_by_client": "I whakakorehia e koe tēnei rahui.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "I whakakorehia te rahui e te kawhe.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Kua pau te wā o te rahui — kāore te kawhe i whakautu i mua i te rā.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Whakamaumahara rahui – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Kei te tata mai tō rahui",  # EN: Your reservation is coming up
    "res_reminder_body": "He whakamaumahara mō tō rahui tēpu i tēnei rā i te {time} — ka tīmata wawe.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Rahui i tēnei rā i te {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}