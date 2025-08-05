from pydantic import BaseModel, Field, model_validator

from .activity import ActivityResponse
from .base import ResponseModel
from .building import BuildingResponse


class OrganizationResponse(ResponseModel):
	id: int = Field(description='id организации')
	name: str = Field(min_length=1, description='Название организации')
	phones: list[str] = Field(
		default=[], description='Список контактных телефонов для связи'
	)
	building: BuildingResponse = Field(..., description='Здание')
	activities: list[ActivityResponse] = Field(
		default=[], description='Список деятельностей организации'
	)


class OrganizationByActivityQuery(BaseModel):
	id: int | None = Field(None, description='id деятельности')
	name: str | None = Field(None, min_length=1, description='Название деятельности')

	@model_validator(mode='after')
	def check_id_or_name(cls, values):
		if values.get('id') is None and values.get('name') is None:
			raise ValueError('Укажите хотя бы один параметр: id или name')
		return values


class OrganizationByBuildingQuery(BaseModel):
	id: int | None = Field(None, description='id здания')
	address: str | None = Field(None, min_length=1, description='Адрес здания')

	@model_validator(mode='after')
	def check_id_or_address(cls, values):
		if values.get('id') is None and values.get('address') is None:
			raise ValueError('Укажите хотя бы один параметр: id или address')
		return values


class OrganizationByCoordinatesQuery(BaseModel):
	latitude: float | None = Field(None, ge=-90, le=90, description='Широта центра')
	longitude: float | None = Field(None, ge=-180, le=180, description='Долгота центра')
	radius: float | None = Field(None, gt=0, description='Радиус в км.')
	lat_min: float | None = Field(
		None,
		ge=-90,
		le=90,
		description='[Прямоугольная область] Минимальная широта (не может быть больше максимальной)',
	)
	lat_max: float | None = Field(
		None,
		ge=-90,
		le=90,
		description='[Прямоугольная область] Максимальная широта (не может быть меньше минимальной)',
	)
	lon_min: float | None = Field(
		None,
		ge=-180,
		le=180,
		description='[Прямоугольная область] Минимальная долгота (не может быть больше максимальной)',
	)
	lon_max: float | None = Field(
		None,
		ge=-180,
		le=180,
		description='[Прямоугольная область] Максимальная долгота (не может быть меньше минимальной)',
	)

	@model_validator(mode='after')
	def check_coordinates(cls, values):
		if (
			values.get('latitude') is not None
			and values.get('longitude') is not None
			and values.get('radius_km') is not None
		):
			return values

		if (
			values.get('lat_min') is not None
			and values.get('lat_max') is not None
			and values.get('lon_min') is not None
			and values.get('lon_max') is not None
		):
			if values.get('lat_min') > values.get('lat_max'):
				raise ValueError(
					'[Прямоугольная область] Минимальная широта (не может быть больше максимальной)'
				)
			if values.get('lon_min') > values.get('lon_max'):
				raise ValueError(
					'[Прямоугольная область] Минимальная долгота (не может быть больше максимальной)'
				)
			return values

		raise ValueError(
			'Необходимо передать либо координаты центра и радиус (в км.), либо прямоугольную область'
		)
