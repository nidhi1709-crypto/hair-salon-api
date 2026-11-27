
from sqlalchemy import Column, Integer, Date, String, DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class Holiday(Base):
    __tablename__ = "holidays"

    id = Column(Integer, primary_key=True, index=True)

    branch_id = Column(Integer, nullable=False)

    holiday_date = Column(Date, nullable=False)

    reason = Column(String(255), nullable=False)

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
