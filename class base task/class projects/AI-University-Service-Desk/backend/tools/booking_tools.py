from datetime import datetime

from langchain_core.tools import tool

from backend.db.database import SessionLocal
from backend.services.booking_service import (
    check_room_availability as check_availability_service,
    create_room_booking as create_booking_service,
)


@tool
def check_room_availability(
    room_id: int,
    start_time: str,
    end_time: str
) -> str:
    """Check whether a university room is available for the requested time."""

    db = SessionLocal()

    try:
        start = datetime.fromisoformat(start_time)
        end = datetime.fromisoformat(end_time)

        available = check_availability_service(
            db, room_id, start, end
        )

        if available:
            return "The room is available."

        return "The room is not available."
    except ValueError as error:
        return f"Invalid date or time: {error}"
    finally:
        db.close()


@tool
def create_room_booking(
    user_id: int,
    room_id: int,
    start_time: str,
    end_time: str,
    purpose: str
) -> str:
    """Book an available university room for a student."""

    db = SessionLocal()

    try:
        start = datetime.fromisoformat(start_time)
        end = datetime.fromisoformat(end_time)

        booking = create_booking_service(
            db,
            user_id,
            room_id,
            start,
            end,
            purpose
        )

        return (
            f"Booking confirmed. Booking ID: {booking.id}. "
            f"Room ID: {booking.room_id}."
        )
    except ValueError as error:
        return str(error)
    finally:
        db.close()
        