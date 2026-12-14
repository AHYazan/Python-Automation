from fastapi import APIRouter

from app.models import (
    ChatRequest,
    ChatResponse
)

from app.services.rag_service import (
    ask_question
)

router = APIRouter()

@router.post(
    "/chat",
    response_model=ChatResponse
)
async def chat(
    request: ChatRequest
):

    result = ask_question(
        request.question
    )

    return ChatResponse(
        answer=result["answer"],
        sources=result["sources"]
    )