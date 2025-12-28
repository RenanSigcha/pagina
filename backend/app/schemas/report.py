from datetime import date

from pydantic import BaseModel


class OverdueInstallment(BaseModel):
    credit_id: int
    installment_id: int
    customer_id: int
    due_date: date
    amount: float
    days_overdue: int
    penalty_amount: float


class InventoryReport(BaseModel):
    branch_id: int
    product_id: int
    quantity: int


class ActiveCreditReport(BaseModel):
    credit_id: int
    customer_id: int
    branch_id: int
    total_amount: float
    start_date: date
    status: str


class OverdueCreditReport(BaseModel):
    credit_id: int
    customer_id: int
    branch_id: int
    days_overdue: int
    total_due: float


class PaymentReport(BaseModel):
    payment_id: int
    credit_id: int
    installment_id: int | None
    amount: float
    penalty_applied: float
    principal_applied: float
    paid_at: date


class CustomerStatementItem(BaseModel):
    credit_id: int
    installment_id: int
    due_date: date
    amount: float
    paid_amount: float
    penalty_amount: float
    penalty_paid: float
    status: str
