
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.branch_settings import BranchSettings
from app.schemas.branch_settings import (
    BranchSettingsCreate,
    BranchSettingsUpdate,
    BranchSettingsResponse,
)

router = APIRouter(
    prefix="/branch-settings",
    tags=["Branch Settings"]
)


@router.post("/", response_model=BranchSettingsResponse, status_code=201)
def create_branch_settings(
    settings_data: BranchSettingsCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(BranchSettings).filter(
        BranchSettings.branch_id == settings_data.branch_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Settings already exist for this branch"
        )

    new_settings = BranchSettings(**settings_data.model_dump())

    db.add(new_settings)
    db.commit()
    db.refresh(new_settings)

    return new_settings


@router.get("/{branch_id}", response_model=BranchSettingsResponse)
def get_branch_settings(
    branch_id: int,
    db: Session = Depends(get_db)
):
    settings = db.query(BranchSettings).filter(
        BranchSettings.branch_id == branch_id
    ).first()

    if not settings:
        raise HTTPException(
            status_code=404,
            detail="Branch settings not found"
        )

    return settings


@router.put("/{branch_id}", response_model=BranchSettingsResponse)
def update_branch_settings(
    branch_id: int,
    settings_data: BranchSettingsUpdate,
    db: Session = Depends(get_db)
):
    settings = db.query(BranchSettings).filter(
        BranchSettings.branch_id == branch_id
    ).first()

    if not settings:
        raise HTTPException(
            status_code=404,
            detail="Branch settings not found"
        )

    update_data = settings_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(settings, key, value)

    db.commit()
    db.refresh(settings)

    return settings


@router.delete("/{branch_id}", status_code=204)
def delete_branch_settings(
    branch_id: int,
    db: Session = Depends(get_db)
):
    settings = db.query(BranchSettings).filter(
        BranchSettings.branch_id == branch_id
    ).first()

    if not settings:
        raise HTTPException(
            status_code=404,
            detail="Branch settings not found"
        )

    db.delete(settings)
    db.commit()

    return None
