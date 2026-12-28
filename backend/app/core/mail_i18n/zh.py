"""Maile — Chinese (中文). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "您好！",  # EN: Hi!
    "signoff": "此致\nCaffenacci 团队",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "总计",  # EN: Total
    "auto": "此邮件为自动发送 — 请勿回复。",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "咖啡馆、菜单与预订一站式服务",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} {time}",  # EN: {date} at {time}
    "footer_local_time": "时间均按咖啡馆当地时间显示。",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "查看咖啡馆",  # EN: View the café
    "label_cafe": "咖啡馆",  # EN: Café
    "label_address": "地址",  # EN: Address
    "label_pickup": "自取",  # EN: Pickup
    "label_term": "日期和时间",  # EN: Date and time
    "label_guests": "宾客人数",  # EN: Guests
    "label_table": "餐桌",  # EN: Table
    "label_comment": "您的备注",  # EN: Your comment
    "label_status": "状态",  # EN: Status
    "status_awaiting": "等待确认",  # EN: Awaiting confirmation
    "badge_reminder": "提醒",  # EN: Reminder
    "table_standard": "标准餐桌",  # EN: Standard table
    "table_communal": "共享餐桌",  # EN: Communal table
    "table_special": "特色餐桌",  # EN: Special table
    "table_default": "餐桌",  # EN: Table
    "table_desc": "{type}，{seats} 个座位",  # EN: {type}, {seats} seats
    "owner_note": "来自咖啡馆的消息：{note}",  # EN: Message from the café: {note}
    "order_pending_subject": "已收到订单 – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "您的订单正在等待处理",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "谢谢！您的订单已提交，正在等待咖啡馆准备。您需要在自取时现场付款。",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "您可以在自取时间前至少 30 分钟在您的账户中取消订单。",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "等待处理",  # EN: Awaiting fulfilment
    "order_pending_preheader": "自取 {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "订单已完成 – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "请慢用！",  # EN: Enjoy!
    "order_completed_body": "您的订单已完成。感谢您的光临，期待再次见到您！",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "对于此订单，我们已自动向咖啡馆的会员积分计划添加 {points} 积分。",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "已完成",  # EN: Completed
    "order_completed_preheader": "您的订单已完成。谢谢！",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "订单已取消 – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "您的订单已取消",  # EN: Your order has been cancelled
    "order_cancelled_badge": "已取消",  # EN: Cancelled
    "order_cancelled_by_client": "您已取消此订单。",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "此订单已被咖啡馆取消。",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "由于咖啡馆未按时完成，订单已自动取消。",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "订单自取提醒 – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "您的订单正在等待自取",  # EN: Your order is waiting for pickup
    "order_reminder_body": "提醒您，您的订单将于 {time}（约 15 分钟后）准备好自取。",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "今天 {time} 自取 – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "预订已确认 – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "预订已确认",  # EN: Reservation confirmed
    "res_confirmed_badge": "已确认",  # EN: Confirmed
    "res_confirmed_preheader": "您的餐桌已备好：{when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "您的餐桌预订已立即确认。期待与您相见！",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "咖啡馆已确认您的预订。期待与您相见！",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "您可以在开始时间前至少 30 分钟在您的账户中取消预订。",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "预订已发送 – 等待确认 – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "预订请求已发送",  # EN: Reservation request sent
    "res_pending_body": "您的预订请求已发送至咖啡馆。一旦咖啡馆做出决定，我们将通过电子邮件通知您。",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "日期：{when}",  # EN: Date: {when}
    "res_declined_subject": "预订已被拒绝 – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "您的预订已被拒绝",  # EN: Your reservation was declined
    "res_declined_body": "很遗憾，咖啡馆无法接受您此时间的预订。请选择其他时间。",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "已拒绝",  # EN: Declined
    "res_declined_preheader": "咖啡馆无法接受此时间的预订。",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "预订已取消 – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "您的预订已取消",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "已取消",  # EN: Cancelled
    "res_cancelled_by_client": "您已取消此预订。",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "此预订已被咖啡馆取消。",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "预订已过期 — 咖啡馆未在日期前回复。",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "预订提醒 – {cafe}，{time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "您的预订即将开始",  # EN: Your reservation is coming up
    "res_reminder_body": "提醒您今天 {time} 的餐桌预订 — 即将开始。",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "今天 {time} 预订 – {cafe}",  # EN: Reservation today at {time} – {cafe}
}