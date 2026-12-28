"""Maile — Korean (한국어). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "안녕하세요!",  # EN: Hi!
    "signoff": "감사합니다.\nCaffenacci 팀 드림",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "합계",  # EN: Total
    "auto": "이 메시지는 자동으로 발송되었습니다 — 회신하지 마세요.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "카페, 메뉴 및 예약을 한곳에서",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}-{m}-{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} {time}",  # EN: {date} at {time}
    "footer_local_time": "시간은 카페의 현지 시간 기준으로 표시됩니다.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "카페 보기",  # EN: View the café
    "label_cafe": "카페",  # EN: Café
    "label_address": "주소",  # EN: Address
    "label_pickup": "픽업",  # EN: Pickup
    "label_term": "날짜 및 시간",  # EN: Date and time
    "label_guests": "인원",  # EN: Guests
    "label_table": "테이블",  # EN: Table
    "label_comment": "요청사항",  # EN: Your comment
    "label_status": "상태",  # EN: Status
    "status_awaiting": "확인 대기 중",  # EN: Awaiting confirmation
    "badge_reminder": "알림",  # EN: Reminder
    "table_standard": "일반 테이블",  # EN: Standard table
    "table_communal": "공용 테이블",  # EN: Communal table
    "table_special": "스페셜 테이블",  # EN: Special table
    "table_default": "테이블",  # EN: Table
    "table_desc": "{type}, {seats}석",  # EN: {type}, {seats} seats
    "owner_note": "카페 메시지: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "주문이 접수되었습니다 – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "주문이 준비 대기 중입니다",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "감사합니다! 주문이 접수되어 카페에서 준비를 기다리고 있습니다. 결제는 픽업 시 현장에서 진행됩니다.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "픽업 시간 30분 전까지 계정에서 주문을 취소할 수 있습니다.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "준비 대기 중",  # EN: Awaiting fulfilment
    "order_pending_preheader": "픽업 {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "주문이 완료되었습니다 – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "맛있게 드세요!",  # EN: Enjoy!
    "order_completed_body": "주문이 완료되었습니다. 이용해 주셔서 감사합니다. 다음에 또 뵙겠습니다!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "이번 주문으로 카페의 로열티 프로그램에 {points}포인트가 자동으로 적립되었습니다.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "완료됨",  # EN: Completed
    "order_completed_preheader": "주문이 완료되었습니다. 감사합니다!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "주문이 취소되었습니다 – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "주문이 취소되었습니다",  # EN: Your order has been cancelled
    "order_cancelled_badge": "취소됨",  # EN: Cancelled
    "order_cancelled_by_client": "이 주문을 취소하셨습니다.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "카페에서 주문을 취소했습니다.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "카페에서 제때 주문을 완료하지 못해 자동으로 취소되었습니다.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "주문 픽업 알림 – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "주문이 픽업 대기 중입니다",  # EN: Your order is waiting for pickup
    "order_reminder_body": "주문이 {time}에 픽업 준비가 완료될 예정입니다(약 15분 후).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "오늘 {time} 픽업 – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "예약이 확정되었습니다 – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "예약이 확정되었습니다",  # EN: Reservation confirmed
    "res_confirmed_badge": "확정됨",  # EN: Confirmed
    "res_confirmed_preheader": "테이블이 준비되어 있습니다: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "테이블 예약이 즉시 확정되었습니다. 곧 뵙겠습니다!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "카페에서 예약을 확정했습니다. 곧 뵙겠습니다!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "시작 시간 30분 전까지 계정에서 예약을 취소할 수 있습니다.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "예약 요청 발송됨 – 확인 대기 중 – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "예약 요청이 발송되었습니다",  # EN: Reservation request sent
    "res_pending_body": "예약 요청이 카페로 발송되었습니다. 카페에서 결정을 내리면 이메일로 알려드리겠습니다.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "날짜: {when}",  # EN: Date: {when}
    "res_declined_subject": "예약이 거절되었습니다 – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "예약이 거절되었습니다",  # EN: Your reservation was declined
    "res_declined_body": "죄송하지만 카페에서 해당 시간의 예약을 수락할 수 없었습니다. 다른 시간을 선택해 주세요.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "거절됨",  # EN: Declined
    "res_declined_preheader": "카페에서 해당 시간의 예약을 수락할 수 없었습니다.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "예약이 취소되었습니다 – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "예약이 취소되었습니다",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "취소됨",  # EN: Cancelled
    "res_cancelled_by_client": "이 예약을 취소하셨습니다.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "카페에서 예약을 취소했습니다.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "예약이 만료되었습니다 — 날짜 전에 카페에서 응답하지 않았습니다.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "예약 알림 – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "예약 시간이 다가오고 있습니다",  # EN: Your reservation is coming up
    "res_reminder_body": "오늘 {time}에 테이블 예약이 있습니다 — 곧 시작됩니다.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "오늘 {time} 예약 – {cafe}",  # EN: Reservation today at {time} – {cafe}
}