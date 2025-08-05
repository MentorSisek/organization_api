from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database.models import Activity


class ActivityRepository:
	def __init__(self, session: AsyncSession):
		self.session = session

	async def create(self, name: str, parent_id: int | None = None) -> Activity:
		activity = Activity(name=name, parent_id=parent_id)
		self.session.add(activity)
		await self.session.flush()
		return activity

	async def get_by_id(self, activity_id: int) -> Activity | None:
		return await self.session.get(Activity, activity_id)

	async def get_by_name(self, name: str) -> Activity | None:
		return await self.session.scalar(select(Activity).where(Activity.name == name))

	async def get_all(self) -> list[Activity]:
		result = await self.session.scalars(select(Activity))
		return list(result.all())

	async def add_subactivity(self, activity_id: int, subactivity_id: int) -> None:
		subactivity = Activity(id=subactivity_id, parent_id=activity_id)
		self.session.add(subactivity)
		await self.session.flush()
