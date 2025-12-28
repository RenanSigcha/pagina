from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db, require_roles
from app.models.branch import Branch
from app.models.user import User
from app.schemas.branch import BranchCreate, BranchRead

router = APIRouter()


@router.post("/", response_model=BranchRead)
def create_branch(
    payload: BranchCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin")),
) -> Branch:
    branch = Branch(**payload.model_dump())
    db.add(branch)
    db.commit()
    db.refresh(branch)
    return branch


@router.get("/", response_model=list[BranchRead])
def list_branches(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("admin", "supervisor")),
) -> list[Branch]:
    branch = db.query(Branch).filter(Branch.id == current_user.branch_id).first()
    if not branch:
        raise HTTPException(status_code=404, detail="Sucursal no encontrada.")
    return [branch]
