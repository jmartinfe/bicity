
from select import select
from sqlalchemy.orm import Session, contains_eager

from bicity.db.models.bike import Bike, BikeStatus
from bicity.db.models.dock import Dock
from  uuid import UUID

class BikeRepository:

    def __init__(self, db: Session):
        self.db = db

    async def list(self) -> list[Bike]:
        return (await self.db.execute(select(Bike))).scalars().all()

    async def get_available_by_station_id(self, station_id: int) -> list[Bike]:
        stmt = (
            select(Bike)
            .inner_join(Bike.dock)
            .where(Dock.station_id == station_id)
            .where(Bike.status == BikeStatus.AVAILABLE)
            .options(contains_eager(Bike.dock))
        )
        return (await self.db.execute(stmt)).scalars().all()

    async def get_by_id(self, bike_id: UUID) -> Bike | None:
        return await self.db.get(Bike, bike_id)

    async def create(self, bike: Bike) -> Bike:
        self.db.add(bike)
        await self.db.commit()
        await self.db.refresh(bike)
        return bike

    async def delete(self, bike: Bike) -> None:
        self.db.delete(bike)
        await self.db.commit()

    async def update(self, bike: Bike) -> Bike:
        await self.db.commit()
        await self.db.refresh(bike)
        return bike

    async def get_by_serial_number(self, serial_number: str) -> Bike | None:
        stmt = select(Bike).where(Bike.serial_number == serial_number)
        return (await self.db.execute(stmt)).scalars().first()