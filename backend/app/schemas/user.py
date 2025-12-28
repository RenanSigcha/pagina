from enum import Enum

from pydantic import BaseModel, EmailStr


class RoleName(str, Enum):
    admin = "admin"
    supervisor = "supervisor"
    vendedor = "vendedor"
    cobrador = "cobrador"


class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role_id: int
    branch_id: int


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    full_name: str | None = None
    role_id: int | None = None
    branch_id: int | None = None
    is_active: bool | None = None


class UserRead(UserBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
