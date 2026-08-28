from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict


Category = Literal["T-shirt", "Mug", "Canvas"]


class ProductBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    category: Category
    description: str | None
    base_price: Decimal
    image_url: str | None
    created_at: datetime
    updated_at: datetime


class ProductVariantRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    product_id: int
    size: str | None
    color: str | None
    price: Decimal
    stock: int


class ProductDetail(ProductBase):
    variants: list[ProductVariantRead]


class HealthResponse(BaseModel):
    status: Literal["ok"]

