
from datetime import date, datetime, time

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)


class StaffShiftCreate(BaseModel):
    branch_id: int = Field(gt=0)
    staff_id: int = Field(gt=0)

    shift_date: date

    start_time: time
    end_time: time

    break_start: time | None = None
    break_end: time | None = None

    notes: str | None = Field(default=None, max_length=500)

    @model_validator(mode="after")
    def validate_shift_times(self):
        if self.start_time >= self.end_time:
            raise ValueError(
                "End time must be after start time"
            )

        if (self.break_start is None) != (self.break_end is None):
            raise ValueError(
                "Both break start and break end are required"
            )

        if self.break_start is not None:
            if not (
                self.start_time
                <= self.break_start
                < self.break_end
                <= self.end_time
            ):
                raise ValueError(
                    "Break time must be within shift hours"
                )

        return self


class StaffShiftUpdate(BaseModel):
    start_time: time | None = None
    end_time: time | None = None

    break_start: time | None = None
    break_end: time | None = None

    notes: str | None = Field(default=None, max_length=500)


class StaffShiftResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    staff_id: int

    shift_date: date

    start_time: time
    end_time: time

    break_start: time | None
    break_end: time | None

    notes: str | None

    created_at: datetime
    updated_at: datetime
