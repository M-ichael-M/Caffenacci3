"""Maile — Turkish (Türkçe). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Merhaba!",  # EN: Hi!
    "signoff": "Saygılarımızla,\nCaffenacci ekibi",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Toplam",  # EN: Total
    "auto": "Bu mesaj otomatik olarak gönderilmiştir — lütfen yanıtlamayın.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafeler, menüler ve rezervasyonlar tek bir yerde",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} saat {time}",  # EN: {date} at {time}
    "footer_local_time": "Saatler kafenin yerel saatine göre gösterilmektedir.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Kafeyi görüntüle",  # EN: View the café
    "label_cafe": "Kafe",  # EN: Café
    "label_address": "Adres",  # EN: Address
    "label_pickup": "Teslim alma",  # EN: Pickup
    "label_term": "Tarih ve saat",  # EN: Date and time
    "label_guests": "Misafirler",  # EN: Guests
    "label_table": "Masa",  # EN: Table
    "label_comment": "Yorumunuz",  # EN: Your comment
    "label_status": "Durum",  # EN: Status
    "status_awaiting": "Onay bekliyor",  # EN: Awaiting confirmation
    "badge_reminder": "Hatırlatma",  # EN: Reminder
    "table_standard": "Standart masa",  # EN: Standard table
    "table_communal": "Ortak masa",  # EN: Communal table
    "table_special": "Özel masa",  # EN: Special table
    "table_default": "Masa",  # EN: Table
    "table_desc": "{type}, {seats} kişilik",  # EN: {type}, {seats} seats
    "owner_note": "Kafeden mesaj: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Sipariş alındı – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Siparişiniz hazırlanmayı bekliyor",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Teşekkürler! Siparişiniz alındı ve kafe tarafından hazırlanmayı bekliyor. Ödeme teslim alırken yerinde yapılır.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Siparişi teslim alma saatinden 30 dakika öncesine kadar hesabınızdan iptal edebilirsiniz.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Hazırlanmayı bekliyor",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Teslim alma {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Sipariş tamamlandı – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Afiyet olsun!",  # EN: Enjoy!
    "order_completed_body": "Siparişiniz tamamlandı. Teşekkür ederiz, tekrar bekleriz!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Bu sipariş için kafenin sadakat programına otomatik olarak {points} puan ekledik.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Tamamlandı",  # EN: Completed
    "order_completed_preheader": "Siparişiniz tamamlandı. Teşekkürler!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Sipariş iptal edildi – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Siparişiniz iptal edildi",  # EN: Your order has been cancelled
    "order_cancelled_badge": "İptal edildi",  # EN: Cancelled
    "order_cancelled_by_client": "Bu siparişi siz iptal ettiniz.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Sipariş kafe tarafından iptal edildi.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Kafe siparişi zamanında tamamlamadığı için sipariş otomatik olarak iptal edildi.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Sipariş teslim alma hatırlatması – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Siparişiniz teslim alınmayı bekliyor",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Siparişinizin saat {time} itibarıyla (yaklaşık 15 dakika içinde) teslim alınmaya hazır olduğunu hatırlatırız.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Bugün saat {time} teslim alma – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Rezervasyon onaylandı – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Rezervasyon onaylandı",  # EN: Reservation confirmed
    "res_confirmed_badge": "Onaylandı",  # EN: Confirmed
    "res_confirmed_preheader": "Masanız hazır: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Masa rezervasyonunuz hemen onaylandı. Yakında görüşmek üzere!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafe rezervasyonunuzu onayladı. Yakında görüşmek üzere!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Rezervasyonu başlangıç saatinden 30 dakika öncesine kadar hesabınızdan iptal edebilirsiniz.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Rezervasyon gönderildi – onay bekliyor – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Rezervasyon talebi gönderildi",  # EN: Reservation request sent
    "res_pending_body": "Rezervasyon talebiniz kafeye gönderildi. Kafe karar verdiğinde size e-posta ile bilgi vereceğiz.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Tarih: {when}",  # EN: Date: {when}
    "res_declined_subject": "Rezervasyon reddedildi – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Rezervasyonunuz reddedildi",  # EN: Your reservation was declined
    "res_declined_body": "Ne yazık ki kafe bu saat için rezervasyonunuzu kabul edemedi. Lütfen başka bir saat seçin.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Reddedildi",  # EN: Declined
    "res_declined_preheader": "Kafe bu saat için rezervasyonu kabul edemedi.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Rezervasyon iptal edildi – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Rezervasyonunuz iptal edildi",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "İptal edildi",  # EN: Cancelled
    "res_cancelled_by_client": "Bu rezervasyonu siz iptal ettiniz.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Rezervasyon kafe tarafından iptal edildi.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Rezervasyonun süresi doldu — kafe tarihten önce yanıt vermedi.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Rezervasyon hatırlatması – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Rezervasyon saatiniz yaklaşıyor",  # EN: Your reservation is coming up
    "res_reminder_body": "Bugün saat {time} için yaptığınız masa rezervasyonunu hatırlatırız — yakında başlıyor.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Bugün saat {time} rezervasyon – {cafe}",  # EN: Reservation today at {time} – {cafe}
}