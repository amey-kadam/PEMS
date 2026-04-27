from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.project import ProjectStatus


class ProjectBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    client: str | None = Field(default=None, max_length=255)
    status: ProjectStatus = ProjectStatus.NOT_STARTED
    budget: float = Field(..., ge=0)
    revenue_value: float = Field(..., ge=0)
    cost_amount: float | None = Field(default=None, ge=0)
    start_date: date
    deadline: date | None = None
    notes: str | None = None


class ProjectCreate(ProjectBase):
    created_by: str = Field(..., min_length=1, max_length=255)


class ProjectUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=255)
    client: str | None = Field(default=None, max_length=255)
    status: ProjectStatus | None = None
    budget: float | None = Field(default=None, ge=0)
    revenue_value: float | None = Field(default=None, ge=0)
    cost_amount: float | None = Field(default=None, ge=0)
    start_date: date | None = None
    deadline: date | None = None
    notes: str | None = None
    created_by: str | None = Field(default=None, min_length=1, max_length=255)


class ProjectResponse(ProjectBase):
    id: int
    created_by: str
    created_at: datetime
    updated_at: datetime
    profit_amount: float
    is_profitable: bool

    model_config = ConfigDict(from_attributes=True)
