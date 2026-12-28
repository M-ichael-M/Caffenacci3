"""Maile — Tatar (Татарча). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Сәлам!",  # EN: Hi!
    "signoff": "Ихтирам белән,\nCaffenacci командасы",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Барлыгы",  # EN: Total
    "auto": "Бу хәбәр автомат рәвештә җибәрелде — зинһар, аңа җавап бирмәгез.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Кафелар, менюлар һәм броньлаулар бер урында",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} {time}",  # EN: {date} at {time}
    "footer_local_time": "Вакыт кафеның җирле вакыты буенча күрсәтелгән.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Кафены карау",  # EN: View the café
    "label_cafe": "Кафе",  # EN: Café
    "label_address": "Адрес",  # EN: Address
    "label_pickup": "Алу вакыты",  # EN: Pickup
    "label_term": "Дата һәм вакыт",  # EN: Date and time
    "label_guests": "Кунаклар",  # EN: Guests
    "label_table": "Өстәл",  # EN: Table
    "label_comment": "Сезнең шәрехегез",  # EN: Your comment
    "label_status": "Статус",  # EN: Status
    "status_awaiting": "Раслауны көтә",  # EN: Awaiting confirmation
    "badge_reminder": "Искәртмә",  # EN: Reminder
    "table_standard": "Стандарт өстәл",  # EN: Standard table
    "table_communal": "Гомуми өстәл",  # EN: Communal table
    "table_special": "Махсус өстәл",  # EN: Special table
    "table_default": "Өстәл",  # EN: Table
    "table_desc": "{type}, {seats} урын",  # EN: {type}, {seats} seats
    "owner_note": "Кафедан хәбәр: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Заказ кабул ителде – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Сезнең заказ үтәлүне көтә",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Рәхмәт! Сезнең заказ кабул ителде һәм кафе тарафыннан әзерләнүне көтә. Түләү урында, заказны алганда башкарыла.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Заказны алу вакытына 30 минут калганчы аккаунтыгызда гамәлдән чыгара аласыз.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Үтәлүне көтә",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Алу {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Заказ үтәлде – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Тәмле булсын!",  # EN: Enjoy!
    "order_completed_body": "Сезнең заказ үтәлде. Рәхмәт, тагын килегез!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Бу заказ өчен без кафеның тугрылык программасына автомат рәвештә {points} балл өстәдек.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Үтәлде",  # EN: Completed
    "order_completed_preheader": "Сезнең заказ үтәлде. Рәхмәт!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Заказ гамәлдән чыгарылды – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Сезнең заказ гамәлдән чыгарылды",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Гамәлдән чыгарылды",  # EN: Cancelled
    "order_cancelled_by_client": "Бу заказны сез гамәлдән чыгардыгыз.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Заказ кафе тарафыннан гамәлдән чыгарылды.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Кафе заказны вакытында үтәмәгәнлектән, ул автомат рәвештә гамәлдән чыгарылды.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Заказны алу турында искәртмә – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Сезнең заказ алуны көтә",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Сезнең заказ {time} сәгатьтә (якынча 15 минуттан) алырга әзер булачагын искәртәбез.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Бүген {time} сәгатьтә алу – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Бронь расланды – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Бронь расланды",  # EN: Reservation confirmed
    "res_confirmed_badge": "Расланды",  # EN: Confirmed
    "res_confirmed_preheader": "Сезнең өстәл көтә: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Сезнең өстәл броне шунда ук расланды. Тиздән очрашырбыз!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Кафе сезнең броньны раслады. Тиздән очрашырбыз!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Броньны башлану вакытына 30 минут калганчы аккаунтыгызда гамәлдән чыгара аласыз.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Бронь җибәрелде – раслауны көтә – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Броньлау соравы җибәрелде",  # EN: Reservation request sent
    "res_pending_body": "Сезнең броньлау соравыгыз кафега җибәрелде. Кафе карар кабул итү белән без сезгә электрон почта аша хәбәр итәрбез.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Дата: {when}",  # EN: Date: {when}
    "res_declined_subject": "Бронь кире кагылды – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Сезнең бронь кире кагылды",  # EN: Your reservation was declined
    "res_declined_body": "Кызганычка каршы, кафе бу вакытка сезнең броньны кабул итә алмады. Зинһар, башка вакыт сайлагыз.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Кире кагылды",  # EN: Declined
    "res_declined_preheader": "Кафе бу вакытка броньны кабул итә алмады.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Бронь гамәлдән чыгарылды – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Сезнең бронь гамәлдән чыгарылды",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Гамәлдән чыгарылды",  # EN: Cancelled
    "res_cancelled_by_client": "Бу броньны сез гамәлдән чыгардыгыз.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Бронь кафе тарафыннан гамәлдән чыгарылды.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Бронь вакыты чыкты — кафе датага кадәр җавап бирмәде.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Бронь турында искәртмә – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Сезнең бронь вакыты якынлаша",  # EN: Your reservation is coming up
    "res_reminder_body": "Бүген {time} сәгатьтәге өстәл броне турында искәртмә — ул тиздән башлана.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Бүген {time} сәгатьтә бронь – {cafe}",  # EN: Reservation today at {time} – {cafe}
}