from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from backend.db.database import get_db
from backend.services.conversation_service import (
    create_conversation,
    get_user_conversations,
    get_conversation_messages,
)


router = APIRouter(prefix="/conversations", tags=["Conversations"])


class ConversationRequest(BaseModel):
    user_id: int
    title: str = "New Conversation"


@router.post("/")
def new_conversation(
    data: ConversationRequest,
    db: Session = Depends(get_db)
):
    conversation = create_conversation(
        db,
        data.user_id,
        data.title
    )

    return {
        "conversation_id": conversation.id,
        "title": conversation.title
    }


@router.get("/user/{user_id}")
def user_conversations(
    user_id: int,
    db: Session = Depends(get_db)
):
    conversations = get_user_conversations(db, user_id)

    return [
        {
            "conversation_id": item.id,
            "title": item.title,
            "created_at": item.created_at
        }
        for item in conversations
    ]


@router.get("/{conversation_id}/messages")
def conversation_messages(
    conversation_id: int,
    db: Session = Depends(get_db)
):
    messages = get_conversation_messages(db, conversation_id)

    if not messages:
        raise HTTPException(
            status_code=404,
            detail="No messages found."
        )

    return [
        {
            "message_id": item.id,
            "sender": item.sender,
            "content": item.content,
            "created_at": item.created_at
        }
        for item in messages
    ]