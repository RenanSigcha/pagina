from enum import Enum

from pydantic import BaseModel


class ProductCategory(str, Enum):
    electrodomesticos = "electrodomesticos"
    motocicletas = "motocicletas"
    otros = "otros"


class ProductBase(BaseModel):
    name: str
    sku: str | None = None
    category: ProductCategory
    contado_1: float
    contado_2: float
    reference_price: float


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: str | None = None
    sku: str | None = None
    category: ProductCategory | None = None
    contado_1: float | None = None
    contado_2: float | None = None
    reference_price: float | None = None


class ProductRead(ProductBase):
    id: int

    class Config:
        from_attributes = True
