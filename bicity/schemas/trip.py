from datetime import datetime
from pydantic import BaseModel, ConfigDict


class TripCreate(BaseModel):
    bike_id: int


class TripEnd(BaseModel):
    end_dock_id: int


class TripRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    bike_id: int
    start_dock_id: int
    end_dock_id: int | None
    start_time: datetime
    end_time: datetime | None