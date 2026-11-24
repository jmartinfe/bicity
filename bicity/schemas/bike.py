from datetime import datetime
from pydantic import BaseModel, ConfigDict, field_validator

from bicity.db.models.bike import BikeStatus


class BikeBase(BaseModel):
    serial_number: str


class BikeCreate(BikeBase):
    pass


class BikeUpdate(BaseModel):
    serial_number: str | None = None
    status: BikeStatus | None = None
    retired_at: datetime | None = None
    
    @field_validator("status")
    @classmethod
    def status_cannot_be_retired(cls, v):
        if v == BikeStatus.RETIRED:
            raise ValueError("Use the retire endpoint to retire a bike")
        return v


class BikeRead(BikeBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    status: BikeStatus
