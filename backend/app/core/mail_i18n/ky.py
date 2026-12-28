"""Maile — Kyrgyz (Кыргызча). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Саламатсызбы!",  # EN: Hi!
    "signoff": "Урматтоо менен,\nCaffenacci командасы",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Жалпы",  # EN: Total
    "auto": "Бул билдирүү автоматтык түрдө жөнөтүлдү — ага жооп бербеңиз.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Кафелер, менюлар жана ээлөөлөр бир жерде",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date}, саат {time}",  # EN: {date} at {time}
    "footer_local_time": "Убакыт кафенун жергиликтүү убактысы боюнча көрсөтүлгөн.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Кафени көрүү",  # EN: View the café
    "label_cafe": "Кафе",  # EN: Café
    "label_address": "Дарек",  # EN: Address
    "label_pickup": "Алып кетүү",  # EN: Pickup
    "label_term": "Күнү жана убактысы",  # EN: Date and time
    "label_guests": "Коноктор",  # EN: Guests
    "label_table": "Үстөл",  # EN: Table
    "label_comment": "Сиздин пикириңиз",  # EN: Your comment
    "label_status": "Абалы",  # EN: Status
    "status_awaiting": "Ырастоону күтүүдө",  # EN: Awaiting confirmation
    "badge_reminder": "Эскертүү",  # EN: Reminder
    "table_standard": "Стандарттык үстөл",  # EN: Standard table
    "table_communal": "Жалпы үстөл",  # EN: Communal table
    "table_special": "Атайын үстөл",  # EN: Special table
    "table_default": "Үстөл",  # EN: Table
    "table_desc": "{type}, {seats} орун",  # EN: {type}, {seats} seats
    "owner_note": "Кафеден билдирүү: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Буйрутма кабыл алынды – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Буйрутмаңыз аткарылышын күтүүдө",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Рахмат! Буйрутмаңыз жайгаштырылды жана кафеде даярдалышын күтүүдө. Төлөм жеринде, буйрутманы алып кетүү учурунда жүргүзүлөт.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Буйрутманы алып кетүү убактысынан 30 мүнөт мурун аккаунтуңуздан жокко чыгара аласыз.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Аткарылышын күтүүдө",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Алып кетүү: {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Буйрутма аткарылды – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Тамагыңыз таттуу болсун!",  # EN: Enjoy!
    "order_completed_body": "Буйрутмаңыз аткарылды. Рахмат, кайра келиңиз!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Бул буйрутма үчүн кафенун лоялдуулук программасына автоматтык түрдө {points} упай коштук.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Аткарылды",  # EN: Completed
    "order_completed_preheader": "Буйрутмаңыз аткарылды. Рахмат!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Буйрутма жокко чыгарылды – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Буйрутмаңыз жокко чыгарылды",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Жокко чыгарылды",  # EN: Cancelled
    "order_cancelled_by_client": "Сиз бул буйрутманы жокко чыгардыңыз.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Буйрутманы кафе жокко чыгарды.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Кафе буйрутманы өз убагында аткарбагандыктан, ал автоматтык түрдө жокко чыгарылды.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Буйрутманы алып кетүү тууралуу эскертүү – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Буйрутмаңыз алып кетүүнү күтүүдө",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Буйрутмаңыз саат {time}те алып кетүүгө даяр болорун эскертебиз (болжол менен 15 мүнөттөн кийин).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Бүгүн саат {time}те алып кетүү – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Ээлөө ырасталды – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Ээлөө ырасталды",  # EN: Reservation confirmed
    "res_confirmed_badge": "Ырасталды",  # EN: Confirmed
    "res_confirmed_preheader": "Үстөлүңүз сизди күтүүдө: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Үстөл ээлөөңүз дароо ырасталды. Жакында көрүшкөнчө!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Кафе ээлөөңүздү ырастады. Жакында көрүшкөнчө!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Ээлөөнү башталуу убактысынан 30 мүнөт мурун аккаунтуңуздан жокко чыгара аласыз.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Ээлөө жөнөтүлдү – ырастоону күтүүдө – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Ээлөө өтүнүчү жөнөтүлдү",  # EN: Reservation request sent
    "res_pending_body": "Ээлөө өтүнүчүңүз кафеге жөнөтүлдү. Кафе чечим кабыл алгандан кийин сизге электрондук почта аркылуу кабарлайбыз.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Күнү: {when}",  # EN: Date: {when}
    "res_declined_subject": "Ээлөө четке кагылды – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Ээлөөңүз четке кагылды",  # EN: Your reservation was declined
    "res_declined_body": "Тилекке каршы, кафе бул убакытка ээлөөңүздү кабыл ала алган жок. Сураныч, башка убакытты тандаңыз.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Четке кагылды",  # EN: Declined
    "res_declined_preheader": "Кафе бул убакытка ээлөөнү кабыл ала алган жок.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Ээлөө жокко чыгарылды – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Ээлөөңүз жокко чыгарылды",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Жокко чыгарылды",  # EN: Cancelled
    "res_cancelled_by_client": "Сиз бул ээлөөнү жокко чыгардыңыз.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Ээлөөнү кафе жокко чыгарды.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Ээлөөнүн мөөнөтү бүттү — кафе белгиленген күнгө чейин жооп берген жок.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Ээлөө тууралуу эскертүү – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ээлөө убактысы жакындап калды",  # EN: Your reservation is coming up
    "res_reminder_body": "Бүгүн саат {time}те үстөл ээлөөңүз бар экенин эскертебиз — ал жакында башталат.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Бүгүн саат {time}те ээлөө – {cafe}",  # EN: Reservation today at {time} – {cafe}
}