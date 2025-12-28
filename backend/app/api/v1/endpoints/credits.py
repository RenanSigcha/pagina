from datetime import date

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, require_roles
from app.models.customer import Customer
from app.models.credit import Credit
from app.models.credit_item import CreditItem
from app.models.user import User
from app.schemas.credit import CreditCreate, CreditRead, CreditUpdate, InstallmentRead
from app.services.amortization import generate_installments
from app.services.penalty import calculate_days_overdue, calculate_penalty

router = APIRouter()


@router.post("/", response_model=CreditRead)
def create_credit(
    payload: CreditCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor")),
) -> CreditRead:
    if payload.term_months <= 0:
        raise HTTPException(status_code=400, detail="El plazo debe ser mayor que cero.")
    if payload.branch_id != current_user.branch_id:
        raise HTTPException(status_code=400, detail="Sucursal inválida para el usuario.")
    customer = (
        db.query(Customer)
        .filter(Customer.id == payload.customer_id, Customer.branch_id == current_user.branch_id)
        .first()
    )
    if not customer:
        raise HTTPException(status_code=404, detail="Cliente no encontrado.")
    items_total = round(sum(item.price * item.quantity for item in payload.items), 2)
    if round(float(payload.total_amount), 2) != items_total:
        raise HTTPException(status_code=400, detail="El total del crédito no coincide con la suma de ítems.")
    credit = Credit(
        customer_id=payload.customer_id,
        branch_id=payload.branch_id,
        total_amount=payload.total_amount,
        term_months=payload.term_months,
        start_date=payload.start_date,
    )
    for item in payload.items:
        credit_item = CreditItem(
            product_id=item.product_id,
            description=item.description,
            quantity=item.quantity,
            price=item.price,
            affects_inventory=item.affects_inventory,
        )
        credit.items.append(credit_item)
    credit.installments = generate_installments(
        total_amount=float(payload.total_amount),
        term_months=payload.term_months,
        start_date=payload.start_date,
    )
    db.add(credit)
    db.commit()
    db.refresh(credit)
    return _build_credit_read(credit)


@router.get("/", response_model=list[CreditRead])
def list_credits(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor", "cobrador")),
) -> list[CreditRead]:
    credits = db.query(Credit).filter(Credit.branch_id == current_user.branch_id).all()
    return [_build_credit_read(credit) for credit in credits]


@router.get("/{credit_id}", response_model=CreditRead)
def get_credit(
    credit_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor", "cobrador")),
) -> CreditRead:
    credit = (
        db.query(Credit)
        .filter(Credit.id == credit_id, Credit.branch_id == current_user.branch_id)
        .first()
    )
    if not credit:
        raise HTTPException(status_code=404, detail="Crédito no encontrado.")
    return _build_credit_read(credit)


@router.put("/{credit_id}", response_model=CreditRead)
def update_credit(
    credit_id: int,
    payload: CreditUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor")),
) -> CreditRead:
    credit = (
        db.query(Credit)
        .filter(Credit.id == credit_id, Credit.branch_id == current_user.branch_id)
        .first()
    )
    if not credit:
        raise HTTPException(status_code=404, detail="Crédito no encontrado.")
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(credit, field, value)
    db.commit()
    db.refresh(credit)
    return _build_credit_read(credit)


@router.delete("/{credit_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_credit(
    credit_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin")),
) -> None:
    credit = (
        db.query(Credit)
        .filter(Credit.id == credit_id, Credit.branch_id == current_user.branch_id)
        .first()
    )
    if not credit:
        raise HTTPException(status_code=404, detail="Crédito no encontrado.")
    db.delete(credit)
    db.commit()
    return None


def _build_credit_read(credit: Credit) -> CreditRead:
    today = date.today()
    installments = []
    for installment in credit.installments:
        days_overdue = calculate_days_overdue(installment.due_date, today)
        penalty = calculate_penalty(
            float(installment.amount) - float(installment.paid_amount),
            days_overdue,
        )
        installments.append(
            InstallmentRead(
                id=installment.id,
                installment_number=installment.installment_number,
                due_date=installment.due_date,
                amount=float(installment.amount),
                paid_amount=float(installment.paid_amount),
                penalty_amount=float(installment.penalty_amount),
                penalty_paid=float(installment.penalty_paid),
                status=installment.status,
                days_overdue=days_overdue,
                penalty_due=penalty,
            )
        )
    return CreditRead(
        id=credit.id,
        customer_id=credit.customer_id,
        branch_id=credit.branch_id,
        total_amount=float(credit.total_amount),
        term_months=credit.term_months,
        start_date=credit.start_date,
        status=credit.status,
        created_at=credit.created_at,
        items=list(credit.items),
        installments=installments,
    )
