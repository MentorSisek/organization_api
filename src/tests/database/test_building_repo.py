import pytest

from database.uow import UnitOfWork


@pytest.mark.asyncio
async def test_create_building(uow_sql: UnitOfWork):
	address = 'ул. Тестовая, 123'
	latitude = 55.75
	longitude = 37.61

	building = await uow_sql.building_repo.create(address, latitude, longitude)

	building_from_db = await uow_sql.building_repo.get_by_id(building.id)
	assert building_from_db is not None
	assert building_from_db.address == address
	assert building_from_db.latitude == latitude
	assert building_from_db.longitude == longitude


@pytest.mark.asyncio
async def test_get_by_address(uow_sql: UnitOfWork):
	address = 'пр. Науки, 42'
	latitude = 59.94
	longitude = 30.31

	await uow_sql.building_repo.create(address, latitude, longitude)

	building = await uow_sql.building_repo.get_by_address(address)

	assert building is not None
	assert building.address == address


@pytest.mark.asyncio
async def test_get_by_id_returns_none(uow_sql: UnitOfWork):
	building = await uow_sql.building_repo.get_by_id(1)
	assert building is None


@pytest.mark.asyncio
async def test_get_all(uow_sql: UnitOfWork):
	addresses = [
		('ул. Ленина, 1', 55.75, 37.61),
		('ул. Карла Маркса, 2', 59.94, 30.31),
	]
	for addr, lat, lon in addresses:
		await uow_sql.building_repo.create(addr, lat, lon)

	all_buildings = await uow_sql.building_repo.get_all()

	assert len(all_buildings) >= 2
	retrieved_addresses = [b.address for b in all_buildings]
	for expected_addr, _, _ in addresses:
		assert expected_addr in retrieved_addresses
