from datetime import datetime

from backend.db.models import Room, Booking, AuditLog


def check_room_availability(
    db,
    room_id: int,
    start_time: datetime,
    end_time: datetime
):
    if start_time >= end_time:
        return False

    room = db.query(Room).filter(
        Room.id == room_id,
        Room.is_active == True
    ).first()

    if not room:
        return False

    conflict = db.query(Booking).filter(
        Booking.room_id == room_id,
        Booking.status == "confirmed",
        Booking.start_time < end_time,
        Booking.end_time > start_time
    ).first()

    return conflict is None


def create_room_booking(
    db,
    user_id: int,
    room_id: int,
    start_time: datetime,
    end_time: datetime,
    purpose: str
):
    if not check_room_availability(
        db, room_id, start_time, end_time
    ):
        raise ValueError("Room is not available.")

    booking = Booking(
        user_id=user_id,
        room_id=room_id,
        start_time=start_time,
        end_time=end_time,
        purpose=purpose,
        status="confirmed"
    )

    db.add(booking)
    db.flush()

    db.add(
        AuditLog(
            user_id=user_id,
            action="room_booking_created",
            entity_type="booking",
            entity_id=booking.id,
            details=f"Room {room_id} booked for {purpose}"
        )
    )

    db.commit()
    db.refresh(booking)

    return booking