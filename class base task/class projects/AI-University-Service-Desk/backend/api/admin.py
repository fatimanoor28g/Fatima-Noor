from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db.models import User, Ticket, Booking, Room
from backend.services.complaint_service import update_complaint_status


router = APIRouter(prefix="/admin", tags=["Admin"])


class StatusUpdateRequest(BaseModel):
    status: str
    updated_by: int | None = None


@router.get("/dashboard")
def admin_dashboard(db: Session = Depends(get_db)):
    return {
        "total_students": db.query(User).filter(
            User.role == "student"
        ).count(),
        "total_complaints": db.query(Ticket).count(),
        "total_bookings": db.query(Booking).count(),
        "total_rooms": db.query(Room).count()
    }


@router.get("/complaints")
def all_complaints(db: Session = Depends(get_db)):
    complaints = db.query(Ticket).order_by(
        Ticket.created_at.desc()
    ).all()

    return [
        {
            "ticket_id": item.id,
            "user_id": item.user_id,
            "title": item.title,
            "status": item.status
        }
        for item in complaints
    ]


@router.patch("/complaints/{ticket_id}/status")
def change_complaint_status(
    ticket_id: int,
    data: StatusUpdateRequest,
    db: Session = Depends(get_db)
):
    try:
        complaint = update_complaint_status(
            db,
            ticket_id,
            data.status,
            data.updated_by
        )

        if not complaint:
            raise HTTPException(
                status_code=404,
                detail="Complaint not found."
            )

        return {
            "message": "Complaint status updated.",
            "ticket_id": complaint.id,
            "status": complaint.status
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))