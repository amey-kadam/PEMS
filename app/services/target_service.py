from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.target import MonthlyTarget
from app.schemas.target_schema import TargetCreate


def create_or_update_target(db: Session, target_in: TargetCreate) -> MonthlyTarget:
    target = db.query(MonthlyTarget).filter(MonthlyTarget.month == target_in.month).first()

    if target is None:
        target = MonthlyTarget(**target_in.model_dump())
        db.add(target)
    else:
        target.target_amount = target_in.target_amount

    db.commit()
    db.refresh(target)
    return target


def get_targets(db: Session, month: str | None = None) -> list[MonthlyTarget]:
    query = db.query(MonthlyTarget)
    if month:
        query = query.filter(MonthlyTarget.month == month)

    return query.order_by(MonthlyTarget.month.desc()).all()


def get_target_by_month(db: Session, month: str) -> MonthlyTarget:
    target = db.query(MonthlyTarget).filter(MonthlyTarget.month == month).first()
    if target is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Monthly target not found.",
        )
    return target
