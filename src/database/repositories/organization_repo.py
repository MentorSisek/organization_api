import math

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database.models import Organization, OrganizationActivity
from database.models.activity import Activity
from database.models.building import Building


class OrganizationRepository:
	def __init__(self, session: AsyncSession):
		self.session = session

	async def create(
		self, name: str, phones: list[str], building_id: int
	) -> Organization:
		organization = Organization(name=name, phones=phones, building_id=building_id)
		self.session.add(organization)
		await self.session.flush()
		return organization

	async def add_activity(self, organization_id: int, activity_id: int) -> None:
		organization_activity = OrganizationActivity(
			organization_id=organization_id, activity_id=activity_id
		)
		self.session.add(organization_activity)
		await self.session.flush()

	async def get_by_id(self, organization_id: int) -> Organization | None:
		return await self.session.get(Organization, organization_id)

	async def get_by_building_id(self, building_id: int) -> list[Organization]:
		query = select(Organization).where(Organization.building_id == building_id)
		result = await self.session.scalars(query)
		return list(result.all())

	async def get_by_activities(self, activities: list[Activity]) -> list[Organization]:
		subactivity_ids = [
			activity.parent_id
			for activity in activities
			if activity.parent_id is not None
		]
		activity_ids = [activity.id for activity in activities] + subactivity_ids
		unique_activity_ids = set(activity_ids)
		query = (
			select(Organization)
			.join(OrganizationActivity)
			.where(OrganizationActivity.activity_id.in_(unique_activity_ids))
		)

		result = await self.session.scalars(query)
		return list(result.all())

	async def get_by_name(self, name: str) -> Organization:
		query = select(Organization).where(Organization.name == name)
		result = await self.session.scalar(query)
		return result

	async def get_by_radius(
		self, latitude: float, longitude: float, radius_km: float
	) -> list[Organization]:
		lat_range = radius_km / 111  # 1 градус ≈ 111 км
		lon_range = radius_km / (111 * math.cos(math.radians(latitude)))

		lat_min = latitude - lat_range
		lat_max = latitude + lat_range
		lon_min = longitude - lon_range
		lon_max = longitude + lon_range

		query = (
			select(Organization)
			.join(Building, Organization.building_id == Building.id)
			.where(
				Building.latitude.between(lat_min, lat_max),
				Building.longitude.between(lon_min, lon_max),
			)
		)
		result = await self.session.execute(query)
		return list(result.scalars().all())

	async def get_by_rectangle(
		self, lat_min: float, lat_max: float, lon_min: float, lon_max: float
	) -> list[Organization]:
		stmt = (
			select(Organization)
			.join(Building, Organization.building_id == Building.id)
			.where(
				Building.latitude.between(lat_min, lat_max),
				Building.longitude.between(lon_min, lon_max),
			)
		)
		result = await self.session.execute(stmt)
		return list(result.scalars().all())
