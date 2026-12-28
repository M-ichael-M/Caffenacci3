"""Maile — Japanese (日本語). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "こんにちは！",  # EN: Hi!
    "signoff": "よろしくお願いいたします。\nCaffenacci チーム",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "合計",  # EN: Total
    "auto": "このメールは自動送信されています。返信はできません。",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "カフェ、メニュー、予約をひとつの場所で",  # EN: Cafés, menus and reservations in one place
    "date_format": "{y}/{m}/{d}",  # EN: {y}-{m}-{d}
    "decimal_sep": ".",  # EN: .
    "datetime_at": "{date} {time}",  # EN: {date} at {time}
    "footer_local_time": "日時はカフェの現地時間で表示されています。",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "カフェを見る",  # EN: View the café
    "label_cafe": "カフェ",  # EN: Café
    "label_address": "住所",  # EN: Address
    "label_pickup": "受け取り",  # EN: Pickup
    "label_term": "日時",  # EN: Date and time
    "label_guests": "人数",  # EN: Guests
    "label_table": "テーブル",  # EN: Table
    "label_comment": "コメント",  # EN: Your comment
    "label_status": "ステータス",  # EN: Status
    "status_awaiting": "確認待ち",  # EN: Awaiting confirmation
    "badge_reminder": "リマインダー",  # EN: Reminder
    "table_standard": "通常テーブル",  # EN: Standard table
    "table_communal": "相席テーブル",  # EN: Communal table
    "table_special": "特別テーブル",  # EN: Special table
    "table_default": "テーブル",  # EN: Table
    "table_desc": "{type}（{seats}席）",  # EN: {type}, {seats} seats
    "owner_note": "カフェからのメッセージ: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "ご注文を受け付けました – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "ご注文の準備をお待ちしています",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "ありがとうございます！ご注文を承りました。カフェでの準備をお待ちください。お支払いは受け取り時に店頭でお願いいたします。",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "受け取り時刻の30分前まで、アカウントから注文をキャンセルできます。",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "準備待ち",  # EN: Awaiting fulfilment
    "order_pending_preheader": "受け取り: {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "ご注文が完了しました – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "どうぞお楽しみください！",  # EN: Enjoy!
    "order_completed_body": "ご注文が完了しました。ご利用ありがとうございました。またのお越しをお待ちしております！",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "このご注文により、カフェのポイントプログラムに {points} ポイントが自動的に加算されました。",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "完了",  # EN: Completed
    "order_completed_preheader": "ご注文が完了しました。ありがとうございました！",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "ご注文がキャンセルされました – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "ご注文はキャンセルされました",  # EN: Your order has been cancelled
    "order_cancelled_badge": "キャンセル済み",  # EN: Cancelled
    "order_cancelled_by_client": "この注文をキャンセルしました。",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "この注文はカフェによりキャンセルされました。",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "カフェが時間内に準備を完了できなかったため、注文は自動的にキャンセルされました。",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "ご注文受け取りのリマインダー – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "ご注文の受け取り準備が整います",  # EN: Your order is waiting for pickup
    "order_reminder_body": "ご注文は {time}（約15分後）に受け取り可能となります。",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "本日 {time} 受け取り – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "ご予約が確定しました – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "ご予約確定",  # EN: Reservation confirmed
    "res_confirmed_badge": "確定済み",  # EN: Confirmed
    "res_confirmed_preheader": "お席をご用意しています: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "テーブルのご予約はすぐに確定されました。ご来店をお待ちしております！",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "カフェがご予約を確定しました。ご来店をお待ちしております！",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "開始時刻の30分前まで、アカウントから予約をキャンセルできます。",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "予約リクエスト送信 – 確認待ち – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "予約リクエストを送信しました",  # EN: Reservation request sent
    "res_pending_body": "ご予約のリクエストをカフェに送信しました。カフェの判断が確定次第、メールでお知らせします。",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "日時: {when}",  # EN: Date: {when}
    "res_declined_subject": "ご予約が辞退されました – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "ご予約は承れませんでした",  # EN: Your reservation was declined
    "res_declined_body": "申し訳ございませんが、この時間のご予約を承ることができませんでした。別の時間をお選びください。",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "辞退",  # EN: Declined
    "res_declined_preheader": "この時間のご予約を承ることができませんでした。",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "ご予約がキャンセルされました – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "ご予約はキャンセルされました",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "キャンセル済み",  # EN: Cancelled
    "res_cancelled_by_client": "この予約をキャンセルしました。",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "この予約はカフェによりキャンセルされました。",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "カフェから期日までに返答がなかったため、予約は期限切れとなりました。",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "ご予約のリマインダー – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "まもなくご予約の時間です",  # EN: Your reservation is coming up
    "res_reminder_body": "本日 {time} からのテーブル予約のリマインダーです。まもなく開始時刻となります。",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "本日 {time} より予約 – {cafe}",  # EN: Reservation today at {time} – {cafe}
}