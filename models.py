from pydantic import BaseModel, Field


class Product(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    price: float = Field(gt=0, le=10000)

class ProductUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=50)
    price: float | None = Field(default=None, gt=0, le=10000)
