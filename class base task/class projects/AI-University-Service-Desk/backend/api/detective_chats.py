
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.db.models import (
    DetectiveCase,
    DetectiveChat,
    DetectiveMessage,
    InvestigationNote,
)


router = APIRouter(
    prefix="/api/chats",
    tags=["Detective Chats"],
)


class CreateChatRequest(BaseModel):
    case_id: str
    title: str = "New Investigation"


class UpdateChatRequest(BaseModel):
    title: str


# ==========================================
# 1. CREATE CHAT
# POST /api/chats
# ==========================================

@router.post("/")
def create_chat(
    data: CreateChatRequest,
    db: Session = Depends(get_db),
):
    case = db.query(DetectiveCase).filter(
        DetectiveCase.id == data.case_id
    ).first()

    if not case:
        raise HTTPException(
            status_code=404,
            detail="Investigation case not found.",
        )

    chat = DetectiveChat(
        id=str(uuid4()),
        case_id=data.case_id,
        title=data.title,
    )

    db.add(chat)
    db.commit()
    db.refresh(chat)

    return {
        "chat_id": chat.id,
        "case_id": chat.case_id,
        "title": chat.title,
        "created_at": chat.created_at,
    }


# ==========================================
# 2. GET ALL CHATS
# GET /api/chats
# ==========================================

@router.get("/")
def get_chats(db: Session = Depends(get_db)):
    chats = db.query(DetectiveChat).order_by(
        DetectiveChat.updated_at.desc()
    ).all()

    return [
        {
            "chat_id": chat.id,
            "case_id": chat.case_id,
            "title": chat.title,
            "created_at": chat.created_at,
            "updated_at": chat.updated_at,
        }
        for chat in chats
    ]


# ==========================================
# 3. GET CHAT MESSAGES
# GET /api/chats/{chat_id}/messages
# ==========================================

@router.get("/{chat_id}/messages")
def get_chat_messages(
    chat_id: str,
    db: Session = Depends(get_db),
):
    chat = db.query(DetectiveChat).filter(
        DetectiveChat.id == chat_id
    ).first()

    if not chat:
        raise HTTPException(
            status_code=404,
            detail="Chat not found.",
        )

    messages = db.query(DetectiveMessage).filter(
        DetectiveMessage.chat_id == chat_id
    ).order_by(DetectiveMessage.created_at.asc()).all()

    return [
        {
            "message_id": message.id,
            "role": message.role,
            "content": message.content,
            "created_at": message.created_at,
        }
        for message in messages
    ]


# ==========================================
# 4. RENAME CHAT
# PATCH /api/chats/{chat_id}
# ==========================================

@router.patch("/{chat_id}")
def update_chat(
    chat_id: str,
    data: UpdateChatRequest,
    db: Session = Depends(get_db),
):
    chat = db.query(DetectiveChat).filter(
        DetectiveChat.id == chat_id
    ).first()

    if not chat:
        raise HTTPException(
            status_code=404,
            detail="Chat not found.",
        )

    if not data.title.strip():
        raise HTTPException(
            status_code=400,
            detail="Chat title cannot be empty.",
        )

    chat.title = data.title.strip()
    db.commit()
    db.refresh(chat)

    return {
        "chat_id": chat.id,
        "title": chat.title,
        "message": "Chat updated successfully.",
    }


# ==========================================
# 5. DELETE CHAT
# DELETE /api/chats/{chat_id}
# ==========================================

@router.delete("/{chat_id}")
def delete_chat(
    chat_id: str,
    db: Session = Depends(get_db),
):
    chat = db.query(DetectiveChat).filter(
        DetectiveChat.id == chat_id
    ).first()

    if not chat:
        raise HTTPException(
            status_code=404,
            detail="Chat not found.",
        )

    db.query(DetectiveMessage).filter(
        DetectiveMessage.chat_id == chat_id
    ).delete(synchronize_session=False)

    db.query(InvestigationNote).filter(
        InvestigationNote.chat_id == chat_id
    ).delete(synchronize_session=False)

    db.delete(chat)
    db.commit()

    return {
        "success": True,
        "message": "Chat and its messages deleted successfully.",
    }
