
from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    SmallInteger,
    DateTime,
    UniqueConstraint
)
from sqlalchemy.sql import func

from app.database.database import Base


class BranchSettings(Base):
    __tablename__ = "branch_settings"

    __table_args__ = (
        UniqueConstraint("branch_id", name="uq_branch_settings_branch_id"),
    )

    id = Column(Integer, primary_key=True, index=True)

    # Branch reference from another group's module
    branch_id = Column(Integer, nullable=False)

    # Online booking settings
    online_booking_enabled = Column(
        Boolean,
        nullable=False,
        default=True
    )

    slot_interval_minutes = Column(
        SmallInteger,
        nullable=False,
        default=30
    )

    notice_needed_minutes = Column(
        Integer,
        nullable=False,
        default=60
    )

    days_ahead = Column(
        SmallInteger,
        nullable=False,
        default=30
    )

    # Contact and address details
    phone = Column(String(20), nullable=True)
    email = Column(String(255), nullable=True)
    street = Column(String(255), nullable=True)
    area = Column(String(150), nullable=True)
    city = Column(String(100), nullable=True)
    pin_code = Column(String(12), nullable=True)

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
