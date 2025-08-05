from pydantic import Field

from api.schemas.base import ResponseModel


class ActivityResponse(ResponseModel):
	id: int = Field(description='id деятельности')
	name: str = Field(min_length=1, description='Название деятельности')
