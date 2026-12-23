
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import get_db
from app.memory import get_history, save_message
from app.rag import generate_answer
from app.booking import handle_booking

router = APIRouter()


class ChatRequest(BaseModel):
    session_id: str
    message: str


@router.post("/chat")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):

    message = request.message.lower()

    # Check whether a booking is active
    booking_key = "booking:" + request.session_id

    from app.memory import client as redis_client

    booking_active = redis_client.exists(booking_key)

    booking_keywords = [
        "book",
        "booking",
        "interview",
        "my name is",
        "my email is",
        "confirm",
        "cancel"
    ]

    is_booking_message = any(
        word in message for word in booking_keywords
    )

    # Handle booking messages
    if booking_active and is_booking_message:

        answer = handle_booking(
            request.message,
            request.session_id,
            db
        )

    elif is_booking_message:

        answer = handle_booking(
            request.message,
            request.session_id,
            db
        )

    else:

        # Normal RAG conversation
        history = get_history(request.session_id)

        answer = generate_answer(
            request.message,
            history
        )

    # Save conversation
    save_message(
        request.session_id,
        "user",
        request.message
    )

    save_message(
        request.session_id,
        "assistant",
        answer
    )

    return {
        "session_id": request.session_id,
        "question": request.message,
        "answer": answer
    }
