from collections.abc import AsyncGenerator

from database.core import SessionFactory
from database.uow import UnitOfWork


async def get_uow() -> AsyncGenerator[UnitOfWork]:
	async with UnitOfWork(SessionFactory) as uow:
		yield uow
