from sqlalchemy import DateTime, ForeignKey, Index, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, UTC

from bicity.db.base import Base
from bicity.db.models.user import User
from bicity.db.models.bike import Bike
from bicity.db.models.dock import Dock  

class Trip(Base):
    __tablename__ = 'trips'

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    bike_id: Mapped[int] = mapped_column(ForeignKey("bikes.id"), nullable=False)
    start_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    end_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    start_dock_id: Mapped[int] = mapped_column(ForeignKey("docks.id"), nullable=False)
    end_dock_id: Mapped[int | None] = mapped_column(ForeignKey("docks.id"), nullable=True)

    user: Mapped["User"] = relationship(back_populates="trips")
    bike: Mapped["Bike"] = relationship(back_populates="trips")
    start_dock: Mapped["Dock"] = relationship(foreign_keys=[start_dock_id])
    end_dock: Mapped["Dock | None"] = relationship(foreign_keys=[end_dock_id])

    # Ensure that a bike can only be in one active trip at a time and a user can only have one active trip at a time
    __table_args__ = (
        Index("uq_trip_active_bike", "bike_id", unique=True, postgresql_where=text("end_time IS NULL")),
        Index("uq_trip_active_user", "user_id", unique=True, postgresql_where=text("end_time IS NULL")),
    )