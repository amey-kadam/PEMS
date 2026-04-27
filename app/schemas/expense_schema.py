from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


ExpenseCategory = Literal["Rent", "Salary", "Subscriptions", "Misc"]


class ExpenseBase(BaseModel):
    amount: float = Field(..., gt=0)
    category: ExpenseCategory
    date: date
    note: str | None = None


class ExpenseCreate(ExpenseBase):
    created_by: str = Field(..., min_length=1, max_length=255)


class ExpenseResponse(ExpenseBase):
    id: int
    created_by: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
