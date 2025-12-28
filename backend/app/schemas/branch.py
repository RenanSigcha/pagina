from datetime import datetime

from pydantic import BaseModel


class BranchBase(BaseModel):
    name: str
    address: str | None = None
    phone: str | None = None


class BranchCreate(BranchBase):
    pass


class BranchRead(BranchBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
