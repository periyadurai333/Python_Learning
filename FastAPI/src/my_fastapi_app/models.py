"""Pydantic v2 examples: validation, serialization, and computed fields."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, computed_field, field_validator, model_validator


class ChatRequest(BaseModel):
    """Strict input model with field and model-level validation."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    prompt: str = Field(min_length=3, max_length=2_000)
    temperature: float = Field(default=0.2, ge=0, le=2)
    max_tokens: int = Field(default=256, gt=0, le=4_096)

    @field_validator("prompt")
    @classmethod
    def prompt_must_contain_text(cls, value: str) -> str:
        if not value:
            raise ValueError("prompt must contain non-whitespace text")
        return value

    @model_validator(mode="after")
    def validate_generation_budget(self) -> "ChatRequest":
        if self.temperature > 1 and self.max_tokens < 64:
            raise ValueError("high temperature requires at least 64 max_tokens")
        return self


class ChatResponse(BaseModel):
    prompt: str
    answer: str
    created_at: datetime
    usage: dict[str, int]

    @computed_field
    @property
    def answer_length(self) -> int:
        return len(self.answer)


async def build_model_example(request: ChatRequest) -> ChatResponse:
    """Use model_dump/model_validate-friendly models at the API boundary."""
    answer = f"You asked: {request.prompt}"
    return ChatResponse(
        prompt=request.prompt,
        answer=answer,
        created_at=datetime.now(),
        usage={"prompt_tokens": len(request.prompt.split()), "completion_tokens": len(answer.split())},
    )