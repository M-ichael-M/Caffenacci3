"""Maile — Urdu (اردو). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "السلام علیکم!",  # EN: Hi!
    "signoff": "نیک تمناؤں کے ساتھ،\nCaffenacci ٹیم",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "کل رقم",  # EN: Total
    "auto": "یہ پیغام خودکار طور پر بھیجا گیا ہے — براہ کرم اس کا جواب نہ دیں۔",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "کیفے، مینو اور ریزرویشن ایک ہی جگہ",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}-{m}-{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} کو {time} بجے",  # EN: {date} at {time}
    "footer_local_time": "اوقات کیفے کے مقامی وقت کے مطابق دکھائے گئے ہیں۔",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "کیفے دیکھیں",  # EN: View the café
    "label_cafe": "کیفے",  # EN: Café
    "label_address": "پتہ",  # EN: Address
    "label_pickup": "پک اپ",  # EN: Pickup
    "label_term": "تاریخ اور وقت",  # EN: Date and time
    "label_guests": "مہمان",  # EN: Guests
    "label_table": "میز",  # EN: Table
    "label_comment": "آپ کا تبصرہ",  # EN: Your comment
    "label_status": "حیثیت",  # EN: Status
    "status_awaiting": "تصدیق کا انتظار ہے",  # EN: Awaiting confirmation
    "badge_reminder": "یاد دہانی",  # EN: Reminder
    "table_standard": "معیاری میز",  # EN: Standard table
    "table_communal": "مشترکہ میز",  # EN: Communal table
    "table_special": "خصوصی میز",  # EN: Special table
    "table_default": "میز",  # EN: Table
    "table_desc": "{type}، {seats} نشستیں",  # EN: {type}, {seats} seats
    "owner_note": "کیفے کی طرف سے پیغام: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "آرڈر موصول ہو گیا – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "آپ کا آرڈر تکمیل کا منتظر ہے",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "شکریہ! آپ کا آرڈر درج ہو گیا ہے اور کیفے کی جانب سے تیاری کا منتظر ہے۔ ادائیگی موقع پر، پک اپ کے وقت کی جائے گی۔",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "آپ پک اپ کے وقت سے 30 منٹ پہلے تک اپنے اکاؤنٹ میں آرڈر منسوخ کر سکتے ہیں۔",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "تکمیل کا منتظر",  # EN: Awaiting fulfilment
    "order_pending_preheader": "پک اپ {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "آرڈر مکمل ہو گیا – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "نوشِ جان!",  # EN: Enjoy!
    "order_completed_body": "آپ کا آرڈر مکمل ہو گیا ہے۔ شکریہ اور پھر ملاقات ہوگی!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "اس آرڈر پر ہم نے کیفے کے لائلٹی پروگرام میں خودکار طور پر {points} پوائنٹس شامل کر دیے ہیں۔",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "مکمل",  # EN: Completed
    "order_completed_preheader": "آپ کا آرڈر مکمل ہو گیا ہے۔ شکریہ!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "آرڈر منسوخ کر دیا گیا – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "آپ کا آرڈر منسوخ کر دیا گیا ہے",  # EN: Your order has been cancelled
    "order_cancelled_badge": "منسوخ",  # EN: Cancelled
    "order_cancelled_by_client": "آپ نے یہ آرڈر منسوخ کر دیا ہے۔",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "یہ آرڈر کیفے کی جانب سے منسوخ کر دیا گیا ہے۔",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "آرڈر خودکار طور پر منسوخ ہو گیا کیونکہ کیفے نے اسے وقت پر مکمل نہیں کیا۔",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "آرڈر پک اپ کی یاد دہانی – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "آپ کا آرڈر پک اپ کے لیے تیار ہے",  # EN: Your order is waiting for pickup
    "order_reminder_body": "یاد دہانی کہ آپ کا آرڈر {time} بجے (تقریباً 15 منٹ میں) پک اپ کے لیے تیار ہوگا۔",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "آج {time} بجے پک اپ – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ریزرویشن کی تصدیق ہو گئی – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ریزرویشن کی تصدیق ہو گئی",  # EN: Reservation confirmed
    "res_confirmed_badge": "تصدیق شدہ",  # EN: Confirmed
    "res_confirmed_preheader": "آپ کی میز منتظر ہے: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "آپ کی میز کی ریزرویشن کی فوری تصدیق کر دی گئی ہے۔ جلد ملاقات ہوگی!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "کیفے نے آپ کی ریزرویشن کی تصدیق کر دی ہے۔ جلد ملاقات ہوگی!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "آپ شروع ہونے کے وقت سے 30 منٹ پہلے تک اپنے اکاؤنٹ میں ریزرویشن منسوخ کر سکتے ہیں۔",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ریزرویشن بھیج دی گئی – تصدیق کی منتظر – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "ریزرویشن کی درخواست بھیج دی گئی",  # EN: Reservation request sent
    "res_pending_body": "آپ کی ریزرویشن کی درخواست کیفے کو بھیج دی گئی ہے۔ جیسے ہی کیفے کوئی فیصلہ کرے گا، ہم آپ کو ای میل کے ذریعے مطلع کریں گے۔",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "تاریخ: {when}",  # EN: Date: {when}
    "res_declined_subject": "ریزرویشن مسترد کر دی گئی – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "آپ کی ریزرویشن مسترد کر دی گئی",  # EN: Your reservation was declined
    "res_declined_body": "افسوس کہ کیفے اس وقت کے لیے آپ کی ریزرویشن قبول نہیں کر سکا۔ براہ کرم کوئی اور وقت منتخب کریں۔",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "مسترد",  # EN: Declined
    "res_declined_preheader": "کیفے اس وقت کے لیے ریزرویشن قبول نہیں کر سکا۔",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ریزرویشن منسوخ کر دی گئی – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "آپ کی ریزرویشن منسوخ کر دی گئی ہے",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "منسوخ",  # EN: Cancelled
    "res_cancelled_by_client": "آپ نے یہ ریزرویشن منسوخ کر دی ہے۔",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "یہ ریزرویشن کیفے کی جانب سے منسوخ کر دی گئی ہے۔",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "ریزرویشن کی مدت ختم ہو گئی — کیفے نے مقررہ تاریخ سے پہلے جواب نہیں دیا۔",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "ریزرویشن کی یاد دہانی – {cafe}، {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "آپ کی ریزرویشن قریب ہے",  # EN: Your reservation is coming up
    "res_reminder_body": "آج {time} بجے آپ کی میز کی ریزرویشن کی یاد دہانی — یہ جلد شروع ہونے والی ہے۔",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "آج {time} بجے ریزرویشن – {cafe}",  # EN: Reservation today at {time} – {cafe}
}