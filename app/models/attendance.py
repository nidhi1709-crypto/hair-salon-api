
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


class Attendance(Base):
    __tablename__ = "attendance"

    __table_args__ = (
        UniqueConstraint(
            "staff_id",
            "attendance_date",
            name="uq_attendance_staff_date",
        ),
        CheckConstraint(
            "status IN ('present', 'absent', 'late', 'half_day', 'on_leave')",
            name="ck_attendance_status",
        ),
        CheckConstraint(
            "check_out IS NULL OR (check_in IS NOT NULL AND check_out > check_in)",
            name="ck_attendance_checkout_after_checkin",
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    branch_id = Column(Integer, nullable=False, index=True)
    staff_id = Column(Integer, nullable=False, index=True)

    attendance_date = Column(Date, nullable=False)

    check_in = Column(Time, nullable=True)
    check_out = Column(Time, nullable=True)

    status = Column(
        String(20),
        nullable=False,
        default="present",
    )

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
