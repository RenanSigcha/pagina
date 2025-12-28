from pydantic import BaseModel


class InventoryItemBase(BaseModel):
    product_id: int
    quantity: int


class InventoryItemCreate(InventoryItemBase):
    pass


class InventoryItemUpdate(BaseModel):
    quantity: int


class InventoryItemRead(InventoryItemBase):
    id: int
    branch_id: int

    class Config:
        from_attributes = True
