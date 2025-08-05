import pytest

from database.uow import UnitOfWork


@pytest.mark.asyncio
async def test_create_organization(uow_sql: UnitOfWork):
	building = await uow_sql.building_repo.create('ул. Свободы, 10', 55.75, 37.61)
	name = 'Организация 1'
	phones = ['+70000000001']

	organization = await uow_sql.organization_repo.create(name, phones, building.id)
	result = await uow_sql.organization_repo.get_by_id(organization.id)

	assert result is not None
	assert result.name == name
	assert result.phones == phones
	assert result.building_id == building.id


@pytest.mark.asyncio
async def test_get_by_name(uow_sql: UnitOfWork):
	building = await uow_sql.building_repo.create('ул. Примерная, 11', 55.75, 37.61)
	name = 'TestOrg'

	await uow_sql.organization_repo.create(name, ['+79999999999'], building.id)
	result = await uow_sql.organization_repo.get_by_name(name)

	assert result is not None
	assert result.name == name


@pytest.mark.asyncio
async def test_get_by_building_id(uow_sql: UnitOfWork):
	building = await uow_sql.building_repo.create('ул. Базовая, 2', 55.75, 37.61)

	await uow_sql.organization_repo.create('Org A', ['+70000000001'], building.id)
	await uow_sql.organization_repo.create('Org B', ['+70000000002'], building.id)

	orgs = await uow_sql.organization_repo.get_by_building_id(building.id)

	assert len(orgs) == 2
	names = [o.name for o in orgs]
	assert 'Org A' in names
	assert 'Org B' in names


@pytest.mark.asyncio
async def test_get_by_id_returns_none(uow_sql: UnitOfWork):
	result = await uow_sql.organization_repo.get_by_id(999)
	assert result is None


@pytest.mark.asyncio
async def test_get_by_activity_ids(uow_sql: UnitOfWork):
	building = await uow_sql.building_repo.create('ул. Активная, 7', 55.75, 37.61)
	activity = await uow_sql.activity_repo.create('Образование')

	org = await uow_sql.organization_repo.create(
		'Школа №1', ['+79998887766'], building.id
	)
	await uow_sql.organization_repo.add_activity(org.id, activity.id)

	subactivity = await uow_sql.activity_repo.create(
		'Школьное образование', parent_id=activity.id
	)

	orgs = await uow_sql.organization_repo.get_by_activities([subactivity])

	assert len(orgs) == 1
	assert orgs[0].name == 'Школа №1'


@pytest.mark.asyncio
async def test_get_by_radius(uow_sql: UnitOfWork):
	building = await uow_sql.building_repo.create('ул. Радиусная, 1', 55.75, 37.61)
	await uow_sql.organization_repo.create('OrgNear', ['+70000000003'], building.id)

	orgs = await uow_sql.organization_repo.get_by_radius(55.75, 37.61, radius_km=1)

	assert any(o.name == 'OrgNear' for o in orgs)


@pytest.mark.asyncio
async def test_get_by_rectangle(uow_sql: UnitOfWork):
	building = await uow_sql.building_repo.create('ул. Прямоугольная, 5', 55.75, 37.61)
	await uow_sql.organization_repo.create('OrgBox', ['+70000000004'], building.id)

	orgs = await uow_sql.organization_repo.get_by_rectangle(55.7, 55.8, 37.6, 37.7)

	assert any(o.name == 'OrgBox' for o in orgs)
