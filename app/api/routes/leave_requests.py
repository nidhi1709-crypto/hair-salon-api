
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.database import get_db
from app.models.leave_requests import LeaveRequest
from app.schemas.leave_request import (
    LeaveRequestCreate,
    LeaveRequestUpdate,
    LeaveRequestResponse,
)

router = APIRouter(
    prefix="/leave-requests",
    tags=["Leave Requests"]
)


# CREATE LEAVE REQUEST
@router.post("/", response_model=LeaveRequestResponse, status_code=201)
def create_leave_request(
    leave_data: LeaveRequestCreate,
    db: Session = Depends(get_db)
):
    new_request = LeaveRequest(**leave_data.model_dump())

    try:
        db.add(new_request)
        db.commit()
        db.refresh(new_request)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Could not create leave request because of a database conflict"
        )

    return new_request


# GET ALL LEAVE REQUESTS
@router.get("/", response_model=list[LeaveRequestResponse])
def get_all_leave_requests(
    branch_id: int | None = None,
    staff_id: int | None = None,
    leave_status: str | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(LeaveRequest)

    if branch_id is not None:
        query = query.filter(LeaveRequest.branch_id == branch_id)

    if staff_id is not None:
        query = query.filter(LeaveRequest.staff_id == staff_id)

    if leave_status is not None:
        query = query.filter(LeaveRequest.status == leave_status)

    return query.order_by(
        LeaveRequest.created_at.desc()
    ).all()


# GET LEAVE REQUEST BY ID
@router.get("/{leave_id}", response_model=LeaveRequestResponse)
def get_leave_request(
    leave_id: int,
    db: Session = Depends(get_db)
):
    leave_request = db.query(LeaveRequest).filter(
        LeaveRequest.id == leave_id
    ).first()

    if not leave_request:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    return leave_request


# UPDATE LEAVE REQUEST
@router.put("/{leave_id}", response_model=LeaveRequestResponse)
def update_leave_request(
    leave_id: int,
    leave_data: LeaveRequestUpdate,
    db: Session = Depends(get_db)
):
    leave_request = db.query(LeaveRequest).filter(
        LeaveRequest.id == leave_id
    ).first()

    if not leave_request:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    update_data = leave_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(leave_request, key, value)

    try:
        db.commit()
        db.refresh(leave_request)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Could not update leave request because of a database conflict"
        )

    return leave_request


# DELETE LEAVE REQUEST
@router.delete("/{leave_id}", status_code=204)
def delete_leave_request(
    leave_id: int,
    db: Session = Depends(get_db)
):
    leave_request = db.query(LeaveRequest).filter(
        LeaveRequest.id == leave_id
    ).first()

    if not leave_request:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    db.delete(leave_request)
    db.commit()

    return None
