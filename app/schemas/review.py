
from typing import Literal
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


ReviewStatus = Literal["pending", "published", "hidden"]


class ReviewCreate(BaseModel):
    branch_id: int = Field(gt=0)
    customer_id: int = Field(gt=0)
    staff_id: int = Field(gt=0)
    appointment_id: int = Field(gt=0)

    rating: int = Field(ge=1, le=5)
    review_text: str | None = Field(default=None, max_length=2000)


class ReviewUpdate(BaseModel):
    rating: int | None = Field(default=None, ge=1, le=5)
    review_text: str | None = Field(default=None, max_length=2000)
    status: ReviewStatus | None = None


class ReviewResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    customer_id: int
    staff_id: int
    appointment_id: int
    rating: int
    review_text: str | None
    status: ReviewStatus
    created_at: datetime
    updated_at: datetime
