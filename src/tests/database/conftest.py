import asyncio
import os
from collections.abc import AsyncGenerator

import asyncpg
import docker
import pytest_asyncio
from sqlalchemy.ext.asyncio import (
	AsyncEngine,
	AsyncSession,
	async_sessionmaker,
)

from database.uow import UnitOfWork


@pytest_asyncio.fixture(scope='session')
async def docker_postgres():
	"""
	Запускаем контейнер Postgres и ждём его готовности через asyncpg

	"""
	client = docker.from_env()
	container = client.containers.run(
		'postgres:17',
		ports={'5432/tcp': 5433},
		environment={
			'POSTGRES_DB': 'test_db',
			'POSTGRES_USER': 'test_user',
			'POSTGRES_PASSWORD': 'test_password',
		},
		detach=True,
		remove=True,
		name='test_postgres_for_pytest',
	)

	async def wait_for_postgres():
		for _ in range(5):
			try:
				conn = await asyncpg.connect(
					user='test_user',
					password='test_password',
					database='test_db',
					host='localhost',
					port=5433,
				)
				await conn.close()
				return
			except Exception:
				await asyncio.sleep(0.5)
		raise RuntimeError('Postgres did not start after waiting')

	await wait_for_postgres()

	dsn = 'postgresql+asyncpg://test_user:test_password@localhost:5433/test_db'
	os.environ['POSTGRES_DSN'] = dsn

	yield dsn

	container.stop()


@pytest_asyncio.fixture(scope='function')
async def async_engine_sql(docker_postgres) -> AsyncGenerator[AsyncEngine]:
	from database.core import engine
	from database.models import Base

	async with engine.begin() as conn:
		await conn.run_sync(Base.metadata.create_all)

	try:
		yield engine
	finally:
		await engine.dispose()


@pytest_asyncio.fixture(scope='function')
async def async_session_sql(async_engine_sql) -> AsyncGenerator[AsyncSession]:
	async_session_factory = async_sessionmaker(
		async_engine_sql, expire_on_commit=False, class_=AsyncSession
	)

	async with async_session_factory() as session:
		yield session


@pytest_asyncio.fixture(scope='function')
async def uow_sql(async_engine_sql) -> AsyncGenerator[UnitOfWork]:
	from database.core import SessionFactory
	from database.models import Base

	async with async_engine_sql.begin() as conn:
		await conn.run_sync(Base.metadata.drop_all)
		await conn.run_sync(Base.metadata.create_all)

	async with UnitOfWork(session_factory=SessionFactory) as uow:
		yield uow
