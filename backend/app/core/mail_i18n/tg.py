"""Maile — Tajik (Тоҷикӣ). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Салом!",  # EN: Hi!
    "signoff": "Бо эҳтиром,\nДастаи Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Ҳамагӣ",  # EN: Total
    "auto": "Ин паём ба таври худкор фиристода шудааст — лутфан ба он ҷавоб надиҳед.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Қаҳвахонаҳо, менюҳо ва бронкуниҳо дар як ҷо",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} соати {time}",  # EN: {date} at {time}
    "footer_local_time": "Вақтҳо бо вақти маҳаллии қаҳвахона нишон дода мешаванд.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Дидани қаҳвахона",  # EN: View the café
    "label_cafe": "Қаҳвахона",  # EN: Café
    "label_address": "Суроға",  # EN: Address
    "label_pickup": "Гирифтан",  # EN: Pickup
    "label_term": "Сана ва вақт",  # EN: Date and time
    "label_guests": "Меҳмонон",  # EN: Guests
    "label_table": "Миз",  # EN: Table
    "label_comment": "Шарҳи шумо",  # EN: Your comment
    "label_status": "Ҳолат",  # EN: Status
    "status_awaiting": "Дар интизори тасдиқ",  # EN: Awaiting confirmation
    "badge_reminder": "Ёдраскунӣ",  # EN: Reminder
    "table_standard": "Мизи стандартӣ",  # EN: Standard table
    "table_communal": "Мизи умумӣ",  # EN: Communal table
    "table_special": "Мизи махсус",  # EN: Special table
    "table_default": "Миз",  # EN: Table
    "table_desc": "{type}, {seats} ҷой",  # EN: {type}, {seats} seats
    "owner_note": "Паём аз қаҳвахона: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Фармоиш қабул шуд – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Фармоиши шумо дар интизори иҷро аст",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Ташаккур! Фармоиши шумо сабт шуд ва дар интизори омодашавӣ аз ҷониби қаҳвахона аст. Пардохт дар ҷойи ҳодиса, ҳангоми гирифтани фармоиш анҷом дода мешавад.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Шумо метавонед фармоишро дар ҳисоби худ то 30 дақиқа пеш аз вақти гирифтан бекор кунед.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Дар интизори иҷро",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Гирифтан {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Фармоиш иҷро шуд – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Нӯши ҷон!",  # EN: Enjoy!
    "order_completed_body": "Фармоиши шумо иҷро шуд. Ташаккур ва то дидори дигар!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Барои ин фармоиш мо ба таври худкор {points} хол ба барномаи вафодории қаҳвахона илова кардем.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Иҷро шуд",  # EN: Completed
    "order_completed_preheader": "Фармоиши шумо иҷро шуд. Ташаккур!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Фармоиш бекор карда шуд – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Фармоиши шумо бекор карда шуд",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Бекор карда шуд",  # EN: Cancelled
    "order_cancelled_by_client": "Шумо ин фармоишро бекор кардед.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Фармоиш аз ҷониби қаҳвахона бекор карда шуд.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Фармоиш ба таври худкор бекор карда шуд, зеро қаҳвахона онро сари вақт иҷро накард.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Ёдраскунӣ барои гирифтани фармоиш – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Фармоиши шумо мунтазири гирифтан аст",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Ёдрас мекунем, ки фармоиши шумо соати {time} (тақрибан пас аз 15 дақиқа) барои гирифтан омода аст.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Имрӯз соати {time} гирифтан – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Брон тасдиқ шуд – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Брон тасдиқ шуд",  # EN: Reservation confirmed
    "res_confirmed_badge": "Тасдиқ шуд",  # EN: Confirmed
    "res_confirmed_preheader": "Мизи шумо мунтазир аст: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Брони мизи шумо фавран тасдиқ карда шуд. То дидори наздик!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Қаҳвахона брони шуморо тасдиқ кард. То дидори наздик!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Шумо метавонед бронро дар ҳисоби худ то 30 дақиқа пеш аз вақти оғоз бекор кунед.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Дархости брон фиристода шуд – дар интизори тасдиқ – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Дархости брон фиристода шуд",  # EN: Reservation request sent
    "res_pending_body": "Дархости брони шумо ба қаҳвахона фиристода шуд. Ҳамин ки қаҳвахона қарор қабул кунад, мо ба шумо тавассути почтаи электронӣ хабар медиҳем.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Сана: {when}",  # EN: Date: {when}
    "res_declined_subject": "Брон рад карда шуд – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Брони шумо рад карда шуд",  # EN: Your reservation was declined
    "res_declined_body": "Мутаассифона, қаҳвахона натавонист брони шуморо барои ин вақт қабул кунад. Лутфан вақти дигарро интихоб кунед.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Рад карда шуд",  # EN: Declined
    "res_declined_preheader": "Қаҳвахона натавонист бронро барои ин вақт қабул кунад.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Брон бекор карда шуд – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Брони шумо бекор карда шуд",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Бекор карда шуд",  # EN: Cancelled
    "res_cancelled_by_client": "Шумо ин бронро бекор кардед.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Брон аз ҷониби қаҳвахона бекор карда шуд.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Мӯҳлати брон гузашт — қаҳвахона то санаи муқарраршуда ҷавоб надод.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Ёдраскунии брон – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Брони шумо наздик аст",  # EN: Your reservation is coming up
    "res_reminder_body": "Ёдрас мекунем дар бораи брони мизи шумо имрӯз соати {time} — он ба наздикӣ оғоз мешавад.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Брон имрӯз соати {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}