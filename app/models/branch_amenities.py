
from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    UniqueConstraint
)
from sqlalchemy.sql import func

from app.database.database import Base


class BranchAmenity(Base):
    __tablename__ = "branch_amenities"

    __table_args__ = (
        UniqueConstraint(
            "branch_id",
            "amenity_name",
            name="uq_branch_amenity"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    # Branch reference from another group's module
    branch_id = Column(Integer, nullable=False)

    amenity_name = Column(String(100), nullable=False)

    is_available = Column(
        Boolean,
        nullable=False,
        default=True
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )