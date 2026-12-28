"""Maile — Yoruba (Yorùbá). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Báwo!",  # EN: Hi!
    "signoff": "Pẹ̀lú ìfẹ́,\nẸgbẹ́ Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Àpapọ̀",  # EN: Total
    "auto": "A fi ìránṣẹ́ yìí ránṣẹ́ láìfọwọ́yí — jọ̀wọ́ má ṣe dá a lóhùn.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Àwọn ilé kọfí, àtòjọ oúnjẹ àti ìfipamọ́ àyè ní ibì kan",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} ní {time}",  # EN: {date} at {time}
    "footer_local_time": "A fi àkókò hàn gẹ́gẹ́ bí àkókò àdúgbò ti ilé kọfí náà.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Wo ilé kọfí náà",  # EN: View the café
    "label_cafe": "Ilé kọfí",  # EN: Café
    "label_address": "Àdírẹ́sì",  # EN: Address
    "label_pickup": "Ìgbàwọlé",  # EN: Pickup
    "label_term": "Ọjọ́ àti àkókò",  # EN: Date and time
    "label_guests": "Àwọn àlejò",  # EN: Guests
    "label_table": "Tábìlì",  # EN: Table
    "label_comment": "Àlàyé rẹ",  # EN: Your comment
    "label_status": "Ipò",  # EN: Status
    "status_awaiting": "Ń dúró de ìfọwọ́sí",  # EN: Awaiting confirmation
    "badge_reminder": "Ìránnilétí",  # EN: Reminder
    "table_standard": "Tábìlì déédé",  # EN: Standard table
    "table_communal": "Tábìlì àjọpín",  # EN: Communal table
    "table_special": "Tábìlì àkànṣe",  # EN: Special table
    "table_default": "Tábìlì",  # EN: Table
    "table_desc": "{type}, ìjókòó {seats}",  # EN: {type}, {seats} seats
    "owner_note": "Ìránṣẹ́ láti ilé kọfí: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "A ti gba àṣẹ rẹ – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Àṣẹ rẹ ń dúró de ìmúṣẹ",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "E ṣeun! A ti gba àṣẹ rẹ, ó sì ń dúró de ilé kọfí láti pèsè rẹ̀. Ìsanwó wà ní ojú-ẹsẹ̀ nígbà tí o bá gbà á.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "O lè fagilé àṣẹ náà nínú àkọọ́lẹ̀ rẹ títí di ìṣẹ́jú 30 kí àkókò ìgbàwọlé tó tó.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Ń dúró de ìmúṣẹ",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Ìgbàwọlé {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Àṣẹ ti parí – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Gbádùn rẹ̀!",  # EN: Enjoy!
    "order_completed_body": "Àṣẹ rẹ ti parí. E ṣeun, a sì ń retí láti tún rí ọ!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Fún àṣẹ yìí, a fi àmì {points} kún ètò ìdúróṣinṣin ilé kọfí náà láìfọwọ́yí.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Ti parí",  # EN: Completed
    "order_completed_preheader": "Àṣẹ rẹ ti parí. E ṣeun!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "A ti fagilé àṣẹ – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "A ti fagilé àṣẹ rẹ",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Ti fagilé",  # EN: Cancelled
    "order_cancelled_by_client": "O fagilé àṣẹ yìí.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Ilé kọfí náà fagilé àṣẹ yìí.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "A fagilé àṣẹ náà láìfọwọ́yí nítorí pé ilé kọfí kò parí rẹ̀ ní àkókò.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Ìránnilétí ìgbàwọlé àṣẹ – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Àṣẹ rẹ ń dúró de ìgbàwọlé",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Ìránnilétí pé àṣẹ rẹ yóò ṣetán fún ìgbàwọlé ní {time} (ní nǹkan bí ìṣẹ́jú 15 sí i).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Ìgbàwọlé lónìí ní {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "A ti fọwọ́sí ìfipamọ́ – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "A ti fọwọ́sí ìfipamọ́",  # EN: Reservation confirmed
    "res_confirmed_badge": "Ti fọwọ́sí",  # EN: Confirmed
    "res_confirmed_preheader": "Tábìlì rẹ ń dúró: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "A fọwọ́sí ìfipamọ́ tábìlì rẹ lẹ́sẹ̀kẹsẹ̀. A ó rí ara wa láìpẹ́!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Ilé kọfí náà ti fọwọ́sí ìfipamọ́ rẹ. A ó rí ara wa láìpẹ́!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "O lè fagilé ìfipamọ́ náà nínú àkọọ́lẹ̀ rẹ títí di ìṣẹ́jú 30 kí àkókò ìbẹ̀rẹ̀ tó tó.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "A ti fi ìfipamọ́ ránṣẹ́ – ń dúró de ìfọwọ́sí – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "A ti fi ìbéèrè ìfipamọ́ ránṣẹ́",  # EN: Reservation request sent
    "res_pending_body": "A ti fi ìbéèrè ìfipamọ́ rẹ ránṣẹ́ sí ilé kọfí. A ó sọ fún ọ nípa ìmeèlì ní kété tí ilé kọfí bá ṣe ìpinnu.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Ọjọ́: {when}",  # EN: Date: {when}
    "res_declined_subject": "A kọ ìfipamọ́ – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "A kọ ìfipamọ́ rẹ",  # EN: Your reservation was declined
    "res_declined_body": "Ó ṣeni láàánú pé ilé kọfí kò lè gba ìfipamọ́ rẹ fún àkókò yìí. Jọ̀wọ́ yan àkókò mìíràn.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Ti kọ",  # EN: Declined
    "res_declined_preheader": "Ilé kọfí kò lè gba ìfipamọ́ náà fún àkókò yìí.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "A ti fagilé ìfipamọ́ – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "A ti fagilé ìfipamọ́ rẹ",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Ti fagilé",  # EN: Cancelled
    "res_cancelled_by_client": "O fagilé ìfipamọ́ yìí.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Ilé kọfí náà fagilé ìfipamọ́ yìí.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Ìfipamọ́ náà ti kọjá àkókò — ilé kọfí kò fèsì kí ọjọ́ náà tó dé.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Ìránnilétí ìfipamọ́ – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ìfipamọ́ rẹ ti sún mọ́",  # EN: Your reservation is coming up
    "res_reminder_body": "Ìránnilétí nípa ìfipamọ́ tábìlì rẹ lónìí ní {time} — ó fẹ́rẹ̀ bẹ̀rẹ̀.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Ìfipamọ́ lónìí ní {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}