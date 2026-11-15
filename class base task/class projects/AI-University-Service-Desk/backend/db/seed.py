
from backend.db.database import SessionLocal
from backend.db.models import (
    Room,
    DetectiveCase,
    DetectivePerson,
)


# ==========================================
# UNIVERSITY SERVICE DESK DEFAULT ROOMS
# ==========================================

DEFAULT_ROOMS = [
    {
        "name": "Lecture Hall 1",
        "building": "Main Building",
        "capacity": 100,
    },
    {
        "name": "Computer Lab 1",
        "building": "IT Building",
        "capacity": 40,
    },
    {
        "name": "Seminar Room 1",
        "building": "Main Building",
        "capacity": 30,
    },
    {
        "name": "Lecture Hall 2",
        "building": "Science Building",
        "capacity": 80,
    },
]


# ==========================================
# DETECTIVE WORKSPACE FICTIONAL CASES
# ==========================================

DEFAULT_CASES = [
    {
        "id": "CASE-LAPTOP",
        "title": "Missing Laptop",
        "description": (
            "A university laptop was reported missing. "
            "It was last seen in Lab 4. The investigation "
            "includes fictional witness statements and CCTV "
            "timeline evidence."
        ),
    },
    {
        "id": "CASE-FOLDER",
        "title": "Missing Blue Folder",
        "description": (
            "A blue folder containing fictional office "
            "documents went missing from Room 202. "
            "The investigation includes office access records."
        ),
    },
    {
        "id": "CASE-TXN",
        "title": "Unexplained Transaction",
        "description": (
            "A fictional transaction identified as TX-209 "
            "requires investigation. Available evidence includes "
            "receipts and timestamps."
        ),
    },
]


DEFAULT_PEOPLE = [
    {
        "case_id": "CASE-LAPTOP",
        "name": "Ali Hassan",
        "role": "Lab Assistant",
        "fictional_details": (
            "Fictional witness. Reported seeing the laptop "
            "in Lab 4 earlier that day."
        ),
    },
    {
        "case_id": "CASE-LAPTOP",
        "name": "Sara Ahmed",
        "role": "Student Witness",
        "fictional_details": (
            "Fictional witness. Was present near Lab 4."
        ),
    },
    {
        "case_id": "CASE-FOLDER",
        "name": "Hina Malik",
        "role": "Office Assistant",
        "fictional_details": (
            "Fictional witness. Works near Room 202."
        ),
    },
    {
        "case_id": "CASE-FOLDER",
        "name": "Usman Tariq",
        "role": "Office Staff",
        "fictional_details": (
            "Fictional witness. Has a fictional office access record."
        ),
    },
    {
        "case_id": "CASE-TXN",
        "name": "Ayesha Noor",
        "role": "Accounts Assistant",
        "fictional_details": (
            "Fictional staff member associated with the "
            "TX-209 training scenario."
        ),
    },
]


# ==========================================
# SEED UNIVERSITY ROOMS
# ==========================================

def seed_rooms():
    db = SessionLocal()

    try:
        for room_data in DEFAULT_ROOMS:
            existing_room = db.query(Room).filter(
                Room.name == room_data["name"]
            ).first()

            if not existing_room:
                db.add(Room(**room_data))

        db.commit()
        print("Default rooms are ready.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# ==========================================
# SEED DETECTIVE CASES AND PEOPLE
# ==========================================

def seed_detective_data():
    db = SessionLocal()

    try:
        for case_data in DEFAULT_CASES:
            existing_case = db.query(DetectiveCase).filter(
                DetectiveCase.id == case_data["id"]
            ).first()

            if not existing_case:
                db.add(DetectiveCase(**case_data))

        db.flush()

        for person_data in DEFAULT_PEOPLE:
            existing_person = db.query(DetectivePerson).filter(
                DetectivePerson.case_id == person_data["case_id"],
                DetectivePerson.name == person_data["name"]
            ).first()

            if not existing_person:
                db.add(DetectivePerson(**person_data))

        db.commit()
        print("Detective cases and fictional people are ready.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
