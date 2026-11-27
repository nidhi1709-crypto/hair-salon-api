
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class BranchPhoto(Base):
    __tablename__ = "branch_photos"

    id = Column(Integer, primary_key=True, index=True)

    # Branch reference from another group's module
    branch_id = Column(Integer, nullable=False)

    photo_url = Column(String(500), nullable=False)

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
