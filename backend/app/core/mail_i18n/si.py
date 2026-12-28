"""Maile — Sinhala (සිංහල). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "ආයුබෝවන්!",  # EN: Hi!
    "signoff": "සුබ පැතුම් සමඟ,\nCaffenacci කණ්ඩායම",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "මුළු එකතුව",  # EN: Total
    "auto": "මෙම පණිවිඩය ස්වයංක්‍රීයව යවන ලදී — කරුණාකර එයට පිළිතුරු නොයවන්න.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "කැෆේ, මෙනු සහ වෙන්කිරීම් එකම තැනක",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} දින {time} ට",  # EN: {date} at {time}
    "footer_local_time": "වේලාවන් කැෆේ හි දේශීය වේලාවෙන් දක්වා ඇත.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "කැෆේ එක බලන්න",  # EN: View the café
    "label_cafe": "කැෆේ",  # EN: Café
    "label_address": "ලිපිනය",  # EN: Address
    "label_pickup": "ලබාගැනීම",  # EN: Pickup
    "label_term": "දිනය සහ වේලාව",  # EN: Date and time
    "label_guests": "අමුත්තන්",  # EN: Guests
    "label_table": "මේසය",  # EN: Table
    "label_comment": "ඔබේ අදහස",  # EN: Your comment
    "label_status": "තත්ත්වය",  # EN: Status
    "status_awaiting": "තහවුරු කිරීම බලාපොරොත්තුවෙන්",  # EN: Awaiting confirmation
    "badge_reminder": "සිහිකැඳවීම",  # EN: Reminder
    "table_standard": "සාමාන්‍ය මේසය",  # EN: Standard table
    "table_communal": "පොදු මේසය",  # EN: Communal table
    "table_special": "විශේෂ මේසය",  # EN: Special table
    "table_default": "මේසය",  # EN: Table
    "table_desc": "{type}, ආසන {seats}",  # EN: {type}, {seats} seats
    "owner_note": "කැෆේ එකෙන් පණිවිඩය: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ඇණවුම ලැබුණි – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "ඔබේ ඇණවුම සකස් කරමින් පවතී",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "ස්තූතියි! ඔබේ ඇණවුම ලැබී ඇති අතර එය කැෆේ එක මගින් සකස් කිරීමට නියමිතයි. ගෙවීම ඇණවුම ලබාගන්නා අවස්ථාවේදී එම ස්ථානයේදීම සිදු කෙරේ.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "ඇණවුම ලබාගන්නා වේලාවට මිනිත්තු 30 කට පෙර දක්වා ඔබේ ගිණුමෙන් ඇණවුම අවලංගු කළ හැකිය.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "සකස් කිරීම බලාපොරොත්තුවෙන්",  # EN: Awaiting fulfilment
    "order_pending_preheader": "ලබාගැනීම {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ඇණවුම සම්පූර්ණයි – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "රස විඳින්න!",  # EN: Enjoy!
    "order_completed_body": "ඔබේ ඇණවුම සම්පූර්ණ කර ඇත. ස්තූතියි, නැවත හමුවෙමු!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "මෙම ඇණවුම සඳහා අපි කැෆේ හි ලෝයල්ටි වැඩසටහනට ලකුණු {points} ක් ස්වයංක්‍රීයව එකතු කළෙමු.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "සම්පූර්ණයි",  # EN: Completed
    "order_completed_preheader": "ඔබේ ඇණවුම සම්පූර්ණ කර ඇත. ස්තූතියි!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ඇණවුම අවලංගු කරන ලදී – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "ඔබේ ඇණවුම අවලංගු කර ඇත",  # EN: Your order has been cancelled
    "order_cancelled_badge": "අවලංගු කළා",  # EN: Cancelled
    "order_cancelled_by_client": "ඔබ මෙම ඇණවුම අවලංගු කළේය.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "ඇණවුම කැෆේ එක මගින් අවලංගු කරන ලදී.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "කැෆේ එක නියමිත වේලාවට ඇණවුම සම්පූර්ණ නොකළ බැවින් එය ස්වයංක්‍රීයව අවලංගු විය.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ඇණවුම ලබාගැනීමේ සිහිකැඳවීම – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "ඔබේ ඇණවුම ලබාගැනීමට සූදානම්",  # EN: Your order is waiting for pickup
    "order_reminder_body": "ඔබේ ඇණවුම {time} ට (මිනිත්තු 15 කින් පමණ) ලබාගැනීමට සූදානම් බවට සිහිකැඳවීමකි.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "අද {time} ට ලබාගැනීම – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "වෙන්කිරීම තහවුරු කළා – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "වෙන්කිරීම තහවුරු කළා",  # EN: Reservation confirmed
    "res_confirmed_badge": "තහවුරු කළා",  # EN: Confirmed
    "res_confirmed_preheader": "ඔබේ මේසය සූදානම්: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "ඔබේ මේසය වෙන්කිරීම වහාම තහවුරු කරන ලදී. ඉක්මනින් හමුවෙමු!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "කැෆේ එක ඔබේ වෙන්කිරීම තහවුරු කර ඇත. ඉක්මනින් හමුවෙමු!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "ආරම්භක වේලාවට මිනිත්තු 30 කට පෙර දක්වා ඔබේ ගිණුමෙන් වෙන්කිරීම අවලංගු කළ හැකිය.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "වෙන්කිරීම යවන ලදී – තහවුරු කිරීම බලාපොරොත්තුවෙන් – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "වෙන්කිරීමේ ඉල්ලීම යවන ලදී",  # EN: Reservation request sent
    "res_pending_body": "ඔබේ වෙන්කිරීමේ ඉල්ලීම කැෆේ එක වෙත යවා ඇත. කැෆේ එක තීරණයක් ගත් පසු අපි ඔබට විද්‍යුත් තැපෑලෙන් දන්වන්නෙමු.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "දිනය: {when}",  # EN: Date: {when}
    "res_declined_subject": "වෙන්කිරීම ප්‍රතික්ෂේප කළා – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "ඔබේ වෙන්කිරීම ප්‍රතික්ෂේප කරන ලදී",  # EN: Your reservation was declined
    "res_declined_body": "කනගාටුයි, මෙම වේලාව සඳහා ඔබේ වෙන්කිරීම පිළිගැනීමට කැෆේ එකට නොහැකි විය. කරුණාකර වෙනත් වේලාවක් තෝරන්න.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "ප්‍රතික්ෂේප කළා",  # EN: Declined
    "res_declined_preheader": "මෙම වේලාව සඳහා වෙන්කිරීම පිළිගැනීමට කැෆේ එකට නොහැකි විය.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "වෙන්කිරීම අවලංගු කළා – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ඔබේ වෙන්කිරීම අවලංගු කර ඇත",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "අවලංගු කළා",  # EN: Cancelled
    "res_cancelled_by_client": "ඔබ මෙම වෙන්කිරීම අවලංගු කළේය.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "වෙන්කිරීම කැෆේ එක මගින් අවලංගු කරන ලදී.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "වෙන්කිරීම කල් ඉකුත් විය — නියමිත දිනයට පෙර කැෆේ එක ප්‍රතිචාර දැක්වූයේ නැත.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "වෙන්කිරීමේ සිහිකැඳවීම – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "ඔබේ වෙන්කිරීමේ වේලාව ළඟයි",  # EN: Your reservation is coming up
    "res_reminder_body": "අද {time} ට ඔබේ මේසය වෙන්කිරීම පිළිබඳ සිහිකැඳවීමකි — එය ඉක්මනින් ආරම්භ වේ.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "අද {time} ට වෙන්කිරීම – {cafe}",  # EN: Reservation today at {time} – {cafe}
}