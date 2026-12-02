 # FastAPI Mechanics Lab

Runnable examples organized by topic:

- `my_fastapi_app/routers/core.py`: path and query parameters, request bodies, response models, and status codes.
- `my_fastapi_app/models.py`: Pydantic v2 `ConfigDict`, `Field`, field/model validators, `computed_field`, and `model_dump`.
- `my_fastapi_app/routers/concurrency.py`: non-blocking `async def`, `asyncio.sleep`, and concurrent I/O with `asyncio.gather`.
- `my_fastapi_app/dependencies.py` and `my_fastapi_app/routers/dependencies.py`: `Depends`, `Annotated`, per-request service creation, and AI-service injection.

## Run

```powershell
uv run fastapi dev src/my_fastapi_app/main.py
```

Then open <http://127.0.0.1:8000/docs>.

Useful requests:

```powershell
curl http://127.0.0.1:8000/core/items/7?search=offer
curl -X POST http://127.0.0.1:8000/models/chat -H "Content-Type: application/json" -d '{"prompt":"Explain await"}'
curl http://127.0.0.1:8000/concurrency/fan-out
curl -X POST http://127.0.0.1:8000/ai/complete -H "Content-Type: application/json" -d '{"prompt":"Summarize this"}'
```
