"""Maile — Uzbek (O‘zbekcha). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Salom!",  # EN: Hi!
    "signoff": "Hurmat bilan,\nCaffenacci jamoasi",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Jami",  # EN: Total
    "auto": "Bu xabar avtomatik ravishda yuborilgan — iltimos, unga javob bermang.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Qahvaxonalar, menyular va band qilishlar bir joyda",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} soat {time} da",  # EN: {date} at {time}
    "footer_local_time": "Vaqt qahvaxonaning mahalliy vaqti bo‘yicha ko‘rsatilgan.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Qahvaxonani ko‘rish",  # EN: View the café
    "label_cafe": "Qahvaxona",  # EN: Café
    "label_address": "Manzil",  # EN: Address
    "label_pickup": "Olib ketish",  # EN: Pickup
    "label_term": "Sana va vaqt",  # EN: Date and time
    "label_guests": "Mehmonlar",  # EN: Guests
    "label_table": "Stol",  # EN: Table
    "label_comment": "Sizning izohingiz",  # EN: Your comment
    "label_status": "Holat",  # EN: Status
    "status_awaiting": "Tasdiqlash kutilmoqda",  # EN: Awaiting confirmation
    "badge_reminder": "Eslatma",  # EN: Reminder
    "table_standard": "Oddiy stol",  # EN: Standard table
    "table_communal": "Umumiy stol",  # EN: Communal table
    "table_special": "Maxsus stol",  # EN: Special table
    "table_default": "Stol",  # EN: Table
    "table_desc": "{type}, {seats} ta o‘rin",  # EN: {type}, {seats} seats
    "owner_note": "Qahvaxonadan xabar: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Buyurtma qabul qilindi – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Buyurtmangiz bajarilishini kutmoqda",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Rahmat! Buyurtmangiz joylashtirildi va qahvaxona tomonidan tayyorlanishini kutmoqda. To‘lov joyida, buyurtmani olib ketish paytida amalga oshiriladi.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Buyurtmani olib ketish vaqtidan 30 daqiqa oldin hisobingizda bekor qilishingiz mumkin.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Bajarilishi kutilmoqda",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Olib ketish {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Buyurtma bajarildi – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Yoqimli ishtaha!",  # EN: Enjoy!
    "order_completed_body": "Buyurtmangiz bajarildi. Rahmat va yana kutib qolamiz!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Ushbu buyurtma uchun qahvaxonaning sodiqlik dasturiga avtomatik ravishda {points} ball qo‘shdik.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Bajarildi",  # EN: Completed
    "order_completed_preheader": "Buyurtmangiz bajarildi. Rahmat!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Buyurtma bekor qilindi – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Buyurtmangiz bekor qilindi",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Bekor qilindi",  # EN: Cancelled
    "order_cancelled_by_client": "Siz ushbu buyurtmani bekor qildingiz.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Buyurtma qahvaxona tomonidan bekor qilindi.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Qahvaxona o‘z vaqtida bajarmaganligi sababli buyurtma avtomatik ravishda bekor qilindi.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Buyurtmani olib ketish eslatmasi – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Buyurtmangiz olib ketilishini kutmoqda",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Buyurtmangiz soat {time} da (taxminan 15 daqiqadan so‘ng) olib ketishga tayyor bo‘lishini eslatib o‘tamiz.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Bugun soat {time} da olib ketish – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Band qilish tasdiqlandi – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Band qilish tasdiqlandi",  # EN: Reservation confirmed
    "res_confirmed_badge": "Tasdiqlandi",  # EN: Confirmed
    "res_confirmed_preheader": "Stolingiz sizni kutmoqda: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Stol band qilish so‘rovingiz darhol tasdiqlandi. Tez orada ko‘rishguncha!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Qahvaxona band qilish so‘rovingizni tasdiqladi. Tez orada ko‘rishguncha!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Band qilishni boshlanish vaqtidan 30 daqiqa oldin hisobingizda bekor qilishingiz mumkin.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Band qilish yuborildi – tasdiqlash kutilmoqda – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Band qilish so‘rovi yuborildi",  # EN: Reservation request sent
    "res_pending_body": "Band qilish so‘rovingiz qahvaxonaga yuborildi. Qahvaxona qaror qabul qilishi bilan sizga elektron pochta orqali xabar beramiz.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Sana: {when}",  # EN: Date: {when}
    "res_declined_subject": "Band qilish rad etildi – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Band qilish so‘rovingiz rad etildi",  # EN: Your reservation was declined
    "res_declined_body": "Afsuski, qahvaxona ushbu vaqt uchun band qilish so‘rovingizni qabul qila olmadi. Iltimos, boshqa vaqtni tanlang.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Rad etildi",  # EN: Declined
    "res_declined_preheader": "Qahvaxona ushbu vaqt uchun band qilishni qabul qila olmadi.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Band qilish bekor qilindi – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Band qilish so‘rovingiz bekor qilindi",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Bekor qilindi",  # EN: Cancelled
    "res_cancelled_by_client": "Siz ushbu band qilishni bekor qildingiz.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Band qilish qahvaxona tomonidan bekor qilindi.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Band qilish muddati tugadi — qahvaxona belgilangan sanadan oldin javob bermadi.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Band qilish eslatmasi – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Band qilingan vaqtingiz yaqinlashmoqda",  # EN: Your reservation is coming up
    "res_reminder_body": "Bugun soat {time} dagi stol band qilish haqida eslatma — u tez orada boshlanadi.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Bugun soat {time} da band qilish – {cafe}",  # EN: Reservation today at {time} – {cafe}
}