"""Maile — Portuguese (Português). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Olá!",  # EN: Hi!
    "signoff": "Com os melhores cumprimentos,\nA equipa Caffenacci",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Total",  # EN: Total
    "auto": "Esta mensagem foi enviada automaticamente — por favor, não responda.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Cafés, menus e reservas num só lugar",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}/{m}/{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} às {time}",  # EN: {date} at {time}
    "footer_local_time": "Os horários são apresentados na hora local do café.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Ver o café",  # EN: View the café
    "label_cafe": "Café",  # EN: Café
    "label_address": "Morada",  # EN: Address
    "label_pickup": "Levantamento",  # EN: Pickup
    "label_term": "Data e hora",  # EN: Date and time
    "label_guests": "Convidados",  # EN: Guests
    "label_table": "Mesa",  # EN: Table
    "label_comment": "O seu comentário",  # EN: Your comment
    "label_status": "Estado",  # EN: Status
    "status_awaiting": "A aguardar confirmação",  # EN: Awaiting confirmation
    "badge_reminder": "Lembrete",  # EN: Reminder
    "table_standard": "Mesa padrão",  # EN: Standard table
    "table_communal": "Mesa comunitária",  # EN: Communal table
    "table_special": "Mesa especial",  # EN: Special table
    "table_default": "Mesa",  # EN: Table
    "table_desc": "{type}, {seats} lugares",  # EN: {type}, {seats} seats
    "owner_note": "Mensagem do café: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Pedido recebido – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "O seu pedido está a aguardar preparação",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Obrigado! O seu pedido foi efetuado e está a aguardar preparação pelo café. O pagamento é feito no local, no momento do levantamento.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Pode cancelar o pedido na sua conta até 30 minutos antes da hora de levantamento.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "A aguardar preparação",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Levantamento {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Pedido concluído – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Bom apetite!",  # EN: Enjoy!
    "order_completed_body": "O seu pedido foi concluído. Obrigado e até breve!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "Por este pedido, adicionámos automaticamente {points} pts ao programa de fidelização do café.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Concluído",  # EN: Completed
    "order_completed_preheader": "O seu pedido foi concluído. Obrigado!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Pedido cancelado – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "O seu pedido foi cancelado",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Cancelado",  # EN: Cancelled
    "order_cancelled_by_client": "Cancelou este pedido.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "O pedido foi cancelado pelo café.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "O pedido foi cancelado automaticamente porque o café não o concluiu a tempo.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Lembrete de levantamento de pedido – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "O seu pedido está pronto para levantamento",  # EN: Your order is waiting for pickup
    "order_reminder_body": "Um lembrete de que o seu pedido está pronto para levantamento às {time} (dentro de cerca de 15 minutos).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Levantamento hoje às {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Reserva confirmada – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Reserva confirmada",  # EN: Reservation confirmed
    "res_confirmed_badge": "Confirmada",  # EN: Confirmed
    "res_confirmed_preheader": "A sua mesa está à espera: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "A sua reserva de mesa foi confirmada de imediato. Até breve!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "O café confirmou a sua reserva. Até breve!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Pode cancelar a reserva na sua conta até 30 minutos antes da hora de início.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Reserva enviada – a aguardar confirmação – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Pedido de reserva enviado",  # EN: Reservation request sent
    "res_pending_body": "O seu pedido de reserva foi enviado para o café. Informá-lo-emos por e-mail assim que o café tomar uma decisão.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Data: {when}",  # EN: Date: {when}
    "res_declined_subject": "Reserva recusada – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "A sua reserva foi recusada",  # EN: Your reservation was declined
    "res_declined_body": "Infelizmente, o café não pôde aceitar a sua reserva para este horário. Por favor, escolha outro horário.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Recusada",  # EN: Declined
    "res_declined_preheader": "O café não pôde aceitar a reserva para este horário.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Reserva cancelada – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "A sua reserva foi cancelada",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Cancelada",  # EN: Cancelled
    "res_cancelled_by_client": "Cancelou esta reserva.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "A reserva foi cancelada pelo café.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "A reserva expirou — o café não respondeu antes da data.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Lembrete de reserva – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "A sua reserva está a chegar",  # EN: Your reservation is coming up
    "res_reminder_body": "Um lembrete sobre a sua reserva de mesa hoje às {time} — está quase a começar.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Reserva hoje às {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}