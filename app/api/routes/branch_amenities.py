
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.branch_amenities import BranchAmenity
from app.schemas.branch_amenities import (
    BranchAmenityCreate,
    BranchAmenityUpdate,
    BranchAmenityResponse,
)

router = APIRouter(
    prefix="/branch-amenities",
    tags=["Branch Amenities"]
)


@router.post("/", response_model=BranchAmenityResponse, status_code=201)
def create_amenity(
    amenity_data: BranchAmenityCreate,
    db: Session = Depends(get_db)
):
    existing = db.query(BranchAmenity).filter(
        BranchAmenity.branch_id == amenity_data.branch_id,
        BranchAmenity.amenity_name == amenity_data.amenity_name
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="This amenity already exists for this branch"
        )

    new_amenity = BranchAmenity(**amenity_data.model_dump())

    db.add(new_amenity)
    db.commit()
    db.refresh(new_amenity)

    return new_amenity


@router.get("/{branch_id}", response_model=list[BranchAmenityResponse])
def get_branch_amenities(
    branch_id: int,
    db: Session = Depends(get_db)
):
    amenities = db.query(BranchAmenity).filter(
        BranchAmenity.branch_id == branch_id
    ).order_by(BranchAmenity.amenity_name).all()

    return amenities


@router.put("/{amenity_id}", response_model=BranchAmenityResponse)
def update_amenity(
    amenity_id: int,
    amenity_data: BranchAmenityUpdate,
    db: Session = Depends(get_db)
):
    amenity = db.query(BranchAmenity).filter(
        BranchAmenity.id == amenity_id
    ).first()

    if not amenity:
        raise HTTPException(
            status_code=404,
            detail="Amenity not found"
        )

    update_data = amenity_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(amenity, key, value)

    db.commit()
    db.refresh(amenity)

    return amenity


@router.delete("/{amenity_id}", status_code=204)
def delete_amenity(
    amenity_id: int,
    db: Session = Depends(get_db)
):
    amenity = db.query(BranchAmenity).filter(
        BranchAmenity.id == amenity_id
    ).first()

    if not amenity:
        raise HTTPException(
            status_code=404,
            detail="Amenity not found"
        )

    db.delete(amenity)
    db.commit()

    return None
