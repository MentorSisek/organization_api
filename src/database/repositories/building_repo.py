from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database.models import Building


class BuildingRepository:
	def __init__(self, session: AsyncSession):
		self.session = session

	async def create(self, address: str, latitude: float, longitude: float) -> Building:
		building = Building(address=address, latitude=latitude, longitude=longitude)
		self.session.add(building)
		await self.session.flush()
		return building

	async def get_by_address(self, address: str) -> Building | None:
		query = select(Building).where(Building.address == address)
		result = await self.session.scalars(query)
		return result.one_or_none()

	async def get_by_id(self, building_id: int) -> Building | None:
		return await self.session.get(Building, building_id)

	async def get_all(self) -> list[Building]:
		result = await self.session.scalars(select(Building))
		return list(result.all())
