from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db.models import Ticket
from backend.services.complaint_service import create_complaint


router = APIRouter(prefix="/complaints", tags=["Complaints"])


class ComplaintRequest(BaseModel):
    user_id: int
    title: str
    description: str
    building: str | None = None
    room: str | None = None


@router.post("/")
def submit_complaint(
    data: ComplaintRequest,
    db: Session = Depends(get_db)
):
    complaint = create_complaint(
        db,
        data.user_id,
        data.title,
        data.description,
        data.building,
        data.room
    )

    return {
        "message": "Complaint submitted successfully.",
        "ticket_id": complaint.id,
        "status": complaint.status
    }


@router.get("/{ticket_id}")
def view_complaint(
    ticket_id: int,
    db: Session = Depends(get_db)
):
    complaint = db.query(Ticket).filter(
        Ticket.id == ticket_id
    ).first()

    if not complaint:
        raise HTTPException(
            status_code=404,
            detail="Complaint not found."
        )

    return {
        "ticket_id": complaint.id,
        "user_id": complaint.user_id,
        "title": complaint.title,
        "description": complaint.description,
        "status": complaint.status,
        "building": complaint.building,
        "room": complaint.room
    }