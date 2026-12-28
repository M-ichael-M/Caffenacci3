"""Maile — Malayalam (മലയാളം). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "നമസ്കാരം!",  # EN: Hi!
    "signoff": "സ്നേഹപൂർവ്വം,\nCaffenacci ടീം",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "ആകെ",  # EN: Total
    "auto": "ഈ സന്ദേശം സ്വയം അയച്ചതാണ് — ദയവായി ഇതിന് മറുപടി നൽകരുത്.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "കഫേകളും മെനുകളും റിസർവേഷനുകളും ഒരിടത്ത്",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} {time}-ന്",  # EN: {date} at {time}
    "footer_local_time": "സമയങ്ങൾ കഫേയുടെ പ്രാദേശിക സമയത്തിലാണ് കാണിക്കുന്നത്.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "കഫേ കാണുക",  # EN: View the café
    "label_cafe": "കഫേ",  # EN: Café
    "label_address": "വിലാസം",  # EN: Address
    "label_pickup": "പിക്കപ്പ്",  # EN: Pickup
    "label_term": "തീയതിയും സമയവും",  # EN: Date and time
    "label_guests": "അതിഥികൾ",  # EN: Guests
    "label_table": "മേശ",  # EN: Table
    "label_comment": "നിങ്ങളുടെ അഭിപ്രായം",  # EN: Your comment
    "label_status": "സ്റ്റാറ്റസ്",  # EN: Status
    "status_awaiting": "സ്ഥിരീകരണത്തിനായി കാത്തിരിക്കുന്നു",  # EN: Awaiting confirmation
    "badge_reminder": "ഓർമ്മപ്പെടുത്തൽ",  # EN: Reminder
    "table_standard": "സാധാരണ മേശ",  # EN: Standard table
    "table_communal": "പൊതുവായ മേശ",  # EN: Communal table
    "table_special": "പ്രത്യേക മേശ",  # EN: Special table
    "table_default": "മേശ",  # EN: Table
    "table_desc": "{type}, {seats} സീറ്റുകൾ",  # EN: {type}, {seats} seats
    "owner_note": "കഫേയിൽ നിന്നുള്ള സന്ദേശം: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ഓർഡർ ലഭിച്ചു – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "നിങ്ങളുടെ ഓർഡർ തയ്യാറാകാനായി കാത്തിരിക്കുന്നു",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "നന്ദി! നിങ്ങളുടെ ഓർഡർ ലഭിച്ചു, കഫേയിൽ തയ്യാറാകാനായി കാത്തിരിക്കുകയാണ്. ഓർഡർ കൈപ്പറ്റുമ്പോൾ നേരിട്ടാണ് പണം നൽകേണ്ടത്.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "പിക്കപ്പ് സമയത്തിന് 30 മിനിറ്റ് മുമ്പ് വരെ നിങ്ങളുടെ അക്കൗണ്ടിൽ നിന്ന് ഓർഡർ റദ്ദാക്കാം.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "തയ്യാറാകാനായി കാത്തിരിക്കുന്നു",  # EN: Awaiting fulfilment
    "order_pending_preheader": "പിക്കപ്പ് {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ഓർഡർ പൂർത്തിയായി – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "ആസ്വദിക്കൂ!",  # EN: Enjoy!
    "order_completed_body": "നിങ്ങളുടെ ഓർഡർ പൂർത്തിയായി. നന്ദി, വീണ്ടും കാണാം!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "ഈ ഓർഡറിനായി കഫേയുടെ ലോയൽറ്റി പ്രോഗ്രാമിലേക്ക് ഞങ്ങൾ സ്വയം {points} പോയിന്റുകൾ ചേർത്തു.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "പൂർത്തിയായി",  # EN: Completed
    "order_completed_preheader": "നിങ്ങളുടെ ഓർഡർ പൂർത്തിയായി. നന്ദി!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ഓർഡർ റദ്ദാക്കി – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "നിങ്ങളുടെ ഓർഡർ റദ്ദാക്കി",  # EN: Your order has been cancelled
    "order_cancelled_badge": "റദ്ദാക്കി",  # EN: Cancelled
    "order_cancelled_by_client": "നിങ്ങൾ ഈ ഓർഡർ റദ്ദാക്കി.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "കഫേ ഈ ഓർഡർ റദ്ദാക്കി.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "കഫേ കൃത്യസമയത്ത് പൂർത്തിയാക്കാത്തതിനാൽ ഓർഡർ സ്വയം റദ്ദാക്കപ്പെട്ടു.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ഓർഡർ പിക്കപ്പ് ഓർമ്മപ്പെടുത്തൽ – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "നിങ്ങളുടെ ഓർഡർ പിക്കപ്പിനായി കാത്തിരിക്കുന്നു",  # EN: Your order is waiting for pickup
    "order_reminder_body": "നിങ്ങളുടെ ഓർഡർ {time}-ന് (ഏകദേശം 15 മിനിറ്റിനുള്ളിൽ) പിക്കപ്പിന് തയ്യാറായിരിക്കും എന്ന ഓർമ്മപ്പെടുത്തൽ.",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "ഇന്ന് {time}-ന് പിക്കപ്പ് – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "റിസർവേഷൻ സ്ഥിരീകരിച്ചു – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "റിസർവേഷൻ സ്ഥിരീകരിച്ചു",  # EN: Reservation confirmed
    "res_confirmed_badge": "സ്ഥിരീകരിച്ചു",  # EN: Confirmed
    "res_confirmed_preheader": "നിങ്ങളുടെ മേശ കാത്തിരിക്കുന്നു: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "നിങ്ങളുടെ മേശ റിസർവേഷൻ ഉടൻ തന്നെ സ്ഥിരീകരിച്ചു. ഉടൻ കാണാം!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "കഫേ നിങ്ങളുടെ റിസർവേഷൻ സ്ഥിരീകരിച്ചു. ഉടൻ കാണാം!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "ആരംഭിക്കുന്ന സമയത്തിന് 30 മിനിറ്റ് മുമ്പ് വരെ നിങ്ങളുടെ അക്കൗണ്ടിൽ നിന്ന് റിസർവേഷൻ റദ്ദാക്കാം.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "റിസർവേഷൻ അയച്ചു – സ്ഥിരീകരണത്തിനായി കാത്തിരിക്കുന്നു – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "റിസർവേഷൻ അഭ്യർത്ഥന അയച്ചു",  # EN: Reservation request sent
    "res_pending_body": "നിങ്ങളുടെ റിസർവേഷൻ അഭ്യർത്ഥന കഫേയിലേക്ക് അയച്ചു. കഫേ തീരുമാനമെടുത്താൽ ഞങ്ങൾ ഇമെയിൽ വഴി അറിയിക്കുന്നതാണ്.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "തീയതി: {when}",  # EN: Date: {when}
    "res_declined_subject": "റിസർവേഷൻ നിരസിച്ചു – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "നിങ്ങളുടെ റിസർവേഷൻ നിരസിച്ചു",  # EN: Your reservation was declined
    "res_declined_body": "നിർഭാഗ്യവശാൽ, ഈ സമയത്തേക്കുള്ള നിങ്ങളുടെ റിസർവേഷൻ കഫേയ്ക്ക് സ്വീകരിക്കാനായില്ല. ദയവായി മറ്റൊരു സമയം തിരഞ്ഞെടുക്കുക.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "നിരസിച്ചു",  # EN: Declined
    "res_declined_preheader": "ഈ സമയത്തേക്കുള്ള റിസർവേഷൻ കഫേയ്ക്ക് സ്വീകരിക്കാനായില്ല.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "റിസർവേഷൻ റദ്ദാക്കി – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "നിങ്ങളുടെ റിസർവേഷൻ റദ്ദാക്കി",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "റദ്ദാക്കി",  # EN: Cancelled
    "res_cancelled_by_client": "നിങ്ങൾ ഈ റിസർവേഷൻ റദ്ദാക്കി.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "കഫേ ഈ റിസർവേഷൻ റദ്ദാക്കി.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "റിസർവേഷൻ കാലഹരണപ്പെട്ടു — നിശ്ചിത തീയതിക്ക് മുമ്പ് കഫേ പ്രതികരിച്ചില്ല.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "റിസർവേഷൻ ഓർമ്മപ്പെടുത്തൽ – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "നിങ്ങളുടെ റിസർവേഷൻ സമയം അടുത്തിരിക്കുന്നു",  # EN: Your reservation is coming up
    "res_reminder_body": "ഇന്ന് {time}-നുള്ള നിങ്ങളുടെ മേശ റിസർവേഷനെക്കുറിച്ചുള്ള ഓർമ്മപ്പെടുത്തൽ — അത് ഉടൻ ആരംഭിക്കും.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "ഇന്ന് {time}-ന് റിസർവേഷൻ – {cafe}",  # EN: Reservation today at {time} – {cafe}
}