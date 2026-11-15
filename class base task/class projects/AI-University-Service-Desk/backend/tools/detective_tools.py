
from langchain_core.tools import tool

from backend.db.database import SessionLocal
from backend.db.models import (
    DetectiveCase,
    DetectiveChat,
    DetectivePerson,
    InvestigationNote,
)

from backend.rag.detective_retriever import (
    search_evidence as retrieve_evidence,
)


# ==========================================
# TOOL 1: SEARCH EVIDENCE
# ==========================================

@tool
def search_evidence(case_id: str, query: str) -> list:
    """Search fictional evidence belonging only to the specified case."""

    db = SessionLocal()

    try:
        case = db.query(DetectiveCase).filter(
            DetectiveCase.id == case_id
        ).first()

        if not case:
            return {"error": "Case not found."}

    finally:
        db.close()

    return retrieve_evidence(
        case_id=case_id,
        query=query,
        limit=5,
    )


# ==========================================
# TOOL 2: GET PERSON DETAILS
# ==========================================

@tool
def get_person_details(case_id: str, name: str) -> list:
    """Find fictional people associated with a specific investigation case."""

    db = SessionLocal()

    try:
        people = db.query(DetectivePerson).filter(
            DetectivePerson.case_id == case_id,
            DetectivePerson.name.ilike(f"%{name}%")
        ).all()

        return [
            {
                "name": person.name,
                "role": person.role,
                "details": person.fictional_details,
                "case_id": person.case_id,
            }
            for person in people
        ]

    finally:
        db.close()


# ==========================================
# TOOL 3: GET CASE TIMELINE
# ==========================================

@tool
def get_case_timeline(case_id: str) -> list:
    """Retrieve evidence relevant to the chronological timeline of a case."""

    return retrieve_evidence(
        case_id=case_id,
        query=(
            "Chronological timeline of events, dates, timestamps, "
            "CCTV records, access records, receipts and reported events"
        ),
        limit=10,
    )


# ==========================================
# TOOL 4: SAVE INVESTIGATION NOTE
# ==========================================

@tool
def save_investigation_note(
    case_id: str,
    chat_id: str,
    note: str,
) -> dict:
    """Save an investigation note for a valid chat and its associated case."""

    db = SessionLocal()

    try:
        case = db.query(DetectiveCase).filter(
            DetectiveCase.id == case_id
        ).first()

        if not case:
            return {"error": "Case not found."}

        chat = db.query(DetectiveChat).filter(
            DetectiveChat.id == chat_id,
            DetectiveChat.case_id == case_id,
        ).first()

        if not chat:
            return {"error": "Chat not found for this case."}

        if not note.strip():
            return {"error": "Note cannot be empty."}

        investigation_note = InvestigationNote(
            case_id=case_id,
            chat_id=chat_id,
            note=note.strip(),
        )

        db.add(investigation_note)
        db.commit()
        db.refresh(investigation_note)

        return {
            "success": True,
            "note_id": investigation_note.id,
            "case_id": case_id,
            "message": "Investigation note saved successfully.",
        }

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# ==========================================
# EXPORT FOUR DETECTIVE TOOLS
# ==========================================

EVIDENCE_ANALYST_TOOLS = [
    search_evidence,
    get_person_details,
]

INVESTIGATION_ASSISTANT_TOOLS = [
    get_case_timeline,
    save_investigation_note,
]
