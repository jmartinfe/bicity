from datetime import datetime
from pydantic import BaseModel, ConfigDict

from bicity.db.models.dock import DockStatus

class DockBase(BaseModel):
    station_id: int

class DockCreate(DockBase):
    pass

class DockUpdate(BaseModel):
    bike_id: int | None = None
    status: DockStatus | None = None
    retired_at: datetime | None = None

class DockRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: DockStatus
    bike_id: int | None