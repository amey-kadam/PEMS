from pydantic import BaseModel, Field


class ProfitTrackingResponse(BaseModel):
    month: str = Field(..., pattern=r"^\d{4}-(0[1-9]|1[0-2])$")
    total_income: float = Field(..., ge=0)
    total_expenses: float = Field(..., ge=0)
    profit: float
