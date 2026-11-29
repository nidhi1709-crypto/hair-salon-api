
from sqlalchemy import (
    Column,
    Integer,
    Date,
    Time,
    String,
    DateTime,
    UniqueConstraint,
    CheckConstraint,
)
from sqlalchemy.sql import func

from app.database.database import Base


class StaffShift(Base):
    __tablename__ = "staff_shifts"

    __table_args__ = (
        UniqueConstraint(
            "staff_id",
            "shift_date",
            name="uq_staff_shifts_staff_date",
        ),
        CheckConstraint(
            "end_time > start_time",
            name="ck_staff_shift_end_after_start",
        ),
        CheckConstraint(
            """
            (
                break_start IS NULL AND break_end IS NULL
            )
            OR
            (
                break_start IS NOT NULL
                AND break_end IS NOT NULL
                AND break_start >= start_time
                AND break_end <= end_time
                AND break_end > break_start
            )
            """,
            name="ck_staff_shift_valid_break",
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    branch_id = Column(Integer, nullable=False, index=True)
    staff_id = Column(Integer, nullable=False, index=True)

    shift_date = Column(Date, nullable=False)

    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)

    break_start = Column(Time, nullable=True)
    break_end = Column(Time, nullable=True)

    notes = Column(String(500), nullable=True)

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
