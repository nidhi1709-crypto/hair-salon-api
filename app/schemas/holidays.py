
from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class HolidayCreate(BaseModel):
    branch_id: int = Field(gt=0)

    holiday_date: date

    reason: str = Field(
        min_length=1,
        max_length=255
    )


class HolidayUpdate(BaseModel):
    holiday_date: date | None = None

    reason: str | None = Field(
        default=None,
        min_length=1,
        max_length=255
    )


class HolidayResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    holiday_date: date
    reason: str
    created_at: datetime
    updated_at: datetime
