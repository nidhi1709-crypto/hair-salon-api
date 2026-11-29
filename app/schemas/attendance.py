
from datetime import date, datetime, time
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)


AttendanceStatus = Literal[
    "present",
    "absent",
    "late",
    "half_day",
    "on_leave",
]


class AttendanceCreate(BaseModel):
    branch_id: int = Field(gt=0)
    staff_id: int = Field(gt=0)

    attendance_date: date

    check_in: time | None = None
    check_out: time | None = None

    status: AttendanceStatus = "present"
    notes: str | None = Field(default=None, max_length=500)

    @model_validator(mode="after")
    def validate_attendance_times(self):
        if self.check_out is not None:
            if self.check_in is None:
                raise ValueError(
                    "Check-in time is required when check-out is provided"
                )

            if self.check_out <= self.check_in:
                raise ValueError(
                    "Check-out must be after check-in"
                )

        return self


class AttendanceUpdate(BaseModel):
    check_in: time | None = None
    check_out: time | None = None
    status: AttendanceStatus | None = None
    notes: str | None = Field(default=None, max_length=500)


class AttendanceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    staff_id: int

    attendance_date: date

    check_in: time | None
    check_out: time | None

    status: str
    notes: str | None

    created_at: datetime
    updated_at: datetime
