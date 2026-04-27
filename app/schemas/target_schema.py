from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class TargetBase(BaseModel):
    month: str = Field(..., pattern=r"^\d{4}-(0[1-9]|1[0-2])$")
    target_amount: float = Field(..., gt=0)

    @field_validator("month")
    @classmethod
    def normalize_month(cls, value: str) -> str:
        return value.strip()


class TargetCreate(TargetBase):
    pass


class TargetResponse(TargetBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
