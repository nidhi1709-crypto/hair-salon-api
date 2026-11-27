
from datetime import datetime, time

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)


class BranchWorkingHoursCreate(BaseModel):
    branch_id: int = Field(gt=0)
    day_of_week: int = Field(ge=0, le=6)

    is_open: bool = True

    opening_time: time | None = None
    closing_time: time | None = None

    break_from: time | None = None
    break_to: time | None = None

    @model_validator(mode="after")
    def validate_working_hours(self):
        if self.is_open:
            if self.opening_time is None or self.closing_time is None:
                raise ValueError(
                    "Opening time and closing time are required"
                )

            if self.opening_time >= self.closing_time:
                raise ValueError(
                    "Closing time must be after opening time"
                )

            if (self.break_from is None) != (self.break_to is None):
                raise ValueError(
                    "Both break start and break end are required"
                )

            if self.break_from is not None:
                if not (
                    self.opening_time
                    < self.break_from
                    < self.break_to
                    < self.closing_time
                ):
                    raise ValueError(
                        "Break time must be within working hours"
                    )

        else:
            if any([
                self.opening_time,
                self.closing_time,
                self.break_from,
                self.break_to,
            ]):
                raise ValueError(
                    "Closed days cannot have working or break times"
                )

        return self


class BranchWorkingHoursUpdate(BaseModel):
    is_open: bool | None = None
    opening_time: time | None = None
    closing_time: time | None = None
    break_from: time | None = None
    break_to: time | None = None


class BranchWorkingHoursResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    day_of_week: int
    is_open: bool
    opening_time: time | None
    closing_time: time | None
    break_from: time | None
    break_to: time | None
    created_at: datetime
    updated_at: datetime
