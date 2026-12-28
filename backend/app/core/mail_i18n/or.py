"""Maile — Odia (ଓଡ଼ିଆ). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "ନମସ୍କାର!",  # EN: Hi!
    "signoff": "ଶୁଭେଚ୍ଛା ସହ,\nକାଫେନାସି ଟିମ୍",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "ମୋଟ",  # EN: Total
    "auto": "ଏହି ବାର୍ତ୍ତାଟି ସ୍ୱୟଂଚାଳିତ ଭାବେ ପଠାଯାଇଛି — ଦୟାକରି ଏହାର ଉତ୍ତର ଦିଅନ୍ତୁ ନାହିଁ।",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "କାଫେ, ମେନୁ ଏବଂ ସଂରକ୍ଷଣ ଗୋଟିଏ ସ୍ଥାନରେ",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}-{m}-{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} {time} ରେ",  # EN: {date} at {time}
    "footer_local_time": "ସମୟଗୁଡ଼ିକ କାଫେର ସ୍ଥାନୀୟ ସମୟରେ ଦେଖାଯାଇଛି।",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "କାଫେ ଦେଖନ୍ତୁ",  # EN: View the café
    "label_cafe": "କାଫେ",  # EN: Café
    "label_address": "ଠିକଣା",  # EN: Address
    "label_pickup": "ପିକ୍‌ଅପ୍",  # EN: Pickup
    "label_term": "ତାରିଖ ଏବଂ ସମୟ",  # EN: Date and time
    "label_guests": "ଅତିଥିମାନେ",  # EN: Guests
    "label_table": "ଟେବୁଲ୍",  # EN: Table
    "label_comment": "ଆପଣଙ୍କ ମନ୍ତବ୍ୟ",  # EN: Your comment
    "label_status": "ସ୍ଥିତି",  # EN: Status
    "status_awaiting": "ନିଶ୍ଚିତକରଣ ଅପେକ୍ଷାରେ",  # EN: Awaiting confirmation
    "badge_reminder": "ସ୍ମାରକପତ୍ର",  # EN: Reminder
    "table_standard": "ସାଧାରଣ ଟେବୁଲ୍",  # EN: Standard table
    "table_communal": "ସାମୂହିକ ଟେବୁଲ୍",  # EN: Communal table
    "table_special": "ବିଶେଷ ଟେବୁଲ୍",  # EN: Special table
    "table_default": "ଟେବୁଲ୍",  # EN: Table
    "table_desc": "{type}, {seats} ଆସନ",  # EN: {type}, {seats} seats
    "owner_note": "କାଫେରୁ ବାର୍ତ୍ତା: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ଅର୍ଡର ଗ୍ରହଣ କରାଗଲା – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "ଆପଣଙ୍କ ଅର୍ଡର ପ୍ରସ୍ତୁତି ଅପେକ୍ଷାରେ ଅଛି",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "ଧନ୍ୟବାଦ! ଆପଣଙ୍କ ଅର୍ଡର ଦିଆଯାଇଛି ଏବଂ କାଫେ ଦ୍ୱାରା ପ୍ରସ୍ତୁତ ହେବାକୁ ଅପେକ୍ଷା କରିଛି। ପିକ୍‌ଅପ୍ ସମୟରେ ସ୍ଥାନରେ ପେମେଣ୍ଟ କରାଯାଏ।",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "ପିକ୍‌ଅପ୍ ସମୟର 30 ମିନିଟ୍ ପୂର୍ବରୁ ଆପଣ ନିଜ ଆକାଉଣ୍ଟରେ ଅର୍ଡର ବାତିଲ୍ କରିପାରିବେ।",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "ପ୍ରସ୍ତୁତି ଅପେକ୍ଷାରେ",  # EN: Awaiting fulfilment
    "order_pending_preheader": "ପିକ୍‌ଅପ୍ {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ଅର୍ଡର ସମ୍ପୂର୍ଣ୍ଣ ହେଲା – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "ଉପଭୋଗ କରନ୍ତୁ!",  # EN: Enjoy!
    "order_completed_body": "ଆପଣଙ୍କ ଅର୍ଡର ସମ୍ପୂର୍ଣ୍ଣ ହୋଇଛି। ଧନ୍ୟବାଦ ଏବଂ ପୁଣି ଦେଖା ହେବ!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "ଏହି ଅର୍ଡର ପାଇଁ ଆମେ ସ୍ୱୟଂଚାଳିତ ଭାବେ କାଫେର ଲୟାଲ୍ଟି ପ୍ରୋଗ୍ରାମରେ {points} ପଏଣ୍ଟ ଯୋଗ କରିଛୁ।",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "ସମ୍ପୂର୍ଣ୍ଣ",  # EN: Completed
    "order_completed_preheader": "ଆପଣଙ୍କ ଅର୍ଡର ସମ୍ପୂର୍ଣ୍ଣ ହୋଇଛି। ଧନ୍ୟବାଦ!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ଅର୍ଡର ବାତିଲ୍ ହେଲା – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "ଆପଣଙ୍କ ଅର୍ଡର ବାତିଲ୍ କରାଯାଇଛି",  # EN: Your order has been cancelled
    "order_cancelled_badge": "ବାତିଲ୍",  # EN: Cancelled
    "order_cancelled_by_client": "ଆପଣ ଏହି ଅର୍ଡର ବାତିଲ୍ କରିଛନ୍ତି।",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "କାଫେ ଦ୍ୱାରା ଅର୍ଡର ବାତିଲ୍ କରାଯାଇଛି।",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "କାଫେ ଠିକ୍ ସମୟରେ ଏହାକୁ ସମ୍ପୂର୍ଣ୍ଣ ନ କରିବାରୁ ଅର୍ଡରଟି ସ୍ୱୟଂଚାଳିତ ଭାବେ ବାତିଲ୍ ହୋଇଯାଇଛି।",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ଅର୍ଡର ପିକ୍‌ଅପ୍ ସ୍ମାରକପତ୍ର – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "ଆପଣଙ୍କ ଅର୍ଡର ପିକ୍‌ଅପ୍ ପାଇଁ ଅପେକ୍ଷା କରିଛି",  # EN: Your order is waiting for pickup
    "order_reminder_body": "ଏକ ସ୍ମାରକପତ୍ର ଯେ ଆପଣଙ୍କ ଅର୍ଡର {time} ରେ (ପ୍ରାୟ 15 ମିନିଟ୍ ମଧ୍ୟରେ) ପିକ୍‌ଅପ୍ ପାଇଁ ପ୍ରସ୍ତୁତ ଅଛି।",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "ଆଜି {time} ରେ ପିକ୍‌ଅପ୍ – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ସଂରକ୍ଷଣ ନିଶ୍ଚିତ ହେଲା – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ସଂରକ୍ଷଣ ନିଶ୍ଚିତ ହେଲା",  # EN: Reservation confirmed
    "res_confirmed_badge": "ନିଶ୍ଚିତ",  # EN: Confirmed
    "res_confirmed_preheader": "ଆପଣଙ୍କ ଟେବୁଲ୍ ଅପେକ୍ଷା କରିଛି: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "ଆପଣଙ୍କ ଟେବୁଲ୍ ସଂରକ୍ଷଣ ତୁରନ୍ତ ନିଶ୍ଚିତ କରାଯାଇଛି। ଶୀଘ୍ର ଦେଖା ହେବ!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "କାଫେ ଆପଣଙ୍କ ସଂରକ୍ଷଣ ନିଶ୍ଚିତ କରିଛି। ଶୀଘ୍ର ଦେଖା ହେବ!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "ଆରମ୍ଭ ସମୟର 30 ମିନିଟ୍ ପୂର୍ବରୁ ଆପଣ ନିଜ ଆକାଉଣ୍ଟରେ ସଂରକ୍ଷଣ ବାତିଲ୍ କରିପାରିବେ।",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ସଂରକ୍ଷଣ ପଠାଗଲା – ନିଶ୍ଚିତକରଣ ଅପେକ୍ଷାରେ – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "ସଂରକ୍ଷଣ ଅନୁରୋଧ ପଠାଗଲା",  # EN: Reservation request sent
    "res_pending_body": "ଆପଣଙ୍କ ସଂରକ୍ଷଣ ଅନୁରୋଧ କାଫେକୁ ପଠାଯାଇଛି। କାଫେ ନିଷ୍ପତ୍ତି ନେବା ପରେ ଆମେ ଆପଣଙ୍କୁ ଇମେଲ୍ ଦ୍ୱାରା ଜଣାଇବୁ।",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "ତାରିଖ: {when}",  # EN: Date: {when}
    "res_declined_subject": "ସଂରକ୍ଷଣ ପ୍ରତ୍ୟାଖ୍ୟାନ କରାଗଲା – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "ଆପଣଙ୍କ ସଂରକ୍ଷଣ ପ୍ରତ୍ୟାଖ୍ୟାନ କରାଗଲା",  # EN: Your reservation was declined
    "res_declined_body": "ଦୁଃଖର ବିଷୟ, ଏହି ସମୟ ପାଇଁ କାଫେ ଆପଣଙ୍କ ସଂରକ୍ଷଣ ଗ୍ରହଣ କରିପାରିଲା ନାହିଁ। ଦୟାକରି ଅନ୍ୟ ଏକ ସମୟ ବାଛନ୍ତୁ।",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "ପ୍ରତ୍ୟାଖ୍ୟାନ",  # EN: Declined
    "res_declined_preheader": "ଏହି ସମୟ ପାଇଁ କାଫେ ସଂରକ୍ଷଣ ଗ୍ରହଣ କରିପାରିଲା ନାହିଁ।",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ସଂରକ୍ଷଣ ବାତିଲ୍ ହେଲା – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ଆପଣଙ୍କ ସଂରକ୍ଷଣ ବାତିଲ୍ କରାଯାଇଛି",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "ବାତିଲ୍",  # EN: Cancelled
    "res_cancelled_by_client": "ଆପଣ ଏହି ସଂରକ୍ଷଣ ବାତିଲ୍ କରିଛନ୍ତି।",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "କାଫେ ଦ୍ୱାରା ସଂରକ୍ଷଣ ବାତିଲ୍ କରାଯାଇଛି।",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "ସଂରକ୍ଷଣର ସମୟ ସୀମା ଶେଷ ହୋଇଯାଇଛି — ତାରିଖ ପୂର୍ବରୁ କାଫେ କୌଣସି ଉତ୍ତର ଦେଇନାହିଁ।",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "ସଂରକ୍ଷଣ ସ୍ମାରକପତ୍ର – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "ଆପଣଙ୍କ ସଂରକ୍ଷଣ ସମୟ ନିକଟତର ହେଉଛି",  # EN: Your reservation is coming up
    "res_reminder_body": "ଆଜି {time} ରେ ଆପଣଙ୍କ ଟେବୁଲ୍ ସଂରକ୍ଷଣ ବିଷୟରେ ଏକ ସ୍ମାରକପତ୍ର — ଏହା ଶୀଘ୍ର ଆରମ୍ଭ ହେବାକୁ ଯାଉଛି।",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "ଆଜି {time} ରେ ସଂରକ୍ଷଣ – {cafe}",  # EN: Reservation today at {time} – {cafe}
}