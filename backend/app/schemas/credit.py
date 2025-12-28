from datetime import date, datetime

from pydantic import BaseModel


class CreditItemBase(BaseModel):
    product_id: int | None = None
    description: str | None = None
    quantity: int = 1
    price: float
    affects_inventory: bool = True


class CreditItemCreate(CreditItemBase):
    pass


class CreditItemRead(CreditItemBase):
    id: int

    class Config:
        from_attributes = True


class InstallmentRead(BaseModel):
    id: int
    installment_number: int
    due_date: date
    amount: float
    paid_amount: float
    penalty_amount: float
    penalty_paid: float
    status: str
    days_overdue: int | None = None
    penalty_due: float | None = None

    class Config:
        from_attributes = True


class CreditBase(BaseModel):
    customer_id: int
    branch_id: int
    total_amount: float
    term_months: int
    start_date: date


class CreditCreate(CreditBase):
    items: list[CreditItemCreate]


class CreditUpdate(BaseModel):
    status: str | None = None


class CreditRead(CreditBase):
    id: int
    status: str
    created_at: datetime
    items: list[CreditItemRead]
    installments: list[InstallmentRead]

    class Config:
        from_attributes = True
