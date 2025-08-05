from database.core import SessionFactory
from database.uow import UnitOfWork


async def seed_data(uow):
	# 1. Создаём здание
	building = await uow.building_repo.create(
		address='г. Москва, ул. Ленина 1, офис 3',
		latitude=55.7558,
		longitude=37.6173,
	)

	# 2. Создаём дерево деятельностей

	# Корневые
	food = await uow.activity_repo.create('Еда')
	automobiles = await uow.activity_repo.create('Автомобили')

	# Подкатегории Еды
	meat = await uow.activity_repo.create('Мясная продукция', parent_id=food.id)
	dairy = await uow.activity_repo.create('Молочная продукция', parent_id=food.id)
	milk = await uow.activity_repo.create('Молоко', parent_id=dairy.id)
	cheese = await uow.activity_repo.create('Сыр', parent_id=dairy.id)

	# Подкатегории Автомобилей
	trucks = await uow.activity_repo.create('Грузовые', parent_id=automobiles.id)
	cars = await uow.activity_repo.create('Легковые', parent_id=automobiles.id)
	parts = await uow.activity_repo.create('Запчасти', parent_id=cars.id)
	accessories = await uow.activity_repo.create('Аксессуары', parent_id=cars.id)

	# 3. Создаём организацию
	org = await uow.organization_repo.create(
		name='ООО Рога и Копыта',
		phones=['2-222-222', '3-333-333', '8-923-666-13-13'],
		building_id=building.id,
	)

	# Привязываем виды деятельности
	await uow.organization_repo.add_activity(org.id, dairy.id)
	await uow.organization_repo.add_activity(org.id, meat.id)


async def main():
	async with UnitOfWork(SessionFactory) as uow:
		await seed_data(uow)


if __name__ == '__main__':
	import asyncio

	asyncio.run(main())
