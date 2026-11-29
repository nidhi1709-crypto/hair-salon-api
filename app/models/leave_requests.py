
from sqlalchemy import (
    Column,
    Integer,
    Date,
    String,
    Text,
    DateTime,
    CheckConstraint,
)
from sqlalchemy.sql import func

from app.database.database import Base


class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    __table_args__ = (
        CheckConstraint(
            "end_date >= start_date",
            name="ck_leave_end_date_after_start",
        ),
        CheckConstraint(
            "leave_type IN ('casual', 'sick', 'emergency', 'other')",
            name="ck_leave_type",
        ),
        CheckConstraint(
            "status IN ('pending', 'approved', 'rejected', 'cancelled')",
            name="ck_leave_status",
        ),
    )

    id = Column(Integer, primary_key=True, index=True)

    branch_id = Column(Integer, nullable=False, index=True)
    staff_id = Column(Integer, nullable=False, index=True)

    leave_type = Column(String(20), nullable=False)

    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)

    reason = Column(Text, nullable=False)

    status = Column(
        String(20),
        nullable=False,
        default="pending",
    )

    # Staff ID of the person reviewing the request
    reviewed_by_staff_id = Column(Integer, nullable=True)

    admin_comment = Column(Text, nullable=True)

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
