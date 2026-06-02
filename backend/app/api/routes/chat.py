from fastapi import APIRouter, HTTPException

from app.api.deps import CurrentUser, DbSession
from app.models.entities import ChatMessage, ChatSession
from app.schemas.chat import (
    ChatMessageCreate,
    ChatMessageRead,
    ChatResponse,
    ChatSessionCreate,
    ChatSessionRead,
)
from app.services.chatbot import HeartHealthChatbot

router = APIRouter()
chatbot = HeartHealthChatbot()


@router.post("/sessions", response_model=ChatSessionRead)
def create_session(
    payload: ChatSessionCreate,
    db: DbSession,
    current_user: CurrentUser,
) -> ChatSession:
    session = ChatSession(user_id=current_user.id, title=payload.title)
    db.add(session)
    db.commit()
    db.refresh(session)
    return session


@router.post("/sessions/{session_id}/messages", response_model=ChatResponse)
def create_message(
    session_id: int,
    payload: ChatMessageCreate,
    db: DbSession,
    current_user: CurrentUser,
) -> ChatResponse:
    session = (
        db.query(ChatSession)
        .filter(ChatSession.id == session_id, ChatSession.user_id == current_user.id)
        .first()
    )
    if not session:
        raise HTTPException(status_code=404, detail="Chat session not found")

    history = [
        {"role": item.role, "content": item.content}
        for item in session.messages[-8:]
        if item.role in {"user", "assistant"}
    ]
    db.add(ChatMessage(session_id=session.id, role="user", content=payload.content))
    reply, escalated = chatbot.respond(payload.content, history)
    assistant_message = ChatMessage(
        session_id=session.id,
        role="assistant",
        content=reply,
        safety_label="emergency_escalation" if escalated else "standard",
    )
    db.add(assistant_message)
    db.commit()
    db.refresh(assistant_message)
    return ChatResponse(
        message=ChatMessageRead.model_validate(assistant_message),
        escalated=escalated,
    )
