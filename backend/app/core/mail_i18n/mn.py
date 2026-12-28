"""Maile — Mongolian (Монгол). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Сайн байна уу!",  # EN: Hi!
    "signoff": "Хүндэтгэсэн,\nCaffenacci баг",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Нийт",  # EN: Total
    "auto": "Энэхүү зурвас автоматаар илгээгдсэн тул хариу бичихгүй байхыг хүсье.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Кафе, цэс болон ширээ захиалгыг нэг дороос",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}.{m}.{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} {time} цагт",  # EN: {date} at {time}
    "footer_local_time": "Цагуудыг кафены орон нутгийн цагаар харуулж байна.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Кафег үзэх",  # EN: View the café
    "label_cafe": "Кафе",  # EN: Café
    "label_address": "Хаяг",  # EN: Address
    "label_pickup": "Очиж авах",  # EN: Pickup
    "label_term": "Огноо ба цаг",  # EN: Date and time
    "label_guests": "Зочид",  # EN: Guests
    "label_table": "Ширээ",  # EN: Table
    "label_comment": "Таны сэтгэгдэл",  # EN: Your comment
    "label_status": "Төлөв",  # EN: Status
    "status_awaiting": "Баталгаажуулалт хүлээж байна",  # EN: Awaiting confirmation
    "badge_reminder": "Сануулга",  # EN: Reminder
    "table_standard": "Энгийн ширээ",  # EN: Standard table
    "table_communal": "Дундын ширээ",  # EN: Communal table
    "table_special": "Тусгай ширээ",  # EN: Special table
    "table_default": "Ширээ",  # EN: Table
    "table_desc": "{type}, {seats} суудалтай",  # EN: {type}, {seats} seats
    "owner_note": "Кафегаас ирсэн зурвас: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Захиалга хүлээн авлаа – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Таны захиалга бэлтгэгдэхийг хүлээж байна",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Баярлалаа! Таны захиалга амжилттай бүртгэгдсэн бөгөөд кафе бэлтгэхийг хүлээж байна. Төлбөрийг захиалгаа очиж авахдаа газар дээр нь төлнө.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Та очиж авах цагаас 30 минутын өмнө өөрийн бүртгэлээс захиалгаа цуцлах боломжтой.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Бэлтгэгдэхийг хүлээж байна",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Очиж авах {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Захиалга биеллээ – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Сайхан хооллоорой!",  # EN: Enjoy!
    "order_completed_body": "Таны захиалга биеллээ. Баярлалаа, дахин уулзъя!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Энэхүү захиалгад бид кафены лоялти хөтөлбөрт автоматаар {points} оноо нэмлээ.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Биелсэн",  # EN: Completed
    "order_completed_preheader": "Таны захиалга биеллээ. Баярлалаа!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Захиалга цуцлагдлаа – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Таны захиалга цуцлагдлаа",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Цуцлагдсан",  # EN: Cancelled
    "order_cancelled_by_client": "Та энэ захиалгыг цуцалсан байна.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Захиалгыг кафе цуцалсан байна.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Кафе хугацаанд нь биелүүлээгүй тул захиалга автоматаар цуцлагдлаа.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Захиалга очиж авах сануулга – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Таны захиалга очиж авахад бэлэн болж байна",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Таны захиалга {time} цагт (ойролцоогоор 15 минутын дараа) авахад бэлэн болохыг сануулж байна.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Өнөөдөр {time} цагт очиж авна – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Захиалга баталгаажлаа – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Захиалга баталгаажлаа",  # EN: Reservation confirmed
    "res_confirmed_badge": "Баталгаажсан",  # EN: Confirmed
    "res_confirmed_preheader": "Таны ширээ хүлээж байна: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Таны ширээний захиалга шууд баталгаажлаа. Удахгүй уулзъя!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Кафе таны захиалгыг баталгаажууллаа. Удахгүй уулзъя!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Та эхлэх цагаас 30 минутын өмнө өөрийн бүртгэлээс захиалгаа цуцлах боломжтой.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Захиалга илгээгдлээ – баталгаажуулалт хүлээж байна – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Захиалгын хүсэлт илгээгдлээ",  # EN: Reservation request sent
    "res_pending_body": "Таны захиалгын хүсэлт кафе руу илгээгдлээ. Кафе шийдвэр гаргамагц бид танд имэйлээр мэдэгдэх болно.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Огноо: {when}",  # EN: Date: {when}
    "res_declined_subject": "Захиалгаас татгалзлаа – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Таны захиалгаас татгалзлаа",  # EN: Your reservation was declined
    "res_declined_body": "Харамсалтай нь кафе энэ цагт таны захиалгыг хүлээн авах боломжгүй байна. Өөр цаг сонгоно уу.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Татгалзсан",  # EN: Declined
    "res_declined_preheader": "Кафе энэ цагт захиалгыг хүлээн авах боломжгүй байна.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Захиалга цуцлагдлаа – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Таны захиалга цуцлагдлаа",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Цуцлагдсан",  # EN: Cancelled
    "res_cancelled_by_client": "Та энэ захиалгыг цуцалсан байна.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Захиалгыг кафе цуцалсан байна.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Захиалгын хугацаа дууссан — кафе товлосон өдрөөс өмнө хариу өгөөгүй байна.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Захиалгын сануулга – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Таны захиалгын цаг дөхөж байна",  # EN: Your reservation is coming up
    "res_reminder_body": "Өнөөдөр {time} цагт хийсэн ширээний захиалгыг тань сануулж байна — удахгүй эхлэх гэж байна.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Өнөөдөр {time} цагт захиалгатай – {cafe}",  # EN: Reservation today at {time} – {cafe}
}