"""Maile — Thai (ไทย). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "สวัสดี!",  # EN: Hi!
    "signoff": "ขอแสดงความนับถือ\nทีมงาน Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "รวมทั้งหมด",  # EN: Total
    "auto": "ข้อความนี้ส่งโดยอัตโนมัติ — กรุณาอย่าตอบกลับ",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "คาเฟ่ เมนู และการจองในที่เดียว",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} เวลา {time}",  # EN: {date} at {time}
    "footer_local_time": "เวลาที่แสดงเป็นเวลาท้องถิ่นของคาเฟ่",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "ดูคาเฟ่",  # EN: View the café
    "label_cafe": "คาเฟ่",  # EN: Café
    "label_address": "ที่อยู่",  # EN: Address
    "label_pickup": "เวลารับสินค้า",  # EN: Pickup
    "label_term": "วันที่และเวลา",  # EN: Date and time
    "label_guests": "จำนวนแขก",  # EN: Guests
    "label_table": "โต๊ะ",  # EN: Table
    "label_comment": "ความคิดเห็นของคุณ",  # EN: Your comment
    "label_status": "สถานะ",  # EN: Status
    "status_awaiting": "รอการยืนยัน",  # EN: Awaiting confirmation
    "badge_reminder": "การแจ้งเตือน",  # EN: Reminder
    "table_standard": "โต๊ะมาตรฐาน",  # EN: Standard table
    "table_communal": "โต๊ะรวม",  # EN: Communal table
    "table_special": "โต๊ะพิเศษ",  # EN: Special table
    "table_default": "โต๊ะ",  # EN: Table
    "table_desc": "{type}, {seats} ที่นั่ง",  # EN: {type}, {seats} seats
    "owner_note": "ข้อความจากคาเฟ่: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ได้รับคำสั่งซื้อแล้ว – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "คำสั่งซื้อของคุณกำลังรอดำเนินการ",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "ขอบคุณ! คำสั่งซื้อของคุณได้รับการบันทึกแล้วและกำลังรอให้ทางคาเฟ่จัดเตรียม สามารถชำระเงินได้ที่ร้านเมื่อมารับสินค้า",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "คุณสามารถยกเลิกคำสั่งซื้อได้ในบัญชีของคุณล่วงหน้าสูงสุด 30 นาทีก่อนเวลารับสินค้า",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "รอดำเนินการ",  # EN: Awaiting fulfilment
    "order_pending_preheader": "รับสินค้า {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "คำสั่งซื้อเสร็จสมบูรณ์ – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "ขอให้อร่อย!",  # EN: Enjoy!
    "order_completed_body": "คำสั่งซื้อของคุณเสร็จสมบูรณ์แล้ว ขอบคุณและหวังว่าจะได้พบคุณอีก!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "สำหรับคำสั่งซื้อนี้ เราได้เพิ่ม {points} คะแนนลงในโปรแกรมสะสมแต้มของคาเฟ่ให้โดยอัตโนมัติ",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "เสร็จสมบูรณ์",  # EN: Completed
    "order_completed_preheader": "คำสั่งซื้อของคุณเสร็จสมบูรณ์แล้ว ขอบคุณ!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "คำสั่งซื้อถูกยกเลิก – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "คำสั่งซื้อของคุณถูกยกเลิกแล้ว",  # EN: Your order has been cancelled
    "order_cancelled_badge": "ยกเลิกแล้ว",  # EN: Cancelled
    "order_cancelled_by_client": "คุณได้ยกเลิกคำสั่งซื้อนี้",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "คำสั่งซื้อถูกยกเลิกโดยทางคาเฟ่",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "คำสั่งซื้อถูกยกเลิกโดยอัตโนมัติเนื่องจากทางคาเฟ่ไม่ได้ดำเนินการให้เสร็จตามเวลาที่กำหนด",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "แจ้งเตือนการรับสินค้า – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "คำสั่งซื้อของคุณรอให้มารับอยู่",  # EN: Your order is waiting for pickup
    "order_reminder_body": "ขอแจ้งเตือนว่าคำสั่งซื้อของคุณพร้อมให้มารับเวลา {time} (ในอีกประมาณ 15 นาที)",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "รับสินค้าวันนี้เวลา {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ยืนยันการจองแล้ว – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ยืนยันการจองแล้ว",  # EN: Reservation confirmed
    "res_confirmed_badge": "ยืนยันแล้ว",  # EN: Confirmed
    "res_confirmed_preheader": "โต๊ะของคุณกำลังรออยู่: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "การจองโต๊ะของคุณได้รับการยืนยันทันที แล้วพบกันเร็วๆ นี้!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "ทางคาเฟ่ได้ยืนยันการจองของคุณแล้ว แล้วพบกันเร็วๆ นี้!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "คุณสามารถยกเลิกการจองได้ในบัญชีของคุณล่วงหน้าสูงสุด 30 นาทีก่อนเวลาเริ่มต้น",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "ส่งคำขอจองแล้ว – รอการยืนยัน – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "ส่งคำขอจองแล้ว",  # EN: Reservation request sent
    "res_pending_body": "คำขอจองของคุณถูกส่งไปยังคาเฟ่แล้ว เราจะแจ้งให้คุณทราบทางอีเมลเมื่อทางคาเฟ่พิจารณาแล้ว",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "วันที่: {when}",  # EN: Date: {when}
    "res_declined_subject": "การจองถูกปฏิเสธ – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "การจองของคุณถูกปฏิเสธ",  # EN: Your reservation was declined
    "res_declined_body": "ขออภัย ทางคาเฟ่ไม่สามารถรับการจองของคุณในเวลานี้ได้ กรุณาเลือกเวลาอื่น",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "ถูกปฏิเสธ",  # EN: Declined
    "res_declined_preheader": "ทางคาเฟ่ไม่สามารถรับการจองในเวลานี้ได้",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "การจองถูกยกเลิก – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "การจองของคุณถูกยกเลิกแล้ว",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "ยกเลิกแล้ว",  # EN: Cancelled
    "res_cancelled_by_client": "คุณได้ยกเลิกการจองนี้",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "การจองถูกยกเลิกโดยทางคาเฟ่",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "การจองหมดอายุแล้ว — ทางคาเฟ่ไม่ได้ตอบกลับก่อนถึงวันที่จอง",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "แจ้งเตือนการจอง – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "ใกล้ถึงเวลาจองของคุณแล้ว",  # EN: Your reservation is coming up
    "res_reminder_body": "ขอแจ้งเตือนการจองโต๊ะของคุณวันนี้เวลา {time} — กำลังจะเริ่มในไม่ช้า",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "จองวันนี้เวลา {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}