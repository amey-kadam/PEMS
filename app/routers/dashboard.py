from datetime import date

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.dashboard_schema import ProfitTrackingResponse
from app.services.dashboard_service import get_profit_tracking

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/profit-tracking", response_model=ProfitTrackingResponse)
def profit_tracking(
    month: str = Query(
        default=date.today().strftime("%Y-%m"),
        pattern=r"^\d{4}-(0[1-9]|1[0-2])$",
    ),
    db: Session = Depends(get_db),
):
    return get_profit_tracking(db, month)
