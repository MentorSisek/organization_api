from pydantic import Field

from api.schemas.base import ResponseModel


class BuildingResponse(ResponseModel):
	id: int = Field(description='id здания')
	address: str = Field(min_length=1, description='Адрес здания')
	latitude: float = Field(ge=-90, le=90, description='Широта')
	longitude: float = Field(ge=-180, le=180, description='Долгота')
