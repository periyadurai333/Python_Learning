from pydantic import BaseModel, Field, HttpUrl


class Image(BaseModel):
    url: HttpUrl
    name: str


class ItemWithImages(BaseModel):
    name: str
    price: float = Field(gt=0)
    images: list[Image] = Field(default_factory=list)


class ExampleItem(BaseModel):
    name: str = Field(examples=["Laptop"])
    price: float = Field(gt=0, examples=[999.99])
    description: str | None = Field(default=None, examples=["A useful item"])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Laptop",
                    "price": 999.99,
                    "description": "A useful item",
                }
            ]
        }
    }


class CommonHeaders(BaseModel):
    model_config = {"extra": "forbid"}

    host: str
    save_data: bool
    traceparent: str | None = None
    x_tag: list[str] = Field(default_factory=list)


class CommonCookies(BaseModel):
    model_config = {"extra": "forbid"}

    session_id: str
    analytics_id: str | None = None
    marketing_id: str | None = None


class ItemParams(BaseModel):
    Item :str
    Price :float
    Quantity :int
class Itemdetails(BaseModel):
    Itemtype :str
    itemcolor :str
    itemsize :str

class ItemParamsWithValidation(BaseModel):
    Item :str = Field(min_length=1, max_length=100)
    Price :float = Field(gt=0)
    Quantity :int = Field(ge=1)

class ItemParamsWithValidationNoExtraParam(BaseModel):
    model_config = {"extra": "forbid"}
    Item :str = Field(min_length=1, max_length=100)
    Price :float = Field(gt=0, description="The price must be greater than zero")
    Quantity :int = Field(ge=1)


