from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, require_roles
from app.models.credit import Credit
from app.models.credit_installment import CreditInstallment
from app.models.payment import Payment
from app.models.user import User
from app.schemas.payment import PaymentCreate, PaymentRead
from app.services.penalty import calculate_days_overdue, calculate_penalty

router = APIRouter()


@router.post("/", response_model=PaymentRead)
def register_payment(
    payload: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "cobrador")),
) -> Payment:
    credit = (
        db.query(Credit)
        .filter(Credit.id == payload.credit_id, Credit.branch_id == current_user.branch_id)
        .first()
    )
    if not credit:
        raise HTTPException(status_code=404, detail="Crédito no encontrado.")
    installment = None
    if payload.installment_id:
        installment = (
            db.query(CreditInstallment)
            .filter(CreditInstallment.id == payload.installment_id)
            .first()
        )
        if installment and installment.credit_id != payload.credit_id:
            raise HTTPException(status_code=400, detail="La cuota no pertenece al crédito.")
    else:
        installment = (
            db.query(CreditInstallment)
            .filter(
                CreditInstallment.credit_id == payload.credit_id,
                CreditInstallment.status == "pending",
            )
            .order_by(CreditInstallment.installment_number)
            .first()
        )
    if not installment:
        raise HTTPException(status_code=400, detail="No hay cuotas pendientes.")
    remaining_principal = float(installment.amount) - float(installment.paid_amount)
    days_overdue = calculate_days_overdue(installment.due_date, date.today())
    penalty_due = calculate_penalty(remaining_principal, days_overdue)
    penalty_remaining = max(penalty_due - float(installment.penalty_paid), 0)
    amount_remaining = payload.amount
    penalty_applied = min(amount_remaining, penalty_remaining)
    amount_remaining -= penalty_applied
    principal_applied = min(amount_remaining, remaining_principal)
    installment.penalty_amount = penalty_due
    installment.penalty_paid = float(installment.penalty_paid) + penalty_applied
    installment.paid_amount = float(installment.paid_amount) + principal_applied
    if installment.paid_amount >= float(installment.amount) and installment.penalty_paid >= penalty_due:
        installment.status = "paid"
    payment = Payment(
        credit_id=payload.credit_id,
        installment_id=installment.id,
        amount=payload.amount,
        penalty_applied=penalty_applied,
        principal_applied=principal_applied,
        payment_method=payload.payment_method,
        collector_user_id=payload.collector_user_id or current_user.id,
    )
    db.add(payment)
    db.commit()
    db.refresh(payment)
    return payment
