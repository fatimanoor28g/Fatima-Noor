from datetime import datetime

from backend.db.models import Ticket, AuditLog


def create_complaint(
    db,
    user_id: int,
    title: str,
    description: str,
    building: str = None,
    room: str = None
):
    complaint = Ticket(
        user_id=user_id,
        title=title,
        description=description,
        building=building,
        room=room,
        status="open"
    )

    db.add(complaint)
    db.flush()

    db.add(
        AuditLog(
            user_id=user_id,
            action="complaint_created",
            entity_type="ticket",
            entity_id=complaint.id,
            details=f"Complaint created: {title}"
        )
    )

    db.commit()
    db.refresh(complaint)

    return complaint


def get_complaint(db, ticket_id: int):
    return db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()


def update_complaint_status(
    db,
    ticket_id: int,
    status: str,
    updated_by: int = None
):
    allowed_statuses = {"open", "in_progress", "resolved"}

    if status not in allowed_statuses:
        raise ValueError("Invalid complaint status.")

    complaint = get_complaint(db, ticket_id)

    if not complaint:
        return None

    old_status = complaint.status
    complaint.status = status
    complaint.updated_at = datetime.utcnow()

    db.add(
        AuditLog(
            user_id=updated_by,
            action="complaint_status_updated",
            entity_type="ticket",
            entity_id=complaint.id,
            details=f"Status changed from {old_status} to {status}"
        )
    )

    db.commit()
    db.refresh(complaint)

    return complaint