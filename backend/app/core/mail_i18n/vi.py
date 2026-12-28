"""Maile — Vietnamese (Tiếng Việt). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Xin chào!",  # EN: Hi!
    "signoff": "Trân trọng,\nĐội ngũ Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Tổng cộng",  # EN: Total
    "auto": "Tin nhắn này được gửi tự động — vui lòng không trả lời.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Quán cà phê, thực đơn và đặt bàn tại một nơi",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} lúc {time}",  # EN: {date} at {time}
    "footer_local_time": "Thời gian được hiển thị theo giờ địa phương của quán cà phê.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Xem quán cà phê",  # EN: View the café
    "label_cafe": "Quán cà phê",  # EN: Café
    "label_address": "Địa chỉ",  # EN: Address
    "label_pickup": "Lấy hàng",  # EN: Pickup
    "label_term": "Ngày và giờ",  # EN: Date and time
    "label_guests": "Số khách",  # EN: Guests
    "label_table": "Bàn",  # EN: Table
    "label_comment": "Bình luận của bạn",  # EN: Your comment
    "label_status": "Trạng thái",  # EN: Status
    "status_awaiting": "Đang chờ xác nhận",  # EN: Awaiting confirmation
    "badge_reminder": "Nhắc nhở",  # EN: Reminder
    "table_standard": "Bàn tiêu chuẩn",  # EN: Standard table
    "table_communal": "Bàn chung",  # EN: Communal table
    "table_special": "Bàn đặc biệt",  # EN: Special table
    "table_default": "Bàn",  # EN: Table
    "table_desc": "{type}, {seats} chỗ ngồi",  # EN: {type}, {seats} seats
    "owner_note": "Tin nhắn từ quán cà phê: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Đã nhận đơn hàng – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Đơn hàng của bạn đang chờ thực hiện",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Cảm ơn bạn! Đơn hàng của bạn đã được đặt và đang chờ quán cà phê chuẩn bị. Thanh toán trực tiếp tại quầy khi lấy hàng.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Bạn có thể hủy đơn hàng trong tài khoản của mình trước thời gian lấy hàng tối đa 30 phút.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Đang chờ thực hiện",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Lấy hàng {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Đơn hàng đã hoàn tất – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Chúc ngon miệng!",  # EN: Enjoy!
    "order_completed_body": "Đơn hàng của bạn đã hoàn tất. Cảm ơn bạn và hẹn gặp lại!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Đối với đơn hàng này, chúng tôi đã tự động cộng {points} điểm vào chương trình khách hàng thân thiết của quán cà phê.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Đã hoàn tất",  # EN: Completed
    "order_completed_preheader": "Đơn hàng của bạn đã hoàn tất. Cảm ơn bạn!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Đơn hàng đã bị hủy – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Đơn hàng của bạn đã bị hủy",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Đã hủy",  # EN: Cancelled
    "order_cancelled_by_client": "Bạn đã hủy đơn hàng này.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Đơn hàng đã bị quán cà phê hủy.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Đơn hàng đã bị hủy tự động vì quán cà phê không hoàn tất đúng hạn.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Nhắc nhở lấy đơn hàng – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Đơn hàng của bạn đang chờ lấy",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Nhắc nhở rằng đơn hàng của bạn sẽ sẵn sàng để lấy lúc {time} (trong khoảng 15 phút nữa).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Lấy hàng hôm nay lúc {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Đặt bàn đã được xác nhận – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Đặt bàn đã được xác nhận",  # EN: Reservation confirmed
    "res_confirmed_badge": "Đã xác nhận",  # EN: Confirmed
    "res_confirmed_preheader": "Bàn của bạn đang chờ: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Đặt bàn của bạn đã được xác nhận ngay lập tức. Hẹn sớm gặp lại bạn!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Quán cà phê đã xác nhận đặt bàn của bạn. Hẹn sớm gặp lại bạn!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Bạn có thể hủy đặt bàn trong tài khoản của mình trước thời gian bắt đầu tối đa 30 phút.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Đã gửi yêu cầu đặt bàn – đang chờ xác nhận – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Đã gửi yêu cầu đặt bàn",  # EN: Reservation request sent
    "res_pending_body": "Yêu cầu đặt bàn của bạn đã được gửi đến quán cà phê. Chúng tôi sẽ thông báo cho bạn qua email khi quán đưa ra quyết định.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Ngày: {when}",  # EN: Date: {when}
    "res_declined_subject": "Đặt bàn bị từ chối – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Yêu cầu đặt bàn của bạn đã bị từ chối",  # EN: Your reservation was declined
    "res_declined_body": "Rất tiếc, quán cà phê không thể chấp nhận đặt bàn của bạn vào thời gian này. Vui lòng chọn thời gian khác.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Bị từ chối",  # EN: Declined
    "res_declined_preheader": "Quán cà phê không thể chấp nhận đặt bàn vào thời gian này.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Đặt bàn đã bị hủy – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Đặt bàn của bạn đã bị hủy",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Đã hủy",  # EN: Cancelled
    "res_cancelled_by_client": "Bạn đã hủy đặt bàn này.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Đặt bàn đã bị quán cà phê hủy.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Đặt bàn đã hết hạn — quán cà phê không phản hồi trước ngày đặt.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Nhắc nhở đặt bàn – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Lịch đặt bàn của bạn sắp bắt đầu",  # EN: Your reservation is coming up
    "res_reminder_body": "Nhắc nhở về lịch đặt bàn của bạn hôm nay lúc {time} — sắp đến giờ rồi.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Đặt bàn hôm nay lúc {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}