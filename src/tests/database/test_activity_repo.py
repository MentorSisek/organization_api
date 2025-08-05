import pytest

from database.uow import UnitOfWork


@pytest.mark.asyncio
async def test_create_activity(uow_sql: UnitOfWork):
	name = 'Еда'
	activity = await uow_sql.activity_repo.create(name=name)

	activity_from_db = await uow_sql.activity_repo.get_by_id(activity.id)

	assert activity_from_db is not None
	assert activity_from_db.name == name
	assert activity_from_db.parent_id is None


@pytest.mark.asyncio
async def test_create_activity_with_parent(uow_sql: UnitOfWork):
	parent = await uow_sql.activity_repo.create(name='Еда')
	child = await uow_sql.activity_repo.create(
		name='Мясная продукция', parent_id=parent.id
	)

	child_from_db = await uow_sql.activity_repo.get_by_id(child.id)

	assert child_from_db is not None
	assert child_from_db.name == 'Мясная продукция'
	assert child_from_db.parent_id == parent.id


@pytest.mark.asyncio
async def test_get_by_name(uow_sql: UnitOfWork):
	name = 'Молочная продукция'
	await uow_sql.activity_repo.create(name=name)

	activity = await uow_sql.activity_repo.get_by_name(name)

	assert activity is not None
	assert activity.name == name


@pytest.mark.asyncio
async def test_get_by_id_returns_none(uow_sql: UnitOfWork):
	activity = await uow_sql.activity_repo.get_by_id(999)
	assert activity is None


@pytest.mark.asyncio
async def test_get_all_activities(uow_sql: UnitOfWork):
	names = ['Еда', 'Мясная продукция', 'Молочная продукция']
	for name in names:
		await uow_sql.activity_repo.create(name=name)

	all_activities = await uow_sql.activity_repo.get_all()

	assert len(all_activities) >= 3
	retrieved_names = [a.name for a in all_activities]
	for name in names:
		assert name in retrieved_names
