
from sqlalchemy import (
    Column,
    Integer,
    SmallInteger,
    Boolean,
    Time,
    DateTime,
    UniqueConstraint,
    CheckConstraint
)
from sqlalchemy.sql import func

from app.database.database import Base


class BranchWorkingHours(Base):
    __tablename__ = "branch_working_hours"

    __table_args__ = (
        UniqueConstraint(
            "branch_id",
            "day_of_week",
            name="uq_branch_working_hours_branch_day"
        ),
        CheckConstraint(
            "day_of_week >= 0 AND day_of_week <= 6",
            name="check_day_of_week"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    # Branch reference from another group's module
    branch_id = Column(Integer, nullable=False)

    # 0 = Sunday, 1 = Monday, ..., 6 = Saturday
    day_of_week = Column(SmallInteger, nullable=False)

    is_open = Column(Boolean, nullable=False, default=True)

    opening_time = Column(Time, nullable=True)
    closing_time = Column(Time, nullable=True)

    break_from = Column(Time, nullable=True)
    break_to = Column(Time, nullable=True)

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
