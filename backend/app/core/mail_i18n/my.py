"""Maile — Burmese (မြန်မာ). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "မင်္ဂလာပါ!",  # EN: Hi!
    "signoff": "လေးစားစွာဖြင့်၊\nCaffenacci အဖွဲ့",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "စုစုပေါင်း",  # EN: Total
    "auto": "ဤမက်ဆေ့ချ်ကို အလိုအလျောက် ပေးပို့ထားခြင်း ဖြစ်ပါသည် — ကျေးဇူးပြု၍ ပြန်လည်ဖြေကြားခြင်း မပြုပါနှင့်။",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "ကော်ဖီဆိုင်များ၊ မီနူးများနှင့် ကြိုတင်ဘွတ်ကင်များ တစ်နေရာတည်းတွင်",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} {time} တွင်",  # EN: {date} at {time}
    "footer_local_time": "အချိန်များကို ကော်ဖီဆိုင်၏ ဒေသစံတော်ချိန်ဖြင့် ပြသထားပါသည်။",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "ကော်ဖီဆိုင်ကို ကြည့်ရန်",  # EN: View the café
    "label_cafe": "ကော်ဖီဆိုင်",  # EN: Café
    "label_address": "လိပ်စာ",  # EN: Address
    "label_pickup": "လာယူရန်",  # EN: Pickup
    "label_term": "ရက်စွဲနှင့် အချိန်",  # EN: Date and time
    "label_guests": "ဧည့်သည်များ",  # EN: Guests
    "label_table": "စားပွဲ",  # EN: Table
    "label_comment": "သင်၏ မှတ်ချက်",  # EN: Your comment
    "label_status": "အခြေအနေ",  # EN: Status
    "status_awaiting": "အတည်ပြုချက် စောင့်ဆိုင်းနေသည်",  # EN: Awaiting confirmation
    "badge_reminder": "သတိပေးချက်",  # EN: Reminder
    "table_standard": "ပုံမှန်စားပွဲ",  # EN: Standard table
    "table_communal": "အများသုံးစားပွဲ",  # EN: Communal table
    "table_special": "အထူးစားပွဲ",  # EN: Special table
    "table_default": "စားပွဲ",  # EN: Table
    "table_desc": "{type}၊ ထိုင်ခုံ {seats} ခုံ",  # EN: {type}, {seats} seats
    "owner_note": "ကော်ဖီဆိုင်မှ မက်ဆေ့ချ်- {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "အော်ဒါ လက်ခံရရှိပါပြီ – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "သင့်အော်ဒါကို ပြင်ဆင်ရန် စောင့်ဆိုင်းနေပါသည်",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "ကျေးဇူးတင်ပါသည်! သင့်အော်ဒါကို လက်ခံရရှိပြီး ကော်ဖီဆိုင်မှ ပြင်ဆင်ပေးရန် စောင့်ဆိုင်းနေပါသည်။ ငွေပေးချေမှုကို ဆိုင်တွင် လာယူချိန်၌ ပေးချေရမည် ဖြစ်ပါသည်။",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "လာယူမည့်အချိန် မတိုင်မီ မိနစ် ၃၀ အလိုအထိ သင့်အကောင့်တွင် အော်ဒါကို ပယ်ဖျက်နိုင်ပါသည်။",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "ပြင်ဆင်ရန် စောင့်ဆိုင်းနေသည်",  # EN: Awaiting fulfilment
    "order_pending_preheader": "လာယူရန် {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "အော်ဒါ ပြီးဆုံးပါပြီ – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "သုံးဆောင်ပါ!",  # EN: Enjoy!
    "order_completed_body": "သင့်အော်ဒါ ပြီးဆုံးသွားပါပြီ။ ကျေးဇူးတင်ပါသည်၊ နောက်ထပ် ပြန်လည်ဆုံတွေ့ပါမည်!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "ဤအော်ဒါအတွက် ကော်ဖီဆိုင်၏ လိုယယ်တီ အစီအစဉ်သို့ ပွိုင့် {points} ခု အလိုအလျောက် ထည့်သွင်းပေးလိုက်ပါသည်။",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "ပြီးဆုံးပါပြီ",  # EN: Completed
    "order_completed_preheader": "သင့်အော်ဒါ ပြီးဆုံးပါပြီ။ ကျေးဇူးတင်ပါသည်!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "အော်ဒါ ပယ်ဖျက်လိုက်ပါပြီ – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "သင့်အော်ဒါကို ပယ်ဖျက်လိုက်ပါပြီ",  # EN: Your order has been cancelled
    "order_cancelled_badge": "ပယ်ဖျက်လိုက်ပါပြီ",  # EN: Cancelled
    "order_cancelled_by_client": "သင်သည် ဤအော်ဒါကို ပယ်ဖျက်လိုက်ပါသည်။",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "ကော်ဖီဆိုင်မှ အော်ဒါကို ပယ်ဖျက်လိုက်ပါသည်။",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "ကော်ဖီဆိုင်မှ အချိန်မီ မပြီးစီးနိုင်သောကြောင့် အော်ဒါကို အလိုအလျောက် ပယ်ဖျက်လိုက်ပါသည်။",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "အော်ဒါ လာယူရန် သတိပေးချက် – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "သင့်အော်ဒါ လာယူရန် အသင့်ဖြစ်နေပါပြီ",  # EN: Your order is waiting for pickup
    "order_reminder_body": "သင့်အော်ဒါသည် {time} တွင် (၁၅ မိနစ်ခန့်အကြာ) လာယူရန် အသင့်ဖြစ်နေမည်ဖြစ်ကြောင်း သတိပေးအပ်ပါသည်။",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "ယနေ့ {time} တွင် လာယူရန် – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ကြိုတင်ဘွတ်ကင် အတည်ပြုပြီးပါပြီ – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ကြိုတင်ဘွတ်ကင် အတည်ပြုပြီးပါပြီ",  # EN: Reservation confirmed
    "res_confirmed_badge": "အတည်ပြုပြီး",  # EN: Confirmed
    "res_confirmed_preheader": "သင့်စားပွဲ စောင့်ဆိုင်းနေပါသည်- {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "သင့်စားပွဲ ကြိုတင်ဘွတ်ကင်ကို ချက်ချင်း အတည်ပြုပေးလိုက်ပါသည်။ မကြာမီ ဆုံတွေ့ပါမည်!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "ကော်ဖီဆိုင်မှ သင့်ကြိုတင်ဘွတ်ကင်ကို အတည်ပြုလိုက်ပါသည်။ မကြာမီ ဆုံတွေ့ပါမည်!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "စတင်မည့်အချိန် မတိုင်မီ မိနစ် ၃၀ အလိုအထိ သင့်အကောင့်တွင် ကြိုတင်ဘွတ်ကင်ကို ပယ်ဖျက်နိုင်ပါသည်။",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ကြိုတင်ဘွတ်ကင် ပေးပို့ပြီး – အတည်ပြုချက် စောင့်ဆိုင်းနေသည် – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "ကြိုတင်ဘွတ်ကင် တောင်းဆိုချက် ပေးပို့ပြီးပါပြီ",  # EN: Reservation request sent
    "res_pending_body": "သင့်ကြိုတင်ဘွတ်ကင် တောင်းဆိုချက်ကို ကော်ဖီဆိုင်သို့ ပေးပို့လိုက်ပါသည်။ ကော်ဖီဆိုင်မှ ဆုံးဖြတ်ချက်ချပြီးပါက အီးမေးလ်ဖြင့် အကြောင်းကြားပေးပါမည်။",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "ရက်စွဲ- {when}",  # EN: Date: {when}
    "res_declined_subject": "ကြိုတင်ဘွတ်ကင် ငြင်းပယ်ခံရပါသည် – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "သင့်ကြိုတင်ဘွတ်ကင်ကို ငြင်းပယ်လိုက်ပါသည်",  # EN: Your reservation was declined
    "res_declined_body": "ဝမ်းနည်းစွာဖြင့် ဤအချိန်အတွက် သင့်ကြိုတင်ဘွတ်ကင်ကို ကော်ဖီဆိုင်မှ လက်ခံနိုင်ခြင်း မရှိပါ။ ကျေးဇူးပြု၍ အခြားအချိန်တစ်ခုကို ရွေးချယ်ပါ။",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "ငြင်းပယ်လိုက်ပါသည်",  # EN: Declined
    "res_declined_preheader": "ဤအချိန်အတွက် ကြိုတင်ဘွတ်ကင်ကို ကော်ဖီဆိုင်မှ လက်ခံနိုင်ခြင်း မရှိပါ။",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ကြိုတင်ဘွတ်ကင် ပယ်ဖျက်လိုက်ပါပြီ – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "သင့်ကြိုတင်ဘွတ်ကင်ကို ပယ်ဖျက်လိုက်ပါပြီ",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "ပယ်ဖျက်လိုက်ပါပြီ",  # EN: Cancelled
    "res_cancelled_by_client": "သင်သည် ဤကြိုတင်ဘွတ်ကင်ကို ပယ်ဖျက်လိုက်ပါသည်။",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "ကော်ဖီဆိုင်မှ ကြိုတင်ဘွတ်ကင်ကို ပယ်ဖျက်လိုက်ပါသည်။",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "ကြိုတင်ဘွတ်ကင် သက်တမ်းကုန်ဆုံးသွားပါပြီ — ရက်စွဲမတိုင်မီ ကော်ဖီဆိုင်မှ အကြောင်းမပြန်ခဲ့ပါ။",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "ကြိုတင်ဘွတ်ကင် သတိပေးချက် – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "သင့်ကြိုတင်ဘွတ်ကင်အချိန် နီးကပ်လာပါပြီ",  # EN: Your reservation is coming up
    "res_reminder_body": "ယနေ့ {time} တွင် ကြိုတင်ဘွတ်ကင်လုပ်ထားသော သင့်စားပွဲအတွက် သတိပေးချက် — မကြာမီ စတင်တော့မည် ဖြစ်ပါသည်။",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "ယနေ့ {time} တွင် ကြိုတင်ဘွတ်ကင် – {cafe}",  # EN: Reservation today at {time} – {cafe}
}