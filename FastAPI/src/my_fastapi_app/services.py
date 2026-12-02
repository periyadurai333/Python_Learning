"""Services used by the dependency injection examples."""

import asyncio


class AIService:
    """A deliberately small stand-in for an SDK-backed AI client."""

    def __init__(self, provider: str = "demo-model") -> None:
        self.provider = provider

    async def complete(self, prompt: str) -> str:
        await asyncio.sleep(0)
        return f"[{self.provider}] {prompt}"