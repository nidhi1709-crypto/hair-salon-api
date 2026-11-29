
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from pydantic import ValidationError

from app.database.database import get_db
from app.models.attendance import Attendance
from app.schemas.attendance import (
    AttendanceCreate,
    AttendanceUpdate,
    AttendanceResponse,
)

router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)


# CREATE ATTENDANCE
@router.post("/", response_model=AttendanceResponse, status_code=201)
def create_attendance(
    attendance_data: AttendanceCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Attendance).filter(
        Attendance.staff_id == attendance_data.staff_id,
        Attendance.attendance_date == attendance_data.attendance_date
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Attendance already exists for this staff member on this date"
        )

    new_attendance = Attendance(**attendance_data.model_dump())

    try:
        db.add(new_attendance)
        db.commit()
        db.refresh(new_attendance)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Attendance already exists for this staff member on this date"
        )

    return new_attendance


# GET ALL ATTENDANCE
@router.get("/", response_model=list[AttendanceResponse])
def get_all_attendance(
    branch_id: int | None = None,
    staff_id: int | None = None,
    attendance_status: str | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(Attendance)

    if branch_id is not None:
        query = query.filter(Attendance.branch_id == branch_id)

    if staff_id is not None:
        query = query.filter(Attendance.staff_id == staff_id)

    if attendance_status is not None:
        query = query.filter(Attendance.status == attendance_status)

    return query.order_by(
        Attendance.attendance_date.desc()
    ).all()


# GET ATTENDANCE BY ID
@router.get("/{attendance_id}", response_model=AttendanceResponse)
def get_attendance(
    attendance_id: int,
    db: Session = Depends(get_db)
):
    attendance = db.query(Attendance).filter(
        Attendance.id == attendance_id
    ).first()

    if not attendance:
        raise HTTPException(
            status_code=404,
            detail="Attendance record not found"
        )

    return attendance


# UPDATE ATTENDANCE
@router.put("/{attendance_id}", response_model=AttendanceResponse)
def update_attendance(
    attendance_id: int,
    attendance_data: AttendanceUpdate,
    db: Session = Depends(get_db)
):
    attendance = db.query(Attendance).filter(
        Attendance.id == attendance_id
    ).first()

    if not attendance:
        raise HTTPException(
            status_code=404,
            detail="Attendance record not found"
        )

    update_data = attendance_data.model_dump(exclude_unset=True)

    merged_data = {
        "branch_id": attendance.branch_id,
        "staff_id": attendance.staff_id,
        "attendance_date": attendance.attendance_date,
        "check_in": attendance.check_in,
        "check_out": attendance.check_out,
        "status": attendance.status,
        "notes": attendance.notes,
    }

    merged_data.update(update_data)

    try:
        validated_data = AttendanceCreate.model_validate(merged_data)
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
        if key not in ("branch_id", "staff_id", "attendance_date"):
            setattr(attendance, key, value)

    try:
        db.commit()
        db.refresh(attendance)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Could not update attendance because of a conflict"
        )

    return attendance


# DELETE ATTENDANCE
@router.delete("/{attendance_id}", status_code=204)
def delete_attendance(
    attendance_id: int,
    db: Session = Depends(get_db)
):
    attendance = db.query(Attendance).filter(
        Attendance.id == attendance_id
    ).first()

    if not attendance:
        raise HTTPException(
            status_code=404,
            detail="Attendance record not found"
        )

    db.delete(attendance)
    db.commit()

    return None
