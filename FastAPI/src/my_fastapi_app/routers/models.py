"""Endpoints that demonstrate Pydantic v2 request and response models."""

from fastapi import APIRouter

from ..models import ChatRequest, ChatResponse, build_model_example

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    return await build_model_example(request)