
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BranchAmenityCreate(BaseModel):
    branch_id: int = Field(gt=0)

    amenity_name: str = Field(
        min_length=1,
        max_length=100
    )

    is_available: bool = True


class BranchAmenityUpdate(BaseModel):
    amenity_name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    is_available: bool | None = None


class BranchAmenityResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    amenity_name: str
    is_available: bool
    created_at: datetime
    updated_at: datetime
