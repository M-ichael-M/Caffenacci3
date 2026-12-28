"""Maile — Serbian (Српски). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Здраво!",  # EN: Hi!
    "signoff": "Срдачан поздрав,\nТим Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Укупно",  # EN: Total
    "auto": "Ова порука је послата аутоматски — молимо вас да не одговарате на њу.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Кафићи, менији и резервације на једном месту",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}.",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} у {time}",  # EN: {date} at {time}
    "footer_local_time": "Времена су приказана по локалном времену кафића.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Погледајте кафић",  # EN: View the café
    "label_cafe": "Кафић",  # EN: Café
    "label_address": "Адреса",  # EN: Address
    "label_pickup": "Преузимање",  # EN: Pickup
    "label_term": "Датум и време",  # EN: Date and time
    "label_guests": "Гости",  # EN: Guests
    "label_table": "Сто",  # EN: Table
    "label_comment": "Ваш коментар",  # EN: Your comment
    "label_status": "Статус",  # EN: Status
    "status_awaiting": "Чека на потврду",  # EN: Awaiting confirmation
    "badge_reminder": "Подсетник",  # EN: Reminder
    "table_standard": "Стандардни сто",  # EN: Standard table
    "table_communal": "Заједнички сто",  # EN: Communal table
    "table_special": "Специјални сто",  # EN: Special table
    "table_default": "Сто",  # EN: Table
    "table_desc": "{type}, {seats} места",  # EN: {type}, {seats} seats
    "owner_note": "Порука из кафића: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Поруџбина примљена – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Ваша поруџбина чека на реализацију",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Хвала! Ваша поруџбина је послата и чека да је кафић припреми. Плаћање се врши на лицу места, приликом преузимања.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Поруџбину можете отказати на свом налогу до 30 минута пре времена преузимања.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Чека на реализацију",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Преузимање {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Поруџбина завршена – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Пријатно!",  # EN: Enjoy!
    "order_completed_body": "Ваша поруџбина је завршена. Хвала вам и видимо се поново!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "За ову поруџбину аутоматски смо додали {points} поена у програм лојалности кафића.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Завршено",  # EN: Completed
    "order_completed_preheader": "Ваша поруџбина је завршена. Хвала!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Поруџбина отказана – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Ваша поруџбина је отказана",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Отказано",  # EN: Cancelled
    "order_cancelled_by_client": "Отказали сте ову поруџбину.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Кафић је отказао поруџбину.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Поруџбина је аутоматски отказана јер је кафић није завршио на време.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Подсетник за преузимање поруџбине – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Ваша поруџбина чека на преузимање",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Подсећамо вас да је ваша поруџбина спремна за преузимање у {time} (за око 15 минута).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Преузимање данас у {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Резервација потврђена – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Резервација потврђена",  # EN: Reservation confirmed
    "res_confirmed_badge": "Потврђено",  # EN: Confirmed
    "res_confirmed_preheader": "Ваш сто вас чека: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Ваша резервација стола је одмах потврђена. Видимо се ускоро!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Кафић је потврдио вашу резервацију. Видимо се ускоро!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Резервацију можете отказати на свом налогу до 30 минута пре почетка.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Резервација послата – чека на потврду – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Захтев за резервацију послат",  # EN: Reservation request sent
    "res_pending_body": "Ваш захтев за резервацију је послат кафићу. Обавестићемо вас путем е-поште чим кафић донесе одлуку.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Датум: {when}",  # EN: Date: {when}
    "res_declined_subject": "Резервација одбијена – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Ваша резервација је одбијена",  # EN: Your reservation was declined
    "res_declined_body": "Нажалост, кафић није могао да прихвати вашу резервацију за ово време. Молимо вас да изаберете други термин.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Одбијено",  # EN: Declined
    "res_declined_preheader": "Кафић није могао да прихвати резервацију за ово време.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Резервација отказана – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Ваша резервација је отказана",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Отказано",  # EN: Cancelled
    "res_cancelled_by_client": "Отказали сте ову резервацију.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Кафић је отказао резервацију.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Резервација је истекла — кафић није одговорио пре термина.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Подсетник за резервацију – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ваша резервација се приближава",  # EN: Your reservation is coming up
    "res_reminder_body": "Подсетник за вашу резервацију стола данас у {time} — ускоро почиње.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Резервација данас у {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}