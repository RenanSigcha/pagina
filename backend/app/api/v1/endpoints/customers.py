from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, require_roles
from app.models.co_signer import CoSigner
from app.models.customer import Customer
from app.models.customer_reference import CustomerReference
from app.models.user import User
from app.schemas.customer import CustomerCreate, CustomerRead, CustomerUpdate

router = APIRouter()


@router.post("/", response_model=CustomerRead)
def create_customer(
    payload: CustomerCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor")),
) -> Customer:
    if len(payload.references) != 4:
        raise HTTPException(status_code=400, detail="Se requieren 4 referencias personales.")
    if payload.branch_id != current_user.branch_id:
        raise HTTPException(status_code=400, detail="Sucursal inválida para el usuario.")
    customer = Customer(
        branch_id=payload.branch_id,
        first_names=payload.first_names,
        last_names=payload.last_names,
        national_id=payload.national_id,
        phone=payload.phone,
        location=payload.location,
    )
    for ref in payload.references:
        customer.references.append(
            CustomerReference(
                first_names=ref.first_names,
                last_names=ref.last_names,
                phone=ref.phone,
            )
        )
    if payload.co_signer:
        customer.co_signer = CoSigner(
            first_names=payload.co_signer.first_names,
            last_names=payload.co_signer.last_names,
            national_id=payload.co_signer.national_id,
            phone=payload.co_signer.phone,
        )
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer


@router.get("/", response_model=list[CustomerRead])
def list_customers(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor", "cobrador")),
) -> list[Customer]:
    return db.query(Customer).filter(Customer.branch_id == current_user.branch_id).all()


@router.get("/{customer_id}", response_model=CustomerRead)
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor", "cobrador")),
) -> Customer:
    customer = (
        db.query(Customer)
        .filter(Customer.id == customer_id, Customer.branch_id == current_user.branch_id)
        .first()
    )
    if not customer:
        raise HTTPException(status_code=404, detail="Cliente no encontrado.")
    return customer


@router.put("/{customer_id}", response_model=CustomerRead)
def update_customer(
    customer_id: int,
    payload: CustomerUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor")),
) -> Customer:
    customer = (
        db.query(Customer)
        .filter(Customer.id == customer_id, Customer.branch_id == current_user.branch_id)
        .first()
    )
    if not customer:
        raise HTTPException(status_code=404, detail="Cliente no encontrado.")
    updates = payload.model_dump(exclude_unset=True)
    references = updates.pop("references", None)
    co_signer = updates.pop("co_signer", None)
    for field, value in updates.items():
        setattr(customer, field, value)
    if references is not None:
        if len(references) != 4:
            raise HTTPException(status_code=400, detail="Se requieren 4 referencias personales.")
        customer.references.clear()
        for ref in references:
            customer.references.append(
                CustomerReference(
                    first_names=ref.first_names,
                    last_names=ref.last_names,
                    phone=ref.phone,
                )
            )
    if co_signer is not None:
        if customer.co_signer:
            customer.co_signer.first_names = co_signer.first_names
            customer.co_signer.last_names = co_signer.last_names
            customer.co_signer.national_id = co_signer.national_id
            customer.co_signer.phone = co_signer.phone
        else:
            customer.co_signer = CoSigner(
                first_names=co_signer.first_names,
                last_names=co_signer.last_names,
                national_id=co_signer.national_id,
                phone=co_signer.phone,
            )
    db.commit()
    db.refresh(customer)
    return customer


@router.delete("/{customer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor")),
) -> None:
    customer = (
        db.query(Customer)
        .filter(Customer.id == customer_id, Customer.branch_id == current_user.branch_id)
        .first()
    )
    if not customer:
        raise HTTPException(status_code=404, detail="Cliente no encontrado.")
    db.delete(customer)
    db.commit()
    return None
