
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.holidays import Holiday
from app.schemas.holidays import (
    HolidayCreate,
    HolidayUpdate,
    HolidayResponse,
)

router = APIRouter(
    prefix="/holidays",
    tags=["Holidays"]
)


@router.post("/", response_model=HolidayResponse, status_code=201)
def create_holiday(
    holiday_data: HolidayCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(Holiday).filter(
        Holiday.branch_id == holiday_data.branch_id,
        Holiday.holiday_date == holiday_data.holiday_date
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="Holiday already exists for this branch and date"
        )

    new_holiday = Holiday(**holiday_data.model_dump())

    db.add(new_holiday)
    db.commit()
    db.refresh(new_holiday)

    return new_holiday


@router.get("/{branch_id}", response_model=list[HolidayResponse])
def get_branch_holidays(
    branch_id: int,
    db: Session = Depends(get_db)
):
    holidays = db.query(Holiday).filter(
        Holiday.branch_id == branch_id
    ).order_by(Holiday.holiday_date).all()

    return holidays


@router.put("/{holiday_id}", response_model=HolidayResponse)
def update_holiday(
    holiday_id: int,
    holiday_data: HolidayUpdate,
    db: Session = Depends(get_db)
):
    holiday = db.query(Holiday).filter(
        Holiday.id == holiday_id
    ).first()

    if not holiday:
        raise HTTPException(
            status_code=404,
            detail="Holiday not found"
        )

    update_data = holiday_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(holiday, key, value)

    db.commit()
    db.refresh(holiday)

    return holiday


@router.delete("/{holiday_id}", status_code=204)
def delete_holiday(
    holiday_id: int,
    db: Session = Depends(get_db)
):
    holiday = db.query(Holiday).filter(
        Holiday.id == holiday_id
    ).first()

    if not holiday:
        raise HTTPException(
            status_code=404,
            detail="Holiday not found"
        )

    db.delete(holiday)
    db.commit()

    return None
