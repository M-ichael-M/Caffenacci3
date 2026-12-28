"""Maile — Norwegian (Norsk). Uzupełnij wartości; język włączy się sam, gdy nic nie będzie puste."""
STRINGS = {
    "hello": "Hei!",  # EN: Hi!
    "signoff": "Med vennlig hilsen,\nCaffenacci-teamet",  # EN: Best regards, ⏎ The Caffenacci team
    "total": "Totalt",  # EN: Total
    "auto": "Denne meldingen ble sendt automatisk — vennligst ikke svar på den.",  # EN: This message was sent automatically — please do not reply to it.
    "tagline": "Kafeer, menyer og reservasjoner på ett sted",  # EN: Cafés, menus and reservations in one place
    "date_format": "{d}.{m}.{y}",  # EN: {y}-{m}-{d}
    "decimal_sep": ",",  # EN: .
    "datetime_at": "{date} kl. {time}",  # EN: {date} at {time}
    "footer_local_time": "Tidene vises i kafeens lokale tid.",  # EN: Times are shown in the café's local time.
    "cta_view_cafe": "Se kafeen",  # EN: View the café
    "label_cafe": "Kafé",  # EN: Café
    "label_address": "Adresse",  # EN: Address
    "label_pickup": "Henting",  # EN: Pickup
    "label_term": "Dato og tid",  # EN: Date and time
    "label_guests": "Gjester",  # EN: Guests
    "label_table": "Bord",  # EN: Table
    "label_comment": "Din kommentar",  # EN: Your comment
    "label_status": "Status",  # EN: Status
    "status_awaiting": "Venter på bekreftelse",  # EN: Awaiting confirmation
    "badge_reminder": "Påminnelse",  # EN: Reminder
    "table_standard": "Standardbord",  # EN: Standard table
    "table_communal": "Fellesbord",  # EN: Communal table
    "table_special": "Spesialbord",  # EN: Special table
    "table_default": "Bord",  # EN: Table
    "table_desc": "{type}, {seats} sitteplasser",  # EN: {type}, {seats} seats
    "owner_note": "Melding fra kafeen: {note}",  # EN: Message from the café: {note}
    "order_pending_subject": "Bestilling mottatt – {cafe}",  # EN: Order received – {cafe}
    "order_pending_heading": "Bestillingen din venter på å bli behandlet",  # EN: Your order is awaiting fulfilment
    "order_pending_body": "Takk! Bestillingen din er lagt inn og venter på å bli tilberedt av kafeen. Betaling skjer på stedet ved henting.",  # EN: Thank you! Your order has been placed and is waiting to be prepared by the café. Payment is made on the spot, at pickup.
    "order_pending_note": "Du kan kansellere bestillingen på kontoen din frem til 30 minutter før hentetiden.",  # EN: You can cancel the order in your account up to 30 minutes before the pickup time.
    "order_pending_badge": "Venter på behandling",  # EN: Awaiting fulfilment
    "order_pending_preheader": "Henting {when} · {total}",  # EN: Pickup {when} · {total}
    "order_completed_subject": "Bestilling fullført – {cafe}",  # EN: Order completed – {cafe}
    "order_completed_heading": "Vel bekomme!",  # EN: Enjoy!
    "order_completed_body": "Bestillingen din er fullført. Takk og velkommen tilbake!",  # EN: Your order has been completed. Thank you and see you again!
    "order_completed_points": "For denne bestillingen la vi automatisk til {points} poeng i kafeens lojalitetsprogram.",  # EN: For this order we automatically added {points} pts to the café's loyalty programme.
    "order_completed_badge": "Fullført",  # EN: Completed
    "order_completed_preheader": "Bestillingen din er fullført. Takk!",  # EN: Your order has been completed. Thank you!
    "order_cancelled_subject": "Bestilling kansellert – {cafe}",  # EN: Order cancelled – {cafe}
    "order_cancelled_heading": "Bestillingen din er kansellert",  # EN: Your order has been cancelled
    "order_cancelled_badge": "Kansellert",  # EN: Cancelled
    "order_cancelled_by_client": "Du kansellerte denne bestillingen.",  # EN: You cancelled this order.
    "order_cancelled_by_owner": "Bestillingen ble kansellert av kafeen.",  # EN: The order was cancelled by the café.
    "order_cancelled_by_system": "Bestillingen ble automatisk kansellert fordi kafeen ikke fullførte den i tide.",  # EN: The order was cancelled automatically because the café did not complete it on time.
    "order_reminder_subject": "Påminnelse om henting av bestilling – {cafe}",  # EN: Order pickup reminder – {cafe}
    "order_reminder_heading": "Bestillingen din venter på henting",  # EN: Your order is waiting for pickup
    "order_reminder_body": "En påminnelse om at bestillingen din er klar for henting kl. {time} (om ca. 15 minutter).",  # EN: A reminder that your order is ready for pickup at {time} (in about 15 minutes).
    "order_reminder_preheader": "Henting i dag kl. {time} – {cafe}",  # EN: Pickup today at {time} – {cafe}
    "res_confirmed_subject": "Reservasjon bekreftet – {cafe}",  # EN: Reservation confirmed – {cafe}
    "res_confirmed_heading": "Reservasjon bekreftet",  # EN: Reservation confirmed
    "res_confirmed_badge": "Bekreftet",  # EN: Confirmed
    "res_confirmed_preheader": "Bordet ditt venter: {when}",  # EN: Your table is waiting: {when}
    "res_instant_body": "Bordreservasjonen din ble bekreftet med en gang. Vi ses snart!",  # EN: Your table reservation was confirmed right away. See you soon!
    "res_confirmed_by_cafe_body": "Kafeen har bekreftet reservasjonen din. Vi ses snart!",  # EN: The café has confirmed your reservation. See you soon!
    "res_cancel_note": "Du kan kansellere reservasjonen på kontoen din frem til 30 minutter før starttiden.",  # EN: You can cancel the reservation in your account up to 30 minutes before the start time.
    "res_pending_subject": "Reservasjon sendt – venter på bekreftelse – {cafe}",  # EN: Reservation sent – awaiting confirmation – {cafe}
    "res_pending_heading": "Reservasjonsforespørsel sendt",  # EN: Reservation request sent
    "res_pending_body": "Reservasjonsforespørselen din er sendt til kafeen. Vi gir deg beskjed på e-post så snart kafeen har tatt en beslutning.",  # EN: Your reservation request has been sent to the café. We will let you know by email once the café makes a decision.
    "res_pending_preheader": "Dato: {when}",  # EN: Date: {when}
    "res_declined_subject": "Reservasjon avslått – {cafe}",  # EN: Reservation declined – {cafe}
    "res_declined_heading": "Reservasjonen din ble avslått",  # EN: Your reservation was declined
    "res_declined_body": "Dessverre kunne ikke kafeen godta reservasjonen din på dette tidspunktet. Vennligst velg et annet tidspunkt.",  # EN: Unfortunately the café could not accept your reservation for this time. Please choose another time.
    "res_declined_badge": "Avslått",  # EN: Declined
    "res_declined_preheader": "Kafeen kunne ikke godta reservasjonen for dette tidspunktet.",  # EN: The café could not accept the reservation for this time.
    "res_cancelled_subject": "Reservasjon kansellert – {cafe}",  # EN: Reservation cancelled – {cafe}
    "res_cancelled_heading": "Reservasjonen din er kansellert",  # EN: Your reservation has been cancelled
    "res_cancelled_badge": "Kansellert",  # EN: Cancelled
    "res_cancelled_by_client": "Du kansellerte denne reservasjonen.",  # EN: You cancelled this reservation.
    "res_cancelled_by_owner": "Reservasjonen ble kansellert av kafeen.",  # EN: The reservation was cancelled by the café.
    "res_cancelled_by_system": "Reservasjonen utløp — kafeen svarte ikke før datoen.",  # EN: The reservation expired — the café did not respond before the date.
    "res_reminder_subject": "Påminnelse om reservasjon – {cafe}, {time}",  # EN: Reservation reminder – {cafe}, {time}
    "res_reminder_heading": "Reservasjonen din nærmer seg",  # EN: Your reservation is coming up
    "res_reminder_body": "En påminnelse om bordreservasjonen din i dag kl. {time} — den starter snart.",  # EN: A reminder about your table reservation today at {time} — it is starting soon.
    "res_reminder_preheader": "Reservasjon i dag kl. {time} – {cafe}",  # EN: Reservation today at {time} – {cafe}
}