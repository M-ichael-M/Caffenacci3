"""Maile — Armenian (Հայերեն). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Բարև!",  # EN: Hi!
    "signoff": "Հարգանքներով՝\nCaffenacci-ի թիմ",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Ընդամենը",  # EN: Total
    "auto": "Այս նամակն ուղարկվել է ավտոմատ կերպով — խնդրում ենք չպատասխանել դրան:",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Սրճարաններ, մենյուներ և ամրագրումներ մեկ տեղում",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date}, ժամը {time}",  # EN: {date} at {time}
    "footer_local_time": "Ժամերը ցուցադրվում են սրճարանի տեղական ժամանակով:",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Դիտել սրճարանը",  # EN: View the café
    "label_cafe": "Սրճարան",  # EN: Café
    "label_address": "Հասցե",  # EN: Address
    "label_pickup": "Ինքնադուրսբերում",  # EN: Pickup
    "label_term": "Ամսաթիվ և ժամ",  # EN: Date and time
    "label_guests": "Հյուրեր",  # EN: Guests
    "label_table": "Սեղան",  # EN: Table
    "label_comment": "Ձեր մեկնաբանությունը",  # EN: Your comment
    "label_status": "Կարգավիճակ",  # EN: Status
    "status_awaiting": "Սպասում է հաստատման",  # EN: Awaiting confirmation
    "badge_reminder": "Հիշեցում",  # EN: Reminder
    "table_standard": "Ստանդարտ սեղան",  # EN: Standard table
    "table_communal": "Ընդհանուր սեղան",  # EN: Communal table
    "table_special": "Հատուկ սեղան",  # EN: Special table
    "table_default": "Սեղան",  # EN: Table
    "table_desc": "{type}, {seats} նստատեղ",  # EN: {type}, {seats} seats
    "owner_note": "Հաղորդագրություն սրճարանից՝ {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Պատվերը ստացված է – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Ձեր պատվերը սպասում է պատրաստման",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Շնորհակալություն: Ձեր պատվերը գրանցված է և սպասում է պատրաստման սրճարանում: Վճարումը կատարվում է տեղում՝ պատվերը վերցնելիս:",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Դուք կարող եք չեղարկել պատվերը Ձեր հաշվում մինչև վերցնելու ժամից 30 րոպե առաջ:",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Սպասում է պատրաստման",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Վերցնել՝ {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Պատվերն ավարտված է – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Բարի ախորժակ!",  # EN: Enjoy!
    "order_completed_body": "Ձեր պատվերն ավարտված է: Շնորհակալություն և կրկին կհանդիպենք:",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Այս պատվերի համար մենք ավտոմատ կերպով ավելացրել ենք {points} միավոր սրճարանի հավատարմության ծրագրին:",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Ավարտված",  # EN: Completed
    "order_completed_preheader": "Ձեր պատվերն ավարտված է: Շնորհակալություն:",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Պատվերը չեղարկվել է – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Ձեր պատվերը չեղարկվել է",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Չեղարկված",  # EN: Cancelled
    "order_cancelled_by_client": "Դուք չեղարկել եք այս պատվերը:",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Պատվերը չեղարկվել է սրճարանի կողմից:",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Պատվերը չեղարկվել է ավտոմատ կերպով, քանի որ սրճարանը չի ավարտել այն ժամանակին:",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Պատվերը վերցնելու հիշեցում – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Ձեր պատվերը սպասում է Ձեզ",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Հիշեցում, որ Ձեր պատվերը պատրաստ կլինի վերցնելու ժամը {time}-ին (մոտ 15 րոպեից):",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Վերցնել այսօր՝ ժամը {time}-ին – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Ամրագրումը հաստատված է – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Ամրագրումը հաստատված է",  # EN: Reservation confirmed
    "res_confirmed_badge": "Հաստատված",  # EN: Confirmed
    "res_confirmed_preheader": "Ձեր սեղանը սպասում է՝ {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Ձեր սեղանի ամրագրումը հաստատվել է անմիջապես: Մինչ շուտ!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Սրճարանը հաստատել է Ձեր ամրագրումը: Մինչ շուտ!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Դուք կարող եք չեղարկել ամրագրումը Ձեր հաշվում մինչև սկսելու ժամից 30 րոպե առաջ:",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Ամրագրման հարցումն ուղարկված է – սպասում է հաստատման – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Ամրագրման հարցումն ուղարկված է",  # EN: Reservation request sent
    "res_pending_body": "Ձեր ամրագրման հարցումն ուղարկվել է սրճարանին: Մենք Ձեզ կտեղեկացնենք էլ. փոստով, հենց որ սրճարանը որոշում կայացնի:",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Ամսաթիվ՝ {when}",  # EN: Date: {when}
    "res_declined_subject": "Ամրագրումը մերժվել է – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Ձեր ամրագրումը մերժվել է",  # EN: Your reservation was declined
    "res_declined_body": "Ցավոք, սրճարանը չի կարողացել ընդունել Ձեր ամրագրումը այս ժամի համար: Խնդրում ենք ընտրել այլ ժամ:",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Մերժված",  # EN: Declined
    "res_declined_preheader": "Սրճարանը չի կարողացել ընդունել ամրագրումը այս ժամի համար:",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Ամրագրումը չեղարկվել է – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Ձեր ամրագրումը չեղարկվել է",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Չեղարկված",  # EN: Cancelled
    "res_cancelled_by_client": "Դուք չեղարկել եք այս ամրագրումը:",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Ամրագրումը չեղարկվել է սրճարանի կողմից:",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Ամրագրման ժամկետը սպառվել է — սրճարանը չի պատասխանել մինչև նշված ամսաթիվը:",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Ամրագրման հիշեցում – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Ձեր ամրագրումը մոտենում է",  # EN: Your reservation is coming up
    "res_reminder_body": "Հիշեցում այսօր ժամը {time}-ին Ձեր սեղանի ամրագրման մասին — այն շուտով կսկսվի:",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Ամրագրում այսօր՝ ժամը {time}-ին – {cafe}",  # EN: Reservation today at {time} – {cafe}
}