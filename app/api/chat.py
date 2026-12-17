import time
import uuid

from fastapi import APIRouter

from app.core.schemas import ChatRequest, ChatResponse, Choice, Message, Usage

router = APIRouter(prefix="/v1")


@router.post("/chat/completions", response_model=ChatResponse)
async def chat_completions(req: ChatRequest):
    return ChatResponse(
        id=f"chatcmpl-{uuid.uuid4().hex[:12]}",
        created=int(time.time()),
        model=req.model,
        choices=[
            Choice(
                index=0,
                message=Message(role="assistant", content="Hello from the gateway (stub)"),
            )
        ],
        usage=Usage(prompt_tokens=0, completion_tokens=0, total_tokens=0),
    )