from datetime import date, datetime, time

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, require_roles
from app.models.credit import Credit
from app.models.credit_installment import CreditInstallment
from app.models.customer import Customer
from app.models.inventory_item import InventoryItem
from app.models.payment import Payment
from app.models.user import User
from app.schemas.report import (
    ActiveCreditReport,
    CustomerStatementItem,
    InventoryReport,
    OverdueCreditReport,
    OverdueInstallment,
    PaymentReport,
)
from app.services.penalty import calculate_days_overdue, calculate_penalty

router = APIRouter()


@router.get("/overdue", response_model=list[OverdueInstallment])
def overdue_installments(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "cobrador")),
) -> list[OverdueInstallment]:
    today = date.today()
    installments = (
        db.query(CreditInstallment)
        .join(Credit)
        .filter(CreditInstallment.status == "pending", Credit.branch_id == current_user.branch_id)
        .all()
    )
    report: list[OverdueInstallment] = []
    for installment in installments:
        days_overdue = calculate_days_overdue(installment.due_date, today)
        if days_overdue == 0:
            continue
        penalty = calculate_penalty(float(installment.amount) - float(installment.paid_amount), days_overdue)
        report.append(
            OverdueInstallment(
                credit_id=installment.credit_id,
                installment_id=installment.id,
                customer_id=installment.credit.customer_id,
                due_date=installment.due_date,
                amount=float(installment.amount),
                days_overdue=days_overdue,
                penalty_amount=penalty,
            )
        )
    return report


@router.get("/inventory", response_model=list[InventoryReport])
def inventory_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor", "cobrador")),
) -> list[InventoryReport]:
    items = db.query(InventoryItem).filter(InventoryItem.branch_id == current_user.branch_id).all()
    return [InventoryReport(branch_id=item.branch_id, product_id=item.product_id, quantity=item.quantity) for item in items]


@router.get("/credits/active", response_model=list[ActiveCreditReport])
def active_credits(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor", "cobrador")),
) -> list[ActiveCreditReport]:
    credits = db.query(Credit).filter(Credit.branch_id == current_user.branch_id, Credit.status == "active").all()
    return [
        ActiveCreditReport(
            credit_id=credit.id,
            customer_id=credit.customer_id,
            branch_id=credit.branch_id,
            total_amount=float(credit.total_amount),
            start_date=credit.start_date,
            status=credit.status,
        )
        for credit in credits
    ]


@router.get("/credits/overdue", response_model=list[OverdueCreditReport])
def overdue_credits(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "cobrador")),
) -> list[OverdueCreditReport]:
    today = date.today()
    credits = db.query(Credit).filter(Credit.branch_id == current_user.branch_id).all()
    report: list[OverdueCreditReport] = []
    for credit in credits:
        overdue_installments = [
            installment
            for installment in credit.installments
            if installment.status == "pending" and installment.due_date < today
        ]
        if not overdue_installments:
            continue
        max_days = max(calculate_days_overdue(inst.due_date, today) for inst in overdue_installments)
        total_due = 0.0
        for inst in overdue_installments:
            remaining_principal = float(inst.amount) - float(inst.paid_amount)
            penalty_due = calculate_penalty(remaining_principal, calculate_days_overdue(inst.due_date, today))
            total_due += remaining_principal + penalty_due
        report.append(
            OverdueCreditReport(
                credit_id=credit.id,
                customer_id=credit.customer_id,
                branch_id=credit.branch_id,
                days_overdue=max_days,
                total_due=round(total_due, 2),
            )
        )
    return report


@router.get("/payments", response_model=list[PaymentReport])
def payments_by_date(
    start_date: date,
    end_date: date,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "cobrador")),
) -> list[PaymentReport]:
    start_dt = datetime.combine(start_date, time.min)
    end_dt = datetime.combine(end_date, time.max)
    payments = (
        db.query(Payment)
        .join(Credit)
        .filter(
            Credit.branch_id == current_user.branch_id,
            Payment.paid_at >= start_dt,
            Payment.paid_at <= end_dt,
        )
        .all()
    )
    return [
        PaymentReport(
            payment_id=payment.id,
            credit_id=payment.credit_id,
            installment_id=payment.installment_id,
            amount=float(payment.amount),
            penalty_applied=float(payment.penalty_applied),
            principal_applied=float(payment.principal_applied),
            paid_at=payment.paid_at.date(),
        )
        for payment in payments
    ]


@router.get("/customers/{customer_id}/statement", response_model=list[CustomerStatementItem])
def customer_statement(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor", "cobrador")),
) -> list[CustomerStatementItem]:
    customer = (
        db.query(Customer)
        .filter(Customer.id == customer_id, Customer.branch_id == current_user.branch_id)
        .first()
    )
    if not customer:
        raise HTTPException(status_code=404, detail="Cliente no encontrado.")
    credits = (
        db.query(Credit)
        .filter(Credit.customer_id == customer_id, Credit.branch_id == current_user.branch_id)
        .all()
    )
    items: list[CustomerStatementItem] = []
    for credit in credits:
        for inst in credit.installments:
            items.append(
                CustomerStatementItem(
                    credit_id=credit.id,
                    installment_id=inst.id,
                    due_date=inst.due_date,
                    amount=float(inst.amount),
                    paid_amount=float(inst.paid_amount),
                    penalty_amount=float(inst.penalty_amount),
                    penalty_paid=float(inst.penalty_paid),
                    status=inst.status,
                )
            )
    return items
