from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db.models import User, Ticket, Booking


router = APIRouter(prefix="/students", tags=["Students"])


@router.get("/{user_id}")
def get_student(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.id == user_id,
        User.role == "student"
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="Student not found."
        )

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "role": user.role
    }


@router.get("/{user_id}/dashboard")
def student_dashboard(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        User.id == user_id,
        User.role == "student"
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="Student not found."
        )

    complaints = db.query(Ticket).filter(
        Ticket.user_id == user_id
    ).count()

    bookings = db.query(Booking).filter(
        Booking.user_id == user_id
    ).count()

    return {
        "student_name": user.name,
        "total_complaints": complaints,
        "total_bookings": bookings
    }