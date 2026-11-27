
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.business_settings import BusinessSettings
from app.schemas.business_settings import (
    BusinessSettingsCreate,
    BusinessSettingsUpdate,
    BusinessSettingsResponse,
)

router = APIRouter(
    prefix="/business-settings",
    tags=["Business Settings"]
)


@router.post("/", response_model=BusinessSettingsResponse, status_code=201)
def create_business_settings(
    settings: BusinessSettingsCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(BusinessSettings).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Business settings already exist"
        )

    new_settings = BusinessSettings(**settings.model_dump())

    db.add(new_settings)
    db.commit()
    db.refresh(new_settings)

    return new_settings


@router.get("/", response_model=BusinessSettingsResponse)
def get_business_settings(db: Session = Depends(get_db)):
    settings = db.query(BusinessSettings).first()

    if not settings:
        raise HTTPException(
            status_code=404,
            detail="Business settings not found"
        )

    return settings


@router.put("/", response_model=BusinessSettingsResponse)
def update_business_settings(
    settings_data: BusinessSettingsUpdate,
    db: Session = Depends(get_db)
):
    settings = db.query(BusinessSettings).first()

    if not settings:
        raise HTTPException(
            status_code=404,
            detail="Business settings not found"
        )

    update_data = settings_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(settings, key, value)

    db.commit()
    db.refresh(settings)

    return settings


@router.delete("/", status_code=204)
def delete_business_settings(db: Session = Depends(get_db)):
    settings = db.query(BusinessSettings).first()

    if not settings:
        raise HTTPException(
            status_code=404,
            detail="Business settings not found"
        )

    db.delete(settings)
    db.commit()

    return None
