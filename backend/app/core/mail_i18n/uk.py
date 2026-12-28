"""Maile — Ukrainian (Українська). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Привіт!",  # EN: Hi!
    "signoff": "З повагою,\nКоманда Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Разом",  # EN: Total
    "auto": "Цей лист надіслано автоматично — будь ласка, не відповідайте на нього.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Кав’ярні, меню та бронювання в одному місці",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} о {time}",  # EN: {date} at {time}
    "footer_local_time": "Час вказано за місцевим часом кав’ярні.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Переглянути кав’ярню",  # EN: View the café
    "label_cafe": "Кав’ярня",  # EN: Café
    "label_address": "Адреса",  # EN: Address
    "label_pickup": "Самовивіз",  # EN: Pickup
    "label_term": "Дата і час",  # EN: Date and time
    "label_guests": "Гості",  # EN: Guests
    "label_table": "Столик",  # EN: Table
    "label_comment": "Ваш коментар",  # EN: Your comment
    "label_status": "Статус",  # EN: Status
    "status_awaiting": "Очікує підтвердження",  # EN: Awaiting confirmation
    "badge_reminder": "Нагадування",  # EN: Reminder
    "table_standard": "Звичайний столик",  # EN: Standard table
    "table_communal": "Спільний стіл",  # EN: Communal table
    "table_special": "Особливий столик",  # EN: Special table
    "table_default": "Столик",  # EN: Table
    "table_desc": "{type}, місць: {seats}",  # EN: {type}, {seats} seats
    "owner_note": "Повідомлення від кав’ярні: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Замовлення отримано – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Ваше замовлення очікує на виконання",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Дякуємо! Ваше замовлення оформлено і очікує на приготування в кав’ярні. Оплата здійснюється на місці під час отримання.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Ви можете скасувати замовлення у своєму обліковому записі не пізніше ніж за 30 хвилин до часу отримання.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Очікує виконання",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Самовивіз {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Замовлення виконано – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Смачного!",  # EN: Enjoy!
    "order_completed_body": "Ваше замовлення виконано. Дякуємо та до нових зустрічей!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "За це замовлення ми автоматично нарахували {points} балів у програмі лояльності кав’ярні.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Виконано",  # EN: Completed
    "order_completed_preheader": "Ваше замовлення виконано. Дякуємо!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Замовлення скасовано – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Ваше замовлення скасовано",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Скасовано",  # EN: Cancelled
    "order_cancelled_by_client": "Ви скасували це замовлення.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Замовлення було скасовано кав’ярнею.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Замовлення було скасовано автоматично, оскільки кав’ярня не виконала його вчасно.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Нагадування про отримання замовлення – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Ваше замовлення очікує на отримання",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Нагадуємо, що ваше замовлення буде готове до отримання о {time} (приблизно через 15 хвилин).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Самовивіз сьогодні о {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Бронювання підтверджено – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Бронювання підтверджено",  # EN: Reservation confirmed
    "res_confirmed_badge": "Підтверджено",  # EN: Confirmed
    "res_confirmed_preheader": "Ваш столик чекає: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Ваше бронювання столика підтверджено одразу. До скорої зустрічі!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Кав’ярня підтвердила ваше бронювання. До скорої зустрічі!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Ви можете скасувати бронювання у своєму обліковому записі не пізніше ніж за 30 хвилин до початку.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Бронювання надіслано – очікує підтвердження – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Запит на бронювання надіслано",  # EN: Reservation request sent
    "res_pending_body": "Ваш запит на бронювання надіслано до кав’ярні. Ми повідомимо вас електронним листом, щойно кав’ярня ухвалить рішення.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Дата: {when}",  # EN: Date: {when}
    "res_declined_subject": "Бронювання відхилено – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Ваше бронювання відхилено",  # EN: Your reservation was declined
    "res_declined_body": "На жаль, кав’ярня не змогла прийняти ваше бронювання на цей час. Будь ласка, оберіть інший час.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Відхилено",  # EN: Declined
    "res_declined_preheader": "Кав’ярня не змогла прийняти бронювання на цей час.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Бронювання скасовано – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Ваше бронювання скасовано",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Скасовано",  # EN: Cancelled
    "res_cancelled_by_client": "Ви скасували це бронювання.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Бронювання було скасовано кав’ярнею.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Термін дії бронювання минув — кав’ярня не відповіла до зазначеної дати.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Нагадування про бронювання – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ваше бронювання вже незабаром",  # EN: Your reservation is coming up
    "res_reminder_body": "Нагадуємо про ваше бронювання столика сьогодні о {time} — воно скоро розпочнеться.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Бронювання сьогодні о {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}