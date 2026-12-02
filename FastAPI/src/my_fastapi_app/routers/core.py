"""Core request, response, path, query, and body examples."""

from typing import Annotated

from fastapi import APIRouter, Query, status
from pydantic import BaseModel, Field

router = APIRouter()


class ItemCreate(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    price: float = Field(gt=0)
    is_offer: bool = False


class ItemResponse(ItemCreate):
    item_id: int


@router.get("/items/{item_id}", response_model=ItemResponse)
async def get_item(
    item_id: int,
    search: Annotated[str | None, Query(max_length=50)] = None,
) -> ItemResponse:
    """Path parameters are converted and validated before this runs."""
    return ItemResponse(
        item_id=item_id,
        name=f"Item {item_id}",
        price=10.0,
        is_offer=search is not None,
    )


@router.post("/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
async def create_item(item: ItemCreate) -> ItemResponse:
    """A request body becomes a validated Pydantic model."""
    return ItemResponse(item_id=1, **item.model_dump())