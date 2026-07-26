from extraction.schema import SupportTicket

ticket = SupportTicket(
    ticket_id=1,
    category="Container",
    priority="Critical",
    sentiment="Bad",
    summary="Error"
)

print(ticket)