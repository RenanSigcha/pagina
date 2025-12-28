from datetime import datetime

from pydantic import BaseModel


class PaymentBase(BaseModel):
    credit_id: int
    installment_id: int | None = None
    amount: float
    payment_method: str | None = None
    collector_user_id: int | None = None


class PaymentCreate(PaymentBase):
    pass


class PaymentRead(PaymentBase):
    id: int
    paid_at: datetime
    penalty_applied: float
    principal_applied: float

    class Config:
        from_attributes = True
