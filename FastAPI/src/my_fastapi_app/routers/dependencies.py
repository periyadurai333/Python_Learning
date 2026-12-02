"""FastAPI Depends examples for AI service injection and testing overrides."""

from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from ..dependencies import get_ai_service
from ..services import AIService

router = APIRouter()


class AIRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=1_000)


class AIResponse(BaseModel):
    provider: str
    answer: str


@router.post("/complete", response_model=AIResponse)
async def complete(
    request: AIRequest,
    ai_service: Annotated[AIService, Depends(get_ai_service)],
) -> AIResponse:
    answer = await ai_service.complete(request.prompt)
    return AIResponse(provider=ai_service.provider, answer=answer)