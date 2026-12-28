"""Maile — Lao (ລາວ). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "ສະບາຍດີ!",  # EN: Hi!
    "signoff": "ດ້ວຍຄວາມນັບຖື,\nທີມງານ Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "ລວມທັງໝົດ",  # EN: Total
    "auto": "ຂໍ້ຄວາມນີ້ຖືກສົ່ງໂດຍອັດຕະໂນມັດ — ກະລຸນາຢ່າຕອບກັບ.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "ຮ້ານກາເຟ, ເມນູ ແລະ ການຈອງໂຕະໃນບ່ອນດຽວ",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} ເວລາ {time}",  # EN: {date} at {time}
    "footer_local_time": "ເວລາສະແດງຕາມເວລາທ້ອງຖິ່ນຂອງຮ້ານກາເຟ.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "ເບິ່ງຮ້ານກາເຟ",  # EN: View the café
    "label_cafe": "ຮ້ານກາເຟ",  # EN: Café
    "label_address": "ທີ່ຢູ່",  # EN: Address
    "label_pickup": "ມາຮັບ",  # EN: Pickup
    "label_term": "ວັນທີ ແລະ ເວລາ",  # EN: Date and time
    "label_guests": "ແຂກ",  # EN: Guests
    "label_table": "ໂຕະ",  # EN: Table
    "label_comment": "ຄຳເຫັນຂອງທ່ານ",  # EN: Your comment
    "label_status": "ສະຖານະ",  # EN: Status
    "status_awaiting": "ກຳລັງລໍຖ້າການຢືນຢັນ",  # EN: Awaiting confirmation
    "badge_reminder": "ການແຈ້ງເຕືອນ",  # EN: Reminder
    "table_standard": "ໂຕະມາດຕະຖານ",  # EN: Standard table
    "table_communal": "ໂຕະລວມ",  # EN: Communal table
    "table_special": "ໂຕະພິເສດ",  # EN: Special table
    "table_default": "ໂຕະ",  # EN: Table
    "table_desc": "{type}, {seats} ບ່ອນນັ່ງ",  # EN: {type}, {seats} seats
    "owner_note": "ຂໍ້ຄວາມຈາກຮ້ານກາເຟ: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ໄດ້ຮັບຄຳສັ່ງຊື້ແລ້ວ – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "ຄຳສັ່ງຊື້ຂອງທ່ານກຳລັງລໍຖ້າການກະກຽມ",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "ຂອບໃຈ! ຄຳສັ່ງຊື້ຂອງທ່ານໄດ້ຖືກສົ່ງແລ້ວ ແລະ ກຳລັງລໍຖ້າໃຫ້ຮ້ານກາເຟກະກຽມ. ການຊຳລະເງິນແມ່ນຈ່າຍຢູ່ໜ້າຮ້ານເວລາມາຮັບ.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "ທ່ານສາມາດຍົກເລີກຄຳສັ່ງຊື້ໃນບັນຊີຂອງທ່ານໄດ້ສູງສຸດ 30 ນາທີກ່ອນເວລາມາຮັບ.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "ກຳລັງລໍຖ້າການກະກຽມ",  # EN: Awaiting fulfilment
    "order_pending_preheader": "ມາຮັບ {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ຄຳສັ່ງຊື້ສຳເລັດແລ້ວ – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "ຂໍໃຫ້ແຊບ!",  # EN: Enjoy!
    "order_completed_body": "ຄຳສັ່ງຊື້ຂອງທ່ານສຳເລັດແລ້ວ. ຂອບໃຈ ແລະ ພົບກັນໃໝ່!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "ສຳລັບຄຳສັ່ງຊື້ນີ້ ພວກເຮົາໄດ້ເພີ່ມ {points} ຄະແນນໂດຍອັດຕະໂນມັດເຂົ້າໃນໂປຣແກຣມສະສົມຄະແນນຂອງຮ້ານກາເຟ.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "ສຳເລັດແລ້ວ",  # EN: Completed
    "order_completed_preheader": "ຄຳສັ່ງຊື້ຂອງທ່ານສຳເລັດແລ້ວ. ຂອບໃຈ!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ຄຳສັ່ງຊື້ຖືກຍົກເລີກ – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "ຄຳສັ່ງຊື້ຂອງທ່ານຖືກຍົກເລີກແລ້ວ",  # EN: Your order has been cancelled
    "order_cancelled_badge": "ຖືກຍົກເລີກ",  # EN: Cancelled
    "order_cancelled_by_client": "ທ່ານໄດ້ຍົກເລີກຄຳສັ່ງຊື້ນີ້.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "ຄຳສັ່ງຊື້ຖືກຍົກເລີກໂດຍຮ້ານກາເຟ.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "ຄຳສັ່ງຊື້ຖືກຍົກເລີກໂດຍອັດຕະໂນມັດ ເນື່ອງຈາກຮ້ານກາເຟບໍ່ໄດ້ດຳເນີນການໃຫ້ທັນເວລາ.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ແຈ້ງເຕືອນການມາຮັບຄຳສັ່ງຊື້ – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "ຄຳສັ່ງຊື້ຂອງທ່ານກຳລັງລໍຖ້າໃຫ້ມາຮັບ",  # EN: Your order is waiting for pickup
    "order_reminder_body": "ຂໍແຈ້ງເຕືອນວ່າຄຳສັ່ງຊື້ຂອງທ່ານພ້ອມໃຫ້ມາຮັບເວລາ {time} (ໃນອີກປະມານ 15 ນາທີ).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "ມາຮັບມື້ນີ້ເວລາ {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ການຈອງຖືກຢືນຢັນແລ້ວ – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ການຈອງຖືກຢືນຢັນແລ້ວ",  # EN: Reservation confirmed
    "res_confirmed_badge": "ຢືນຢັນແລ້ວ",  # EN: Confirmed
    "res_confirmed_preheader": "ໂຕະຂອງທ່ານກຳລັງລໍຖ້າ: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "ການຈອງໂຕະຂອງທ່ານໄດ້ຮັບການຢືນຢັນທັນທີ. ພົບກັນໃນໄວໆນີ້!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "ຮ້ານກາເຟໄດ້ຢືນຢັນການຈອງຂອງທ່ານແລ້ວ. ພົບກັນໃນໄວໆນີ້!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "ທ່ານສາມາດຍົກເລີກການຈອງໃນບັນຊີຂອງທ່ານໄດ້ສູງສຸດ 30 ນາທີກ່ອນເວລາເລີ່ມ.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ສົ່ງການຈອງແລ້ວ – ລໍຖ້າການຢືນຢັນ – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "ສົ່ງຄຳຂໍຈອງແລ້ວ",  # EN: Reservation request sent
    "res_pending_body": "ຄຳຂໍຈອງຂອງທ່ານໄດ້ຖືກສົ່ງໄປໃຫ້ຮ້ານກາເຟແລ້ວ. ພວກເຮົາຈະແຈ້ງໃຫ້ທ່ານຊາບທາງອີເມວເມື່ອຮ້ານກາເຟຕັດສິນໃຈ.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "ວັນທີ: {when}",  # EN: Date: {when}
    "res_declined_subject": "ການຈອງຖືກປະຕິເສດ – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "ການຈອງຂອງທ່ານຖືກປະຕິເສດ",  # EN: Your reservation was declined
    "res_declined_body": "ໜ້າເສຍດາຍທີ່ຮ້ານກາເຟບໍ່ສາມາດຮັບການຈອງຂອງທ່ານສຳລັບເວລານີ້ໄດ້. ກະລຸນາເລືອກເວລາອື່ນ.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "ປະຕິເສດແລ້ວ",  # EN: Declined
    "res_declined_preheader": "ຮ້ານກາເຟບໍ່ສາມາດຮັບການຈອງສຳລັບເວລານີ້ໄດ້.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ການຈອງຖືກຍົກເລີກ – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ການຈອງຂອງທ່ານຖືກຍົກເລີກແລ້ວ",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "ຖືກຍົກເລີກ",  # EN: Cancelled
    "res_cancelled_by_client": "ທ່ານໄດ້ຍົກເລີກການຈອງນີ້.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "ການຈອງຖືກຍົກເລີກໂດຍຮ້ານກາເຟ.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "ການຈອງໝົດອາຍຸ — ຮ້ານກາເຟບໍ່ໄດ້ຕອບກັບກ່ອນວັນທີກຳນົດ.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "ແຈ້ງເຕືອນການຈອງ – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "ໃກ້ຮອດເວລາຈອງຂອງທ່ານແລ້ວ",  # EN: Your reservation is coming up
    "res_reminder_body": "ຂໍແຈ້ງເຕືອນກ່ຽວກັບການຈອງໂຕະຂອງທ່ານມື້ນີ້ເວລາ {time} — ໃກ້ຈະເລີ່ມແລ້ວ.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "ການຈອງມື້ນີ້ເວລາ {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}