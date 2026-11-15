from langchain_core.tools import tool

from backend.db.database import SessionLocal
from backend.services.complaint_service import (
    create_complaint as create_complaint_service,
    get_complaint as get_complaint_service,
    update_complaint_status as update_status_service,
)


@tool
def create_complaint(
    user_id: int,
    title: str,
    description: str,
    building: str = "",
    room: str = ""
) -> str:
    """Create a university complaint for a student."""

    db = SessionLocal()

    try:
        complaint = create_complaint_service(
            db,
            user_id,
            title,
            description,
            building or None,
            room or None
        )

        return (
            f"Complaint created successfully. "
            f"Ticket ID: {complaint.id}. "
            f"Status: {complaint.status}."
        )
    finally:
        db.close()


@tool
def get_complaint(ticket_id: int) -> str:
    """Get the details and current status of a complaint."""

    db = SessionLocal()

    try:
        complaint = get_complaint_service(db, ticket_id)

        if not complaint:
            return "Complaint not found."

        return (
            f"Ticket ID: {complaint.id}\n"
            f"Title: {complaint.title}\n"
            f"Description: {complaint.description}\n"
            f"Status: {complaint.status}"
        )
    finally:
        db.close()


@tool
def update_complaint_status(
    ticket_id: int,
    status: str,
    updated_by: int = 0
) -> str:
    """Update a complaint status to open, in_progress, or resolved."""

    db = SessionLocal()

    try:
        complaint = update_status_service(
            db,
            ticket_id,
            status,
            updated_by or None
        )

        if not complaint:
            return "Complaint not found."

        return (
            f"Ticket {complaint.id} updated. "
            f"New status: {complaint.status}."
        )
    except ValueError as error:
        return str(error)
    finally:
        db.close()
        