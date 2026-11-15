from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db.models import Booking
from backend.services.booking_service import (
    check_room_availability,
    create_room_booking,
)


router = APIRouter(prefix="/bookings", tags=["Bookings"])


class BookingRequest(BaseModel):
    user_id: int
    room_id: int
    start_time: datetime
    end_time: datetime
    purpose: str


@router.post("/availability")
def room_availability(
    room_id: int,
    start_time: datetime,
    end_time: datetime,
    db: Session = Depends(get_db)
):
    available = check_room_availability(
        db, room_id, start_time, end_time
    )

    return {"available": available}


@router.post("/")
def book_room(
    data: BookingRequest,
    db: Session = Depends(get_db)
):
    try:
        booking = create_room_booking(
            db,
            data.user_id,
            data.room_id,
            data.start_time,
            data.end_time,
            data.purpose
        )

        return {
            "message": "Booking confirmed.",
            "booking_id": booking.id,
            "status": booking.status
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@router.get("/{booking_id}")
def get_booking(
    booking_id: int,
    db: Session = Depends(get_db)
):
    booking = db.query(Booking).filter(
        Booking.id == booking_id
    ).first()

    if not booking:
        raise HTTPException(
            status_code=404,
            detail="Booking not found."
        )

    return {
        "booking_id": booking.id,
        "user_id": booking.user_id,
        "room_id": booking.room_id,
        "start_time": booking.start_time,
        "end_time": booking.end_time,
        "purpose": booking.purpose,
        "status": booking.status
    }