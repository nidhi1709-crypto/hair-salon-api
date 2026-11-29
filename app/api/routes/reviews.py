
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database.database import get_db
from app.models.review import Review
from app.schemas.review import (
    ReviewCreate,
    ReviewUpdate,
    ReviewResponse,
)

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"],
)


# CREATE REVIEW
@router.post("/", response_model=ReviewResponse, status_code=201)
def create_review(
    review_data: ReviewCreate,
    db: Session = Depends(get_db),
):
    existing_review = db.query(Review).filter(
        Review.appointment_id == review_data.appointment_id
    ).first()

    if existing_review:
        raise HTTPException(
            status_code=409,
            detail="A review already exists for this appointment",
        )

    review = Review(**review_data.model_dump())

    try:
        db.add(review)
        db.commit()
        db.refresh(review)
        return review

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Review already exists for this appointment",
        )


# GET ALL REVIEWS
@router.get("/", response_model=list[ReviewResponse])
def get_reviews(
    branch_id: int | None = Query(default=None, gt=0),
    customer_id: int | None = Query(default=None, gt=0),
    staff_id: int | None = Query(default=None, gt=0),
    review_status: str | None = Query(
        default=None,
        pattern="^(pending|published|hidden)$",
    ),
    db: Session = Depends(get_db),
):
    query = db.query(Review)

    if branch_id is not None:
        query = query.filter(Review.branch_id == branch_id)

    if customer_id is not None:
        query = query.filter(Review.customer_id == customer_id)

    if staff_id is not None:
        query = query.filter(Review.staff_id == staff_id)

    if review_status is not None:
        query = query.filter(Review.status == review_status)

    return query.order_by(Review.created_at.desc()).all()


# GET REVIEW BY ID
@router.get("/{review_id}", response_model=ReviewResponse)
def get_review(
    review_id: int,
    db: Session = Depends(get_db),
):
    review = db.query(Review).filter(
        Review.id == review_id
    ).first()

    if not review:
        raise HTTPException(
            status_code=404,
            detail="Review not found",
        )

    return review


# UPDATE REVIEW
@router.put("/{review_id}", response_model=ReviewResponse)
def update_review(
    review_id: int,
    review_data: ReviewUpdate,
    db: Session = Depends(get_db),
):
    review = db.query(Review).filter(
        Review.id == review_id
    ).first()

    if not review:
        raise HTTPException(
            status_code=404,
            detail="Review not found",
        )

    update_data = review_data.model_dump(exclude_unset=True)

    # Validate the merged review data
    merged_data = {
        "branch_id": review.branch_id,
        "customer_id": review.customer_id,
        "staff_id": review.staff_id,
        "appointment_id": review.appointment_id,
        "rating": review.rating,
        "review_text": review.review_text,
    }

    merged_data.update({
        key: value
        for key, value in update_data.items()
        if key != "status"
    })

    ReviewCreate.model_validate(merged_data)

    for key, value in update_data.items():
        setattr(review, key, value)

    try:
        db.commit()
        db.refresh(review)
        return review

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Unable to update review",
        )


# DELETE REVIEW
@router.delete("/{review_id}", status_code=204)
def delete_review(
    review_id: int,
    db: Session = Depends(get_db),
):
    review = db.query(Review).filter(
        Review.id == review_id
    ).first()

    if not review:
        raise HTTPException(
            status_code=404,
            detail="Review not found",
        )

    db.delete(review)
    db.commit()

    return None
