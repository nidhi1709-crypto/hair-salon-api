
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, EmailStr


class BranchSettingsCreate(BaseModel):
    branch_id: int = Field(gt=0)

    online_booking_enabled: bool = True

    slot_interval_minutes: int = Field(default=30, gt=0, le=240)

    notice_needed_minutes: int = Field(default=60, ge=0)

    days_ahead: int = Field(default=30, gt=0, le=365)

    phone: str | None = Field(default=None, max_length=20)
    email: EmailStr | None = None

    street: str | None = Field(default=None, max_length=255)
    area: str | None = Field(default=None, max_length=150)
    city: str | None = Field(default=None, max_length=100)
    pin_code: str | None = Field(default=None, max_length=12)


class BranchSettingsUpdate(BaseModel):
    online_booking_enabled: bool | None = None

    slot_interval_minutes: int | None = Field(
        default=None, gt=0, le=240
    )

    notice_needed_minutes: int | None = Field(default=None, ge=0)

    days_ahead: int | None = Field(default=None, gt=0, le=365)

    phone: str | None = Field(default=None, max_length=20)
    email: EmailStr | None = None

    street: str | None = Field(default=None, max_length=255)
    area: str | None = Field(default=None, max_length=150)
    city: str | None = Field(default=None, max_length=100)
    pin_code: str | None = Field(default=None, max_length=12)


class BranchSettingsResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    online_booking_enabled: bool
    slot_interval_minutes: int
    notice_needed_minutes: int
    days_ahead: int
    phone: str | None
    email: str | None
    street: str | None
    area: str | None
    city: str | None
    pin_code: str | None
    created_at: datetime
    updated_at: datetime
