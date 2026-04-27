from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.target_schema import TargetCreate, TargetResponse
from app.services import target_service

router = APIRouter(prefix="/targets", tags=["Targets"])


@router.post("", response_model=TargetResponse, status_code=status.HTTP_201_CREATED)
def create_target(target_in: TargetCreate, db: Session = Depends(get_db)):
    return target_service.create_or_update_target(db, target_in)


@router.get("", response_model=list[TargetResponse])
def list_targets(
    month: str | None = Query(default=None, pattern=r"^\d{4}-(0[1-9]|1[0-2])$"),
    db: Session = Depends(get_db),
):
    return target_service.get_targets(db, month)
