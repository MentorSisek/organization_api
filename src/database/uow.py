from sqlalchemy.ext.asyncio import AsyncSession

from database.repositories import (
	ActivityRepository,
	BuildingRepository,
	OrganizationRepository,
)


class UnitOfWork:
	def __init__(self, session_factory):
		self.session_factory = session_factory

	async def __aenter__(self):
		self.session: AsyncSession = self.session_factory()
		self.activity_repo = ActivityRepository(self.session)
		self.organization_repo = OrganizationRepository(self.session)
		self.building_repo = BuildingRepository(self.session)
		return self

	async def __aexit__(
		self,
		exc_type: type[BaseException] | None,
		exc_val: BaseException | None,
		exc_tb: object | None,
	) -> None:
		if exc_type is not None:
			await self.rollback()
		else:
			await self.commit()
		await self.session.close()

	async def commit(self):
		await self.session.commit()

	async def rollback(self):
		await self.session.rollback()
