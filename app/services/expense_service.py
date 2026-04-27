from datetime import date

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.schemas.expense_schema import ExpenseCreate


def create_expense(db: Session, expense_in: ExpenseCreate) -> Expense:
    expense = Expense(**expense_in.model_dump())
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense


def get_expenses(db: Session, month: str | None = None) -> list[Expense]:
    query = db.query(Expense)

    if month:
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

        query = query.filter(Expense.date >= start_date, Expense.date < end_date)

    return query.order_by(Expense.date.desc(), Expense.created_at.desc()).all()


def get_expense_by_id(db: Session, expense_id: int) -> Expense:
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found.",
        )
    return expense


def delete_expense(db: Session, expense_id: int) -> None:
    expense = get_expense_by_id(db, expense_id)
    db.delete(expense)
    db.commit()
