from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_db, require_roles
from app.models.inventory_item import InventoryItem
from app.models.user import User
from app.schemas.inventory import InventoryItemCreate, InventoryItemRead, InventoryItemUpdate

router = APIRouter()


@router.post("/", response_model=InventoryItemRead)
def create_inventory_item(
    payload: InventoryItemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor")),
) -> InventoryItem:
    item = InventoryItem(
        branch_id=current_user.branch_id,
        product_id=payload.product_id,
        quantity=payload.quantity,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.get("/", response_model=list[InventoryItemRead])
def list_inventory(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor", "cobrador")),
) -> list[InventoryItem]:
    return db.query(InventoryItem).filter(InventoryItem.branch_id == current_user.branch_id).all()


@router.get("/{item_id}", response_model=InventoryItemRead)
def get_inventory_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor", "vendedor", "cobrador")),
) -> InventoryItem:
    item = (
        db.query(InventoryItem)
        .filter(InventoryItem.id == item_id, InventoryItem.branch_id == current_user.branch_id)
        .first()
    )
    if not item:
        raise HTTPException(status_code=404, detail="Inventario no encontrado.")
    return item


@router.put("/{item_id}", response_model=InventoryItemRead)
def update_inventory_item(
    item_id: int,
    payload: InventoryItemUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor")),
) -> InventoryItem:
    item = (
        db.query(InventoryItem)
        .filter(InventoryItem.id == item_id, InventoryItem.branch_id == current_user.branch_id)
        .first()
    )
    if not item:
        raise HTTPException(status_code=404, detail="Inventario no encontrado.")
    item.quantity = payload.quantity
    db.commit()
    db.refresh(item)
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_inventory_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin")),
) -> None:
    item = (
        db.query(InventoryItem)
        .filter(InventoryItem.id == item_id, InventoryItem.branch_id == current_user.branch_id)
        .first()
    )
    if not item:
        raise HTTPException(status_code=404, detail="Inventario no encontrado.")
    db.delete(item)
    db.commit()
    return None
