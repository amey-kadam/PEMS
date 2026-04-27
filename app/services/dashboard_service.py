from datetime import date

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.models.project import Project


def _get_month_range(month: str) -> tuple[date, date]:
    try:
        year, month_number = map(int, month.split("-"))
        start_date = date(year, month_number, 1)
        if month_number == 12:
            end_date = date(year + 1, 1, 1)
        else:
            end_date = date(year, month_number + 1, 1)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Month must be in YYYY-MM format.",
        ) from exc

    return start_date, end_date


def get_profit_tracking(db: Session, month: str) -> dict[str, float | str]:
    start_date, end_date = _get_month_range(month)

    monthly_projects = (
        db.query(Project)
        .filter(Project.start_date >= start_date, Project.start_date < end_date)
        .all()
    )
    monthly_expenses = (
        db.query(Expense)
        .filter(Expense.date >= start_date, Expense.date < end_date)
        .all()
    )

    total_income = float(sum(project.revenue_value for project in monthly_projects))
    total_expenses = float(sum(expense.amount for expense in monthly_expenses))

    return {
        "month": month,
        "total_income": total_income,
        "total_expenses": total_expenses,
        "profit": total_income - total_expenses,
    }
