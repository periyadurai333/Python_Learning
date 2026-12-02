from enum import Enum
from typing import Annotated

from fastapi import Body, Cookie, FastAPI, Header, Path, Query
from pydantic import AfterValidator
from model import *


app = FastAPI(title="FastAPI Learning Examples", version="0.1.0")


@app.get("/", tags=["Health"])
async def read_root() -> dict[str, str]:
    return {"message": "FastAPI Learning Examples", "docs": "/docs"}

@app.get("/files/{file_path:path}", tags=["PathParam"])
async def get_item(file_path: str):     
    return {"file_path": file_path}

@app.get("/path_param/{item}", tags=["PathParam"])
async def path_param(item: str):
    return item

@app.get("/path_param_path/{item}", tags=["PathParam"])
async def path_param(item: Annotated[int, Path(title="The ID of the item to get", ge=0, le=1000)]):
    return item


@app.get("/query_param", tags=["QueryParam"])
async def query_param(item: str | None = None):
    return item

@app.get("/query_param_annotation", tags=["QueryParam"])
async def query_param_annotation(item: Annotated[str , 
                                    Query(min_length=2, max_length=100, title="Query String")] ):
    return item

@app.get("/query_param_annotation_list", tags=["QueryParam"])
async def query_param_annotation_list(item: Annotated[list[str], 
                                    Query(min_length=2, max_length=100, title="Query String")] ):
    return item

@app.get("/query_param_alias", tags=["QueryParam"])
async def query_param_alias(item: Annotated[str, Query(alias="item-name", deprecated=True,)]):
    return item

def validate_item(value: str) -> str:
    if not value.startswith("item_"):
        raise ValueError("Item must start with 'item_'")
    return value

@app.get("/query_param_custom_validator", tags=["QueryParam"])
async def query_param_custom_validator(item: Annotated[str, AfterValidator(validate_item)]):
    return item

# gt: greater than
# ge: greater than or equal
# lt: less than
# le: less than or equal


### Query Parameter Examples

@app.post("/query_param", tags=["BaseModel"])
async def query_param_validation(
    item: ItemParams,
):
    return {"item": item.Item, "price": item.Price, "quantity": item.Quantity}

@app.post("/query_param_validation", tags=["BaseModel"])
async def query_param_validation(
    item: ItemParamsWithValidation,
):
    return {"item": item.Item, "price": item.Price, "quantity": item.Quantity}

@app.post("/query_param_validation_no_extra", tags=["BaseModel"])
async def query_param_validation_no_extra(
    item: ItemParamsWithValidationNoExtraParam,
):
    return {"item": item.Item, "price": item.Price, "quantity": item.Quantity}


@app.put("/items/{item_id}", 
         tags=["MultiParam"], 
         summary="Update an existing item",
         description="Updates an item by its unique path ID, taking the detailed item object and an importance level in the request body."
         )
async def update_item(
    item_id: int, item: ItemParams, importance: Annotated[int, Body()]
):
    results = {"item_id": item_id, "item": item, "importance": importance}
    return results


@app.put(
    "/nested-items/{item_id}",
    tags=["Nested Models"],
    summary="Update an item with images",
    description="Accepts an item containing a list of validated image objects.",
)
async def update_item_with_images(
    item_id: int,
    item: ItemWithImages,
):
    return {
        "item_id": item_id,
        "item": item,
    }


@app.post(
    "/images",
    tags=["Nested Models"],
    summary="Create multiple images",
    description="Accepts a request body containing a list of image objects.",
)
async def create_images(images: list[Image]):
    return {
        "count": len(images),
        "images": images,
    }


@app.post(
    "/examples/normal",
    tags=["Request Examples"],
    summary="Show one request example",
    description="Adds one simple example to the request body in the API docs.",
)
async def normal_example(
    item: Annotated[
        ExampleItem,
        Body(
            examples=[
                {
                    "name": "Keyboard",
                    "price": 49.99,
                    "description": "A wireless keyboard",
                }
            ]
        ),
    ],
):
    return item


@app.post(
    "/examples/multiple",
    tags=["Request Examples"],
    summary="Show multiple body examples",
    description="Adds several possible request bodies to the JSON Schema.",
)
async def multiple_examples(
    item: Annotated[
        ExampleItem,
        Body(
            examples=[
                {"name": "Mouse", "price": 19.99},
                {"name": "Monitor", "price": 249.99},
            ]
        ),
    ],
):
    return item


@app.post(
    "/examples/openapi",
    tags=["Request Examples"],
    summary="Show named Swagger examples",
    description="Uses openapi_examples to show named choices in Swagger UI.",
)
async def openapi_examples(
    item: Annotated[
        ExampleItem,
        Body(
            openapi_examples={
                "basic": {
                    "summary": "Basic item",
                    "description": "A small item with the required fields.",
                    "value": {"name": "Notebook", "price": 5.99},
                },
                "detailed": {
                    "summary": "Detailed item",
                    "description": "An item with an optional description.",
                    "value": {
                        "name": "Desk",
                        "price": 149.99,
                        "description": "A wooden desk",
                    },
                },
            }
        ),
    ],
):
    return item


@app.get(
    "/examples/query",
    tags=["Request Examples"],
    summary="Show query parameter examples",
    description="Uses openapi_examples to document named query parameter values.",
)
async def query_examples(
    item: Annotated[
        str,
        Query(
            openapi_examples={
                "product": {
                    "summary": "Product search",
                    "value": "laptop",
                },
                "category": {
                    "summary": "Category search",
                    "value": "electronics",
                },
            }
        ),
    ],
):
    return {"search": item}


@app.get(
    "/headers",
    tags=["Header and Cookie Parameters"],
    summary="Read individual headers",
    description="Reads a normal header, repeated X-Token headers, and a header that keeps underscores.",
)
async def read_headers(
    user_agent: Annotated[str | None, Header()] = None,
    x_token: Annotated[list[str] | None, Header()] = None,
    strange_header: Annotated[
        str | None,
        Header(convert_underscores=False),
    ] = None,
):
    return {
        "user_agent": user_agent,
        "x_token": x_token,
        "strange_header": strange_header,
    }


@app.get(
    "/cookies/simple",
    tags=["Header and Cookie Parameters"],
    summary="Read individual cookies",
    description="Reads a cookie value using the Cookie parameter helper.",
)
async def read_simple_cookies(
    session_id: Annotated[str | None, Cookie()] = None,
):
    return {"session_id": session_id}


@app.get(
    "/headers/model",
    tags=["Header and Cookie Parameters"],
    summary="Read headers with a Pydantic model",
    description="Groups related headers into one validated model and preserves underscores in header names.",
)
async def read_header_model(
    headers: Annotated[CommonHeaders, Header(convert_underscores=False)],
):
    return headers


@app.get(
    "/cookies/model",
    tags=["Header and Cookie Parameters"],
    summary="Read cookies with a Pydantic model",
    description="Groups related cookies into one validated model and rejects unknown cookies.",
)
async def read_cookie_model(
    cookies: Annotated[CommonCookies, Cookie()],
):
    return cookies
