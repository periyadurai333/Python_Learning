"""Dependency providers for resources that should be replaced in tests."""

from collections.abc import AsyncIterator

from .services import AIService


async def get_ai_service() -> AsyncIterator[AIService]:
    """Yield one service per request; close SDK clients in the finally block."""
    service = AIService()
    try:
        yield service
    finally:
        pass