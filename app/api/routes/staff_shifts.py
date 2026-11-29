
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from pydantic import ValidationError

from app.database.database import get_db
from app.models.staff_shifts import StaffShift
from app.schemas.staff_shift import (
    StaffShiftCreate,
    StaffShiftUpdate,
    StaffShiftResponse,
)

router = APIRouter(
    prefix="/staff-shifts",
    tags=["Staff Shifts"]
)


# CREATE STAFF SHIFT
@router.post("/", response_model=StaffShiftResponse, status_code=201)
def create_staff_shift(
    shift_data: StaffShiftCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(StaffShift).filter(
        StaffShift.staff_id == shift_data.staff_id,
        StaffShift.shift_date == shift_data.shift_date
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="This staff member already has a shift on this date"
        )

    new_shift = StaffShift(**shift_data.model_dump())

    try:
        db.add(new_shift)
        db.commit()
        db.refresh(new_shift)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="A shift already exists for this staff member on this date"
        )

    return new_shift


# GET ALL STAFF SHIFTS
@router.get("/", response_model=list[StaffShiftResponse])
def get_staff_shifts(
    branch_id: int | None = None,
    staff_id: int | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(StaffShift)

    if branch_id is not None:
        query = query.filter(StaffShift.branch_id == branch_id)

    if staff_id is not None:
        query = query.filter(StaffShift.staff_id == staff_id)

    return query.order_by(
        StaffShift.shift_date,
        StaffShift.start_time
    ).all()


# GET STAFF SHIFT BY ID
@router.get("/{shift_id}", response_model=StaffShiftResponse)
def get_staff_shift(
    shift_id: int,
    db: Session = Depends(get_db)
):
    shift = db.query(StaffShift).filter(
        StaffShift.id == shift_id
    ).first()

    if not shift:
        raise HTTPException(
            status_code=404,
            detail="Staff shift not found"
        )

    return shift


# UPDATE STAFF SHIFT
@router.put("/{shift_id}", response_model=StaffShiftResponse)
def update_staff_shift(
    shift_id: int,
    shift_data: StaffShiftUpdate,
    db: Session = Depends(get_db)
):
    shift = db.query(StaffShift).filter(
        StaffShift.id == shift_id
    ).first()

    if not shift:
        raise HTTPException(
            status_code=404,
            detail="Staff shift not found"
        )

    update_data = shift_data.model_dump(exclude_unset=True)

    merged_data = {
        "branch_id": shift.branch_id,
        "staff_id": shift.staff_id,
        "shift_date": shift.shift_date,
        "start_time": shift.start_time,
        "end_time": shift.end_time,
        "break_start": shift.break_start,
        "break_end": shift.break_end,
        "notes": shift.notes,
    }

    merged_data.update(update_data)

    try:
        validated_data = StaffShiftCreate.model_validate(merged_data)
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
        if key not in ("branch_id", "staff_id", "shift_date"):
            setattr(shift, key, value)

    try:
        db.commit()
        db.refresh(shift)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Could not update this staff shift because of a conflict"
        )

    return shift


# DELETE STAFF SHIFT
@router.delete("/{shift_id}", status_code=204)
def delete_staff_shift(
    shift_id: int,
    db: Session = Depends(get_db)
):
    shift = db.query(StaffShift).filter(
        StaffShift.id == shift_id
    ).first()

    if not shift:
        raise HTTPException(
            status_code=404,
            detail="Staff shift not found"
        )

    db.delete(shift)
    db.commit()

    return None
