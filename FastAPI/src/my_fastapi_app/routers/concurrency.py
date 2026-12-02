"""Async I/O and concurrency examples."""

import asyncio
import time

from fastapi import APIRouter, Query

router = APIRouter()


async def fetch_source(source: str, delay: float) -> dict[str, str | float]:
    """Simulate independent I/O without blocking the event loop."""
    await asyncio.sleep(delay)
    return {"source": source, "result": f"data from {source}", "delay": delay}


@router.get("/fan-out")
async def fan_out(
    delay: float = Query(default=0.01, ge=0, le=1),
) -> dict[str, float | list[dict[str, str | float]]]:
    """gather starts independent I/O together, so elapsed time is near max(delay)."""
    started = time.perf_counter()
    results = await asyncio.gather(
        fetch_source("catalog", delay),
        fetch_source("reviews", delay),
        fetch_source("inventory", delay),
    )
    return {"elapsed_seconds": round(time.perf_counter() - started, 4), "results": results}