from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine

from config import settings

engine = create_async_engine(
	settings.postgres_dsn,
	echo=False,
	future=True,
	pool_size=50,
	max_overflow=20,
	pool_timeout=30,
)


SessionFactory = async_sessionmaker(engine, expire_on_commit=False, autocommit=False)
