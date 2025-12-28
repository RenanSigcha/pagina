from datetime import datetime

from pydantic import BaseModel, Field


class ReferenceBase(BaseModel):
    first_names: str
    last_names: str
    phone: str


class ReferenceCreate(ReferenceBase):
    pass


class ReferenceRead(ReferenceBase):
    id: int

    class Config:
        from_attributes = True


class CoSignerBase(BaseModel):
    first_names: str
    last_names: str
    national_id: str
    phone: str | None = None


class CoSignerCreate(CoSignerBase):
    pass


class CoSignerRead(CoSignerBase):
    id: int

    class Config:
        from_attributes = True


class CustomerBase(BaseModel):
    branch_id: int
    first_names: str
    last_names: str
    national_id: str
    phone: str
    location: str | None = None


class CustomerCreate(CustomerBase):
    references: list[ReferenceCreate] = Field(..., min_length=4, max_length=4)
    co_signer: CoSignerCreate | None = None


class CustomerUpdate(BaseModel):
    first_names: str | None = None
    last_names: str | None = None
    national_id: str | None = None
    phone: str | None = None
    location: str | None = None
    references: list[ReferenceCreate] | None = Field(default=None, min_length=4, max_length=4)
    co_signer: CoSignerCreate | None = None


class CustomerRead(CustomerBase):
    id: int
    created_at: datetime
    references: list[ReferenceRead]
    co_signer: CoSignerRead | None = None

    class Config:
        from_attributes = True
