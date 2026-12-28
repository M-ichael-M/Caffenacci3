"""Maile — Kazakh (Қазақ тілі). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Сәлеметсіз бе!",  # EN: Hi!
    "signoff": "Құрметпен,\nCaffenacci командасы",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Барлығы",  # EN: Total
    "auto": "Бұл хабарлама автоматты түрде жіберілді — оған жауап бермеуіңізді сұраймыз.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Кафелер, мәзірлер және брондау — барлығы бір жерде",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date}, сағат {time}",  # EN: {date} at {time}
    "footer_local_time": "Уақыт кафенің жергілікті уақыты бойынша көрсетілген.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Кафені көру",  # EN: View the café
    "label_cafe": "Кафе",  # EN: Café
    "label_address": "Мекенжай",  # EN: Address
    "label_pickup": "Алып кету",  # EN: Pickup
    "label_term": "Күні мен уақыты",  # EN: Date and time
    "label_guests": "Қонақтар",  # EN: Guests
    "label_table": "Үстел",  # EN: Table
    "label_comment": "Сіздің пікіріңіз",  # EN: Your comment
    "label_status": "Мәртебесі",  # EN: Status
    "status_awaiting": "Растауды күтуде",  # EN: Awaiting confirmation
    "badge_reminder": "Еске салу",  # EN: Reminder
    "table_standard": "Стандартты үстел",  # EN: Standard table
    "table_communal": "Ортақ үстел",  # EN: Communal table
    "table_special": "Арнайы үстел",  # EN: Special table
    "table_default": "Үстел",  # EN: Table
    "table_desc": "{type}, {seats} орын",  # EN: {type}, {seats} seats
    "owner_note": "Кафеден хабарлама: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Тапсырыс қабылданды – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Тапсырысыңыз орындалуын күтуде",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Рахмет! Тапсырысыңыз орналастырылды және кафеде дайындалуын күтуде. Төлем орнында, тапсырысты алып кету кезінде жасалады.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Тапсырысты алып кету уақытынан 30 минут бұрын аккаунтыңыздан бас тарта аласыз.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Орындалуын күтуде",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Алып кету: {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Тапсырыс орындалды – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Асыңыз дәмді болсын!",  # EN: Enjoy!
    "order_completed_body": "Тапсырысыңыз орындалды. Рахмет, қайта келіңіз!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Осы тапсырыс үшін кафенің адалдық бағдарламасына автоматты түрде {points} ұпай қосылды.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Орындалды",  # EN: Completed
    "order_completed_preheader": "Тапсырысыңыз орындалды. Рахмет!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Тапсырыс жойылды – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Тапсырысыңыз жойылды",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Жойылды",  # EN: Cancelled
    "order_cancelled_by_client": "Сіз бұл тапсырысты жойдыңыз.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Тапсырысты кафе жойды.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Кафе тапсырысты уақытында орындамағандықтан, ол автоматты түрде жойылды.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Тапсырысты алып кету туралы еске салу – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Тапсырысыңыз алып кетуді күтуде",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Тапсырысыңыз сағат {time}-де алып кетуге дайын болатынын еске саламыз (шамамен 15 минуттан кейін).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Бүгін сағат {time}-де алып кету – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Бронь расталды – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Бронь расталды",  # EN: Reservation confirmed
    "res_confirmed_badge": "Расталды",  # EN: Confirmed
    "res_confirmed_preheader": "Үстеліңіз сізді күтуде: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Үстел броныңыз бірден расталды. Жақында кездескенше!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Кафе броныңызды растады. Жақында кездескенше!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Броньды басталу уақытынан 30 минут бұрын аккаунтыңыздан жоя аласыз.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Бронь жіберілді – растауды күтуде – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Брондау сұрауы жіберілді",  # EN: Reservation request sent
    "res_pending_body": "Брондау сұрауыңыз кафеге жіберілді. Кафе шешім қабылдаған соң сізге электрондық пошта арқылы хабарлаймыз.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Күні: {when}",  # EN: Date: {when}
    "res_declined_subject": "Бронь қабылданбады – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Броныңыз қабылданбады",  # EN: Your reservation was declined
    "res_declined_body": "Өкінішке орай, кафе бұл уақытқа броныңызды қабылдай алмады. Басқа уақытты таңдауыңызды сұраймыз.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Қабылданбады",  # EN: Declined
    "res_declined_preheader": "Кафе бұл уақытқа броньды қабылдай алмады.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Бронь жойылды – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Броныңыз жойылды",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Жойылды",  # EN: Cancelled
    "res_cancelled_by_client": "Сіз бұл броньды жойдыңыз.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Броньды кафе жойды.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Бронь мерзімі өтіп кетті — кафе белгіленген күнге дейін жауап бермеді.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Бронь туралы еске салу – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Бронь уақыты жақындап қалды",  # EN: Your reservation is coming up
    "res_reminder_body": "Бүгін сағат {time}-де үстел броныңыз бар екенін еске саламыз — ол жақында басталады.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Бүгін сағат {time}-де бронь – {cafe}",  # EN: Reservation today at {time} – {cafe}
}