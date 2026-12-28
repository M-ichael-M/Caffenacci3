"""Maile — Russian (Русский). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Здравствуйте!",  # EN: Hi!
    "signoff": "С уважением,\nкоманда Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Итого",  # EN: Total
    "auto": "Это сообщение отправлено автоматически — пожалуйста, не отвечайте на него.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Кафе, меню и бронирование в одном месте",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} в {time}",  # EN: {date} at {time}
    "footer_local_time": "Время указано по местному времени кафе.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Посмотреть кафе",  # EN: View the café
    "label_cafe": "Кафе",  # EN: Café
    "label_address": "Адрес",  # EN: Address
    "label_pickup": "Самовывоз",  # EN: Pickup
    "label_term": "Дата и время",  # EN: Date and time
    "label_guests": "Гости",  # EN: Guests
    "label_table": "Столик",  # EN: Table
    "label_comment": "Ваш комментарий",  # EN: Your comment
    "label_status": "Статус",  # EN: Status
    "status_awaiting": "Ожидает подтверждения",  # EN: Awaiting confirmation
    "badge_reminder": "Напоминание",  # EN: Reminder
    "table_standard": "Стандартный столик",  # EN: Standard table
    "table_communal": "Общий стол",  # EN: Communal table
    "table_special": "Особый столик",  # EN: Special table
    "table_default": "Столик",  # EN: Table
    "table_desc": "{type}, мест: {seats}",  # EN: {type}, {seats} seats
    "owner_note": "Сообщение от кафе: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Заказ принят – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Ваш заказ ожидает выполнения",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Спасибо! Ваш заказ оформлен и ожидает приготовления в кафе. Оплата производится на месте при получении.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Вы можете отменить заказ в своём аккаунте не позднее чем за 30 минут до времени выдачи.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Ожидает выполнения",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Самовывоз {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Заказ выполнен – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Приятного аппетита!",  # EN: Enjoy!
    "order_completed_body": "Ваш заказ выполнен. Спасибо и до новых встреч!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "За этот заказ мы автоматически начислили {points} баллов в программе лояльности кафе.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Выполнен",  # EN: Completed
    "order_completed_preheader": "Ваш заказ выполнен. Спасибо!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Заказ отменён – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Ваш заказ отменён",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Отменён",  # EN: Cancelled
    "order_cancelled_by_client": "Вы отменили этот заказ.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Заказ был отменён кафе.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Заказ был отменён автоматически, так как кафе не выполнило его вовремя.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Напоминание о получении заказа – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Ваш заказ ожидает получения",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Напоминаем, что ваш заказ будет готов к выдаче в {time} (примерно через 15 минут).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Самовывоз сегодня в {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Бронирование подтверждено – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Бронирование подтверждено",  # EN: Reservation confirmed
    "res_confirmed_badge": "Подтверждено",  # EN: Confirmed
    "res_confirmed_preheader": "Ваш столик ждёт вас: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Ваше бронирование столика было подтверждено мгновенно. До скорой встречи!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Кафе подтвердило ваше бронирование. До скорой встречи!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Вы можете отменить бронирование в своём аккаунте не позднее чем за 30 минут до начала.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Запрос на бронирование отправлен – ожидает подтверждения – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Запрос на бронирование отправлен",  # EN: Reservation request sent
    "res_pending_body": "Ваш запрос на бронирование отправлен в кафе. Мы сообщим вам по электронной почте, как только кафе примет решение.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Дата: {when}",  # EN: Date: {when}
    "res_declined_subject": "Бронирование отклонено – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Ваше бронирование отклонено",  # EN: Your reservation was declined
    "res_declined_body": "К сожалению, кафе не смогло принять ваше бронирование на это время. Пожалуйста, выберите другое время.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Отклонено",  # EN: Declined
    "res_declined_preheader": "Кафе не смогло принять бронирование на это время.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Бронирование отменено – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Ваше бронирование отменено",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Отменено",  # EN: Cancelled
    "res_cancelled_by_client": "Вы отменили это бронирование.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Бронирование было отменено кафе.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Срок действия бронирования истёк — кафе не ответило до назначенной даты.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Напоминание о бронировании – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ваше бронирование скоро начнётся",  # EN: Your reservation is coming up
    "res_reminder_body": "Напоминаем о вашем бронировании столика сегодня в {time} — оно скоро начнётся.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Бронирование сегодня в {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}