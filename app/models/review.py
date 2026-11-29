
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    UniqueConstraint,
    CheckConstraint,
)
from sqlalchemy.sql import func

from app.database.database import Base


class Review(Base):
    __tablename__ = "reviews"

    __table_args__ = (
        UniqueConstraint(
            "appointment_id",
            name="uq_reviews_appointment_id",
        ),
        CheckConstraint(
            "rating >= 1 AND rating <= 5",
            name="ck_reviews_rating_range",
        ),
        CheckConstraint(
            "status IN ('pending', 'published', 'hidden')",
            name="ck_reviews_valid_status",
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    branch_id = Column(Integer, nullable=False, index=True)
    customer_id = Column(Integer, nullable=False, index=True)
    staff_id = Column(Integer, nullable=False, index=True)
    appointment_id = Column(Integer, nullable=False, index=True)

    rating = Column(Integer, nullable=False)
    review_text = Column(Text, nullable=True)

    status = Column(
        String(20),
        nullable=False,
        default="pending",
        server_default="pending",
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
