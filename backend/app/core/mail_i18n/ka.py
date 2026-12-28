"""Maile — Georgian (ქართული). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "გამარჯობა!",  # EN: Hi!
    "signoff": "საუკეთესო სურვილებით,\nCaffenacci-ს გუნდი",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "სულ",  # EN: Total
    "auto": "ეს შეტყობინება გაგზავნილია ავტომატურად — გთხოვთ, არ უპასუხოთ მას.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "კაფეები, მენიუები და დაჯავშნა ერთ სივრცეში",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date}, {time}-ზე",  # EN: {date} at {time}
    "footer_local_time": "დრო მითითებულია კაფეს ადგილობრივი დროით.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "კაფეს ნახვა",  # EN: View the café
    "label_cafe": "კაფე",  # EN: Café
    "label_address": "მისამართი",  # EN: Address
    "label_pickup": "გატანა",  # EN: Pickup
    "label_term": "თარიღი და დრო",  # EN: Date and time
    "label_guests": "სტუმრები",  # EN: Guests
    "label_table": "მაგიდა",  # EN: Table
    "label_comment": "თქვენი კომენტარი",  # EN: Your comment
    "label_status": "სტატუსი",  # EN: Status
    "status_awaiting": "დადასტურების მოლოდინში",  # EN: Awaiting confirmation
    "badge_reminder": "შეხსენება",  # EN: Reminder
    "table_standard": "სტანდარტული მაგიდა",  # EN: Standard table
    "table_communal": "საერთო მაგიდა",  # EN: Communal table
    "table_special": "სპეციალური მაგიდა",  # EN: Special table
    "table_default": "მაგიდა",  # EN: Table
    "table_desc": "{type}, {seats} ადგილი",  # EN: {type}, {seats} seats
    "owner_note": "შეტყობინება კაფედან: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "შეკვეთა მიღებულია – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "თქვენი შეკვეთა შესრულების მოლოდინშია",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "გმადლობთ! თქვენი შეკვეთა განთავსებულია და ელოდება კაფეში მომზადებას. გადახდა ხდება ადგილზე, შეკვეთის გატანისას.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "შეკვეთის გაუქმება შეგიძლიათ თქვენს ანგარიშში გატანის დრომდე 30 წუთით ადრე.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "შესრულების მოლოდინში",  # EN: Awaiting fulfilment
    "order_pending_preheader": "გატანა {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "შეკვეთა შესრულებულია – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "გემრიელად მიირთვით!",  # EN: Enjoy!
    "order_completed_body": "თქვენი შეკვეთა შესრულებულია. გმადლობთ და შეხვედრამდე!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "ამ შეკვეთისთვის კაფეს ლოიალობის პროგრამაში ავტომატურად დაგერიცხათ {points} ქულა.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "შესრულებულია",  # EN: Completed
    "order_completed_preheader": "თქვენი შეკვეთა შესრულებულია. გმადლობთ!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "შეკვეთა გაუქმებულია – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "თქვენი შეკვეთა გაუქმებულია",  # EN: Your order has been cancelled
    "order_cancelled_badge": "გაუქმებულია",  # EN: Cancelled
    "order_cancelled_by_client": "თქვენ გააუქმეთ ეს შეკვეთა.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "შეკვეთა გააუქმა კაფემ.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "შეკვეთა ავტომატურად გაუქმდა, რადგან კაფემ ის დროულად ვერ შეასრულა.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "შეკვეთის გატანის შეხსენება – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "თქვენი შეკვეთა გატანას ელოდება",  # EN: Your order is waiting for pickup
    "order_reminder_body": "შეგახსენებთ, რომ თქვენი შეკვეთა მზად არის გასატანად {time}-ზე (დაახლოებით 15 წუთში).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "გატანა დღეს {time}-ზე – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ჯავშანი დადასტურებულია – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ჯავშანი დადასტურებულია",  # EN: Reservation confirmed
    "res_confirmed_badge": "დადასტურებულია",  # EN: Confirmed
    "res_confirmed_preheader": "თქვენი მაგიდა გელოდებათ: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "თქვენი მაგიდის ჯავშანი დაუყოვნებლივ დადასტურდა. შეხვედრამდე!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "კაფემ დაადასტურა თქვენი ჯავშანი. შეხვედრამდე!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "ჯავშნის გაუქმება შეგიძლიათ თქვენს ანგარიშში დაწყების დრომდე 30 წუთით ადრე.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ჯავშანი გაგზავნილია – დადასტურების მოლოდინში – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "ჯავშნის მოთხოვნა გაგზავნილია",  # EN: Reservation request sent
    "res_pending_body": "თქვენი ჯავშნის მოთხოვნა გაეგზავნა კაფეს. როგორც კი კაფე გადაწყვეტილებას მიიღებს, ელფოსტით გაცნობებთ.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "თარიღი: {when}",  # EN: Date: {when}
    "res_declined_subject": "ჯავშანი უარყოფილია – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "თქვენი ჯავშანი უარყოფილია",  # EN: Your reservation was declined
    "res_declined_body": "სამწუხაროდ, კაფემ ვერ შეძლო თქვენი ჯავშნის მიღება ამ დროისთვის. გთხოვთ, აირჩიოთ სხვა დრო.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "უარყოფილია",  # EN: Declined
    "res_declined_preheader": "კაფემ ვერ შეძლო ჯავშნის მიღება ამ დროისთვის.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ჯავშანი გაუქმებულია – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "თქვენი ჯავშანი გაუქმებულია",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "გაუქმებულია",  # EN: Cancelled
    "res_cancelled_by_client": "თქვენ გააუქმეთ ეს ჯავშანი.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "ჯავშანი გააუქმა კაფემ.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "ჯავშანს ვადა გაუვიდა — კაფემ თარიღამდე პასუხი არ გასცა.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "ჯავშნის შეხსენება – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "თქვენი ჯავშანი მალე იწყება",  # EN: Your reservation is coming up
    "res_reminder_body": "შეგახსენებთ, რომ თქვენი მაგიდის ჯავშანი დღეს {time}-ზეა — ის მალე იწყება.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "ჯავშანი დღეს {time}-ზე – {cafe}",  # EN: Reservation today at {time} – {cafe}
}