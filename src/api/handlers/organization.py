from fastapi import APIRouter, Depends, HTTPException, Query
from loguru import logger

from api.dependencies import get_uow
from api.schemas import (
	OrganizationByActivityQuery,
	OrganizationByBuildingQuery,
	OrganizationByCoordinatesQuery,
	OrganizationResponse,
)
from database.uow import UnitOfWork

router = APIRouter(prefix='/organizations', tags=['Organization'])


@router.get(
	'/{organization_id}',
	response_model=OrganizationResponse,
	summary='Возвращает организацию по id',
)
async def get_organization_handler(
	organization_id: int, uow: UnitOfWork = Depends(get_uow)
):
	organization = await uow.organization_repo.get_by_id(organization_id)
	if organization is None:
		raise HTTPException(status_code=404, detail='Организация не найдена')
	return organization


@router.get(
	'',
	response_model=OrganizationResponse,
	summary='Возвращает организацию по названию',
	description='Необходимо передать точное название организации с учетом регистра',
)
async def get_organization_by_name_handler(
	name: str = Query(..., min_length=1, description='Название организации'),
	uow: UnitOfWork = Depends(get_uow),
):
	organization = await uow.organization_repo.get_by_name(name)
	if organization is None:
		raise HTTPException(status_code=404, detail='Организация не найдена')
	return organization


@router.get(
	'/by-building',
	response_model=list[OrganizationResponse],
	summary='Возвращает список организаций в здании',
	description='Необходимо передать либо ID здания, либо его адрес',
)
async def get_organizations_by_building_id_handler(
	query: OrganizationByBuildingQuery = Query(...),
	uow: UnitOfWork = Depends(get_uow),
):
	if query.id:
		building = await uow.building_repo.get_by_id(query.id)
	else:
		building = await uow.building_repo.get_by_address(query.address)  # type: ignore

	if building is None:
		raise HTTPException(status_code=404, detail='Здание не найдено')

	result = await uow.organization_repo.get_by_building_id(building.id)
	logger.info(f'Найдено организаций в здании с id({building.id}): {len(result)}')

	return result


@router.get(
	'/by-coordinates',
	response_model=list[OrganizationResponse],
	summary='Возвращает список организаций по координатам',
	description='Необходимо передать либо координаты центра и радиус (в км.), либо прямоугольную область',
)
async def get_organizations_by_coordinates_handler(
	query: OrganizationByCoordinatesQuery = Query(...),
	uow: UnitOfWork = Depends(get_uow),
):
	if query.radius is not None:
		return await uow.organization_repo.get_by_radius(
			query.latitude,  # type: ignore
			query.longitude,  # type: ignore
			query.radius,  # type: ignore
		)
	else:
		return await uow.organization_repo.get_by_rectangle(
			query.lat_min,  # type: ignore
			query.lat_max,  # type: ignore
			query.lon_min,  # type: ignore
			query.lon_max,  # type: ignore
		)


@router.get(
	'/by-activity',
	response_model=list[OrganizationResponse],
	summary='Возвращает список организаций по деятельности',
	description='Необходимо передать либо ID деятельности, либо ее название',
)
async def get_organizations_by_activity_id_handler(
	query: OrganizationByActivityQuery = Query(...),
	uow: UnitOfWork = Depends(get_uow),
):
	if query.id is not None:
		activity = await uow.activity_repo.get_by_id(query.id)

	else:
		activity = await uow.activity_repo.get_by_name(query.name)  # type: ignore

	if activity is None:
		raise HTTPException(status_code=404, detail='Деятельность не найдена')

	result = await uow.organization_repo.get_by_activities([activity])
	logger.info(
		f'Найдено организаций по деятельности с id({activity.id}): {len(result)}'
	)
	return result
