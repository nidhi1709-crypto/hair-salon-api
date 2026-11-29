
from datetime import date, datetime
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)


LeaveType = Literal[
    "casual",
    "sick",
    "emergency",
    "other",
]

LeaveStatus = Literal[
    "pending",
    "approved",
    "rejected",
    "cancelled",
]


class LeaveRequestCreate(BaseModel):
    branch_id: int = Field(gt=0)
    staff_id: int = Field(gt=0)

    leave_type: LeaveType

    start_date: date
    end_date: date

    reason: str = Field(min_length=1)

    @model_validator(mode="after")
    def validate_leave_dates(self):
        if self.end_date < self.start_date:
            raise ValueError(
                "End date must be on or after start date"
            )

        return self


class LeaveRequestUpdate(BaseModel):
    status: LeaveStatus | None = None
    admin_comment: str | None = None


class LeaveRequestResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    staff_id: int

    leave_type: str

    start_date: date
    end_date: date

    reason: str
    status: str

    reviewed_by_staff_id: int | None
    admin_comment: str | None

    created_at: datetime
    updated_at: datetime
