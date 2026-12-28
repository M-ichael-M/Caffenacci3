"""Maile — Khmer (ភាសាខ្មែរ). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "សួស្តី!",  # EN: Hi!
    "signoff": "ដោយក្តីគោរព,\nក្រុមការងារ Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "សរុប",  # EN: Total
    "auto": "សារនេះត្រូវបានផ្ញើដោយស្វ័យប្រវត្តិ — សូមកុំឆ្លើយតប។",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "ហាងកាហ្វេ ម៉ឺនុយ និងការកក់តុនៅកន្លែងតែមួយ",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} ម៉ោង {time}",  # EN: {date} at {time}
    "footer_local_time": "ពេលវេលាត្រូវបានបង្ហាញតាមម៉ោងក្នុងតំបន់របស់ហាងកាហ្វេ។",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "មើលហាងកាហ្វេ",  # EN: View the café
    "label_cafe": "ហាងកាហ្វេ",  # EN: Café
    "label_address": "អាសយដ្ឋាន",  # EN: Address
    "label_pickup": "មកយក",  # EN: Pickup
    "label_term": "កាលបរិច្ឆេទ និងពេលវេលា",  # EN: Date and time
    "label_guests": "ភ្ញៀវ",  # EN: Guests
    "label_table": "តុ",  # EN: Table
    "label_comment": "មតិយោបល់របស់អ្នក",  # EN: Your comment
    "label_status": "ស្ថានភាព",  # EN: Status
    "status_awaiting": "កំពុងរង់ចាំការបញ្ជាក់",  # EN: Awaiting confirmation
    "badge_reminder": "ការរំលឹក",  # EN: Reminder
    "table_standard": "តុធម្មតា",  # EN: Standard table
    "table_communal": "តុរួម",  # EN: Communal table
    "table_special": "តុពិសេស",  # EN: Special table
    "table_default": "តុ",  # EN: Table
    "table_desc": "{type}, {seats} កៅអី",  # EN: {type}, {seats} seats
    "owner_note": "សារពីហាងកាហ្វេ៖ {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "បានទទួលការបញ្ជាទិញ – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "ការបញ្ជាទិញរបស់អ្នកកំពុងរង់ចាំការរៀបចំ",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "សូមអរគុណ! ការបញ្ជាទិញរបស់អ្នកត្រូវបានដាក់រួចហើយ ហើយកំពុងរង់ចាំហាងកាហ្វេរៀបចំ។ ការទូទាត់ប្រាក់ធ្វើឡើងនៅហាងផ្ទាល់ពេលមកយក។",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "អ្នកអាចបោះបង់ការបញ្ជាទិញនៅក្នុងគណនីរបស់អ្នករហូតដល់ ៣០ នាទីមុនពេលមកយក។",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "កំពុងរង់ចាំការរៀបចំ",  # EN: Awaiting fulfilment
    "order_pending_preheader": "មកយក {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ការបញ្ជាទិញបានបញ្ចប់ – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "សូមរីករាយ!",  # EN: Enjoy!
    "order_completed_body": "ការបញ្ជាទិញរបស់អ្នកត្រូវបានបញ្ចប់រួចរាល់។ សូមអរគុណ និងជួបគ្នាម្តងទៀត!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "សម្រាប់ការបញ្ជាទិញនេះ យើងបានបន្ថែម {points} ពិន្ទុដោយស្វ័យប្រវត្តិទៅក្នុងកម្មវិធីសន្សំពិន្ទុរបស់ហាងកាហ្វេ។",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "បានបញ្ចប់",  # EN: Completed
    "order_completed_preheader": "ការបញ្ជាទិញរបស់អ្នកត្រូវបានបញ្ចប់។ សូមអរគុណ!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ការបញ្ជាទិញត្រូវបានបោះបង់ – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "ការបញ្ជាទិញរបស់អ្នកត្រូវបានបោះបង់",  # EN: Your order has been cancelled
    "order_cancelled_badge": "បានបោះបង់",  # EN: Cancelled
    "order_cancelled_by_client": "អ្នកបានបោះបង់ការបញ្ជាទិញនេះ។",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "ការបញ្ជាទិញត្រូវបានបោះបង់ដោយហាងកាហ្វេ។",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "ការបញ្ជាទិញត្រូវបានបោះបង់ដោយស្វ័យប្រវត្តិ ដោយសារហាងកាហ្វេមិនបានបញ្ចប់ទាន់ពេលវេលា។",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ការរំលឹកពីការមកយកការបញ្ជាទិញ – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "ការបញ្ជាទិញរបស់អ្នកកំពុងរង់ចាំការមកយក",  # EN: Your order is waiting for pickup
    "order_reminder_body": "សូមរំលឹកថា ការបញ្ជាទិញរបស់អ្នករួចរាល់សម្រាប់មកយកនៅម៉ោង {time} (ក្នុងរយៈពេលប្រហែល ១៥ នាទីទៀត)។",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "មកយកថ្ងៃនេះម៉ោង {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ការកក់តុត្រូវបានបញ្ជាក់ – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ការកក់តុត្រូវបានបញ្ជាក់",  # EN: Reservation confirmed
    "res_confirmed_badge": "បានបញ្ជាក់",  # EN: Confirmed
    "res_confirmed_preheader": "តុរបស់អ្នកកំពុងរង់ចាំ៖ {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "ការកក់តុរបស់អ្នកត្រូវបានបញ្ជាក់ភ្លាមៗ។ ជួបគ្នាក្នុងពេលឆាប់ៗនេះ!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "ហាងកាហ្វេបានបញ្ជាក់ការកក់តុរបស់អ្នកហើយ។ ជួបគ្នាក្នុងពេលឆាប់ៗនេះ!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "អ្នកអាចបោះបង់ការកក់តុនៅក្នុងគណនីរបស់អ្នករហូតដល់ ៣០ នាទីមុនពេលចាប់ផ្តើម។",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "បានផ្ញើការកក់តុ – កំពុងរង់ចាំការបញ្ជាក់ – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "បានផ្ញើសំណើកក់តុ",  # EN: Reservation request sent
    "res_pending_body": "សំណើកក់តុរបស់អ្នកត្រូវបានផ្ញើទៅកាន់ហាងកាហ្វេហើយ។ យើងនឹងជូនដំណឹងដល់អ្នកតាមអ៊ីមែល នៅពេលហាងកាហ្វេធ្វើការសម្រេចចិត្ត។",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "កាលបរិច្ឆេទ៖ {when}",  # EN: Date: {when}
    "res_declined_subject": "ការកក់តុត្រូវបានបដិសេធ – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "ការកក់តុរបស់អ្នកត្រូវបានបដិសេធ",  # EN: Your reservation was declined
    "res_declined_body": "ជាអកុសល ហាងកាហ្វេមិនអាចទទួលយកការកក់តុរបស់អ្នកសម្រាប់ពេលវេលានេះបានទេ។ សូមជ្រើសរើសពេលវេលាផ្សេងទៀត។",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "បានបដិសេធ",  # EN: Declined
    "res_declined_preheader": "ហាងកាហ្វេមិនអាចទទួលយកការកក់តុសម្រាប់ពេលវេលានេះបានទេ។",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ការកក់តុត្រូវបានបោះបង់ – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ការកក់តុរបស់អ្នកត្រូវបានបោះបង់",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "បានបោះបង់",  # EN: Cancelled
    "res_cancelled_by_client": "អ្នកបានបោះបង់ការកក់តុនេះ។",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "ការកក់តុត្រូវបានបោះបង់ដោយហាងកាហ្វេ។",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "ការកក់តុបានផុតកំណត់ — ហាងកាហ្វេមិនបានឆ្លើយតបមុនកាលបរិច្ឆេទនោះទេ។",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "ការរំលឹកពីការកក់តុ – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "ការកក់តុរបស់អ្នកជិតដល់ពេលហើយ",  # EN: Your reservation is coming up
    "res_reminder_body": "សូមរំលឹកអំពីការកក់តុរបស់អ្នកនៅថ្ងៃនេះម៉ោង {time} — វាជិតចាប់ផ្តើមហើយ។",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "ការកក់តុថ្ងៃនេះម៉ោង {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}