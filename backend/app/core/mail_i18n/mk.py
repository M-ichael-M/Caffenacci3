"""Maile — Macedonian (Македонски). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Здраво!",  # EN: Hi!
    "signoff": "Со почит,\nТимот на Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Вкупно",  # EN: Total
    "auto": "Оваа порака е испратена автоматски — ве молиме не одговарајте на неа.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Кафулиња, менија и резервации на едно место",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} во {time}",  # EN: {date} at {time}
    "footer_local_time": "Времињата се прикажани по локално време на кафулето.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Погледнете го кафулето",  # EN: View the café
    "label_cafe": "Кафуле",  # EN: Café
    "label_address": "Адреса",  # EN: Address
    "label_pickup": "Подигнување",  # EN: Pickup
    "label_term": "Датум и време",  # EN: Date and time
    "label_guests": "Гости",  # EN: Guests
    "label_table": "Маса",  # EN: Table
    "label_comment": "Ваш коментар",  # EN: Your comment
    "label_status": "Статус",  # EN: Status
    "status_awaiting": "Чека потврда",  # EN: Awaiting confirmation
    "badge_reminder": "Потсетник",  # EN: Reminder
    "table_standard": "Стандардна маса",  # EN: Standard table
    "table_communal": "Заедничка маса",  # EN: Communal table
    "table_special": "Специјална маса",  # EN: Special table
    "table_default": "Маса",  # EN: Table
    "table_desc": "{type}, {seats} места",  # EN: {type}, {seats} seats
    "owner_note": "Порака од кафулето: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Нарачката е примена – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Вашата нарачка чека подготовка",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Ви благодариме! Вашата нарачка е испратена и чека да биде подготвена од кафулето. Плаќањето се врши на лице место, при подигнување.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Можете да ја откажете нарачката на вашата сметка најдоцна до 30 минути пред времето за подигнување.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Чека подготовка",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Подигнување {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Нарачката е завршена – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Уживајте!",  # EN: Enjoy!
    "order_completed_body": "Вашата нарачка е завршена. Ви благодариме и се гледаме повторно!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "За оваа нарачка автоматски додадовме {points} поени во програмата за лојалност на кафулето.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Завршено",  # EN: Completed
    "order_completed_preheader": "Вашата нарачка е завршена. Ви благодариме!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Нарачката е откажана – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Вашата нарачка е откажана",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Откажано",  # EN: Cancelled
    "order_cancelled_by_client": "Ја откажавте оваа нарачка.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Нарачката е откажана од кафулето.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Нарачката е автоматски откажана бидејќи кафулето не ја заврши навреме.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Потсетник за подигнување нарачка – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Вашата нарачка чека за подигнување",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Потсетник дека вашата нарачка е подготвена за подигнување во {time} (за околу 15 минути).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Подигнување денес во {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Резервацијата е потврдена – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Резервацијата е потврдена",  # EN: Reservation confirmed
    "res_confirmed_badge": "Потврдено",  # EN: Confirmed
    "res_confirmed_preheader": "Вашата маса ве чека: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Вашата резервација на маса беше веднаш потврдена. Се гледаме наскоро!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Кафулето ја потврди вашата резервација. Се гледаме наскоро!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Можете да ја откажете резервацијата на вашата сметка најдоцна до 30 минути пред почетокот.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Резервацијата е испратена – чека потврда – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Барањето за резервација е испратено",  # EN: Reservation request sent
    "res_pending_body": "Вашето барање за резервација е испратено до кафулето. Ќе ве известиме преку е-пошта штом кафулето донесе одлука.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Датум: {when}",  # EN: Date: {when}
    "res_declined_subject": "Резервацијата е одбиена – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Вашата резервација е одбиена",  # EN: Your reservation was declined
    "res_declined_body": "За жал, кафулето не можеше да ја прифати вашата резервација за ова време. Ве молиме изберете друго време.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Одбиено",  # EN: Declined
    "res_declined_preheader": "Кафулето не можеше да ја прифати резервацијата за ова време.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Резервацијата е откажана – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Вашата резервација е откажана",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Откажано",  # EN: Cancelled
    "res_cancelled_by_client": "Ја откажавте оваа резервација.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Резервацијата е откажана од кафулето.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Резервацијата истече — кафулето не одговори пред датумот.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Потсетник за резервација – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Вашата резервација наближува",  # EN: Your reservation is coming up
    "res_reminder_body": "Потсетник за вашата резервација на маса денес во {time} — започнува наскоро.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Резервација денес во {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}