
from langchain.tools import tool

from backend.database import (
    create_ticket as db_create_ticket,
    get_ticket as db_get_ticket,
    update_ticket as db_update_ticket
)


@tool
def search_knowledge(query: str) -> str:
    """Search the knowledge base for product, shipping and return policy information."""

    # Astra DB integration baad mein add hogi
    from backend.vector_store import search_knowledge_base

    results = search_knowledge_base(query)

    if not results:
        return "No relevant information found in the knowledge base."

    return results


@tool
def create_ticket(issue: str, order_id: str = "") -> str:
    """Create a customer support ticket for a reported issue."""

    ticket = db_create_ticket(
        issue=issue,
        order_id=order_id or None
    )

    return (
        f"Ticket created successfully. "
        f"Ticket ID: {ticket['ticket_id']}. "
        f"Status: {ticket['status']}."
    )


@tool
def get_ticket(ticket_id: str) -> str:
    """Retrieve customer support ticket details using its ticket ID."""

    ticket = db_get_ticket(ticket_id)

    if not ticket:
        return "Ticket not found. Please check the ticket ID."

    return str(ticket)


@tool
def update_ticket(
    ticket_id: str,
    status: str = None,
    notes: str = None
) -> str:
    """Update the status or notes of an existing support ticket."""

    try:
        ticket = db_update_ticket(
            ticket_id=ticket_id,
            status=status,
            notes=notes
        )

        if not ticket:
            return "Ticket not found."

        return f"Ticket updated successfully: {ticket}"

    except ValueError as error:
        return str(error)


# Exactly four tools for the assignment
support_tools = [
    search_knowledge,
    create_ticket,
    get_ticket,
    update_ticket
]
