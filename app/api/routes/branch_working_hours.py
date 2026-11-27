
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import ValidationError

from app.database.database import get_db
from app.models.branch_working_hours import BranchWorkingHours
from app.schemas.branch_working_hours import (
    BranchWorkingHoursCreate,
    BranchWorkingHoursUpdate,
    BranchWorkingHoursResponse,
)

router = APIRouter(
    prefix="/working-hours",
    tags=["Branch Working Hours"]
)


# CREATE WORKING HOURS
@router.post("/", response_model=BranchWorkingHoursResponse, status_code=201)
def create_working_hours(
    hours_data: BranchWorkingHoursCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(BranchWorkingHours).filter(
        BranchWorkingHours.branch_id == hours_data.branch_id,
        BranchWorkingHours.day_of_week == hours_data.day_of_week
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Working hours already exist for this branch and day"
        )

    new_hours = BranchWorkingHours(**hours_data.model_dump())

    db.add(new_hours)
    db.commit()
    db.refresh(new_hours)

    return new_hours


# GET WORKING HOURS
@router.get(
    "/{branch_id}",
    response_model=list[BranchWorkingHoursResponse]
)
def get_working_hours(
    branch_id: int,
    db: Session = Depends(get_db)
):
    hours = db.query(BranchWorkingHours).filter(
        BranchWorkingHours.branch_id == branch_id
    ).order_by(
        BranchWorkingHours.day_of_week
    ).all()

    return hours


# UPDATE WORKING HOURS
@router.put(
    "/{hours_id}",
    response_model=BranchWorkingHoursResponse
)
def update_working_hours(
    hours_id: int,
    hours_data: BranchWorkingHoursUpdate,
    db: Session = Depends(get_db)
):
    hours = db.query(BranchWorkingHours).filter(
        BranchWorkingHours.id == hours_id
    ).first()

    if not hours:
        raise HTTPException(
            status_code=404,
            detail="Working hours not found"
        )

    update_data = hours_data.model_dump(exclude_unset=True)

    merged_data = {
        "branch_id": hours.branch_id,
        "day_of_week": hours.day_of_week,
        "is_open": hours.is_open,
        "opening_time": hours.opening_time,
        "closing_time": hours.closing_time,
        "break_from": hours.break_from,
        "break_to": hours.break_to,
    }

    merged_data.update(update_data)

    # Clear timings when the day is closed
    if merged_data["is_open"] is False:
        merged_data["opening_time"] = None
        merged_data["closing_time"] = None
        merged_data["break_from"] = None
        merged_data["break_to"] = None

    # Validate the complete updated record
    try:
        validated_data = BranchWorkingHoursCreate.model_validate(
            merged_data
        )

    except ValidationError as error:
        error_details = [
            {
                "loc": item["loc"],
                "msg": item["msg"],
                "type": item["type"]
            }
            for item in error.errors()
        ]

        raise HTTPException(
            status_code=422,
            detail=error_details
        )

    validated_values = validated_data.model_dump()

    for key, value in validated_values.items():
        if key not in ("branch_id", "day_of_week"):
            setattr(hours, key, value)

    db.commit()
    db.refresh(hours)

    return hours


# DELETE WORKING HOURS
@router.delete("/{hours_id}", status_code=204)
def delete_working_hours(
    hours_id: int,
    db: Session = Depends(get_db)
):
    hours = db.query(BranchWorkingHours).filter(
        BranchWorkingHours.id == hours_id
    ).first()

    if not hours:
        raise HTTPException(
            status_code=404,
            detail="Working hours not found"
        )

    db.delete(hours)
    db.commit()

    return None
