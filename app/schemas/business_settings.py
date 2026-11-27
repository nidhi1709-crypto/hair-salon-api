
from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class BusinessSettingsCreate(BaseModel):
    gstin: str | None = Field(default=None, max_length=15)

    free_cancellation_before_minutes: int = Field(
        default=60,
        ge=0
    )

    cancellation_charge_amount: Decimal = Field(
        default=Decimal("0.00"),
        ge=0,
        max_digits=10,
        decimal_places=2
    )


class BusinessSettingsUpdate(BaseModel):
    gstin: str | None = Field(default=None, max_length=15)

    free_cancellation_before_minutes: int | None = Field(
        default=None,
        ge=0
    )

    cancellation_charge_amount: Decimal | None = Field(
        default=None,
        ge=0,
        max_digits=10,
        decimal_places=2
    )


class BusinessSettingsResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    gstin: str | None
    free_cancellation_before_minutes: int
    cancellation_charge_amount: Decimal
    created_at: datetime
    updated_at: datetime
