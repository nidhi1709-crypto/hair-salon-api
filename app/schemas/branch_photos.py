
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class BranchPhotoCreate(BaseModel):
    branch_id: int = Field(gt=0)

    photo_url: HttpUrl


class BranchPhotoUpdate(BaseModel):
    photo_url: HttpUrl | None = None


class BranchPhotoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    branch_id: int
    photo_url: str
    created_at: datetime
    updated_at: datetime
