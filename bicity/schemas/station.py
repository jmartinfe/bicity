from datetime import datetime
from pydantic import BaseModel, ConfigDict

from bicity.db.models.station import StationStatus

class StationBase(BaseModel):
    latitude: float
    longitude: float

class StationCreate(StationBase):
    pass

class StationUpdate(BaseModel):
    status: StationStatus | None = None
    retired_at: datetime | None = None

class StationRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: StationStatus