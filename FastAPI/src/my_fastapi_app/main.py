from fastapi import FastAPI

from .routers import concurrency, core, dependencies, models

app = FastAPI(
    title="FastAPI Mechanics Lab",
    description="Small, runnable examples for learning FastAPI with Pydantic v2.",
    version="0.1.0",
)

app.include_router(core.router, prefix="/core", tags=["Core mechanics"])
app.include_router(models.router, prefix="/models", tags=["Pydantic v2"])
app.include_router(concurrency.router, prefix="/concurrency", tags=["Async and concurrency"])
app.include_router(dependencies.router, prefix="/ai", tags=["Dependency injection"])


@app.get("/", tags=["Health"])
async def read_root() -> dict[str, str]:
    return {"message": "FastAPI Mechanics Lab", "docs": "/docs"}

