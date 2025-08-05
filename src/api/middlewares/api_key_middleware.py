from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.status import HTTP_403_FORBIDDEN

from config import settings


class CheckAPIKeyMiddleware(BaseHTTPMiddleware):
	async def dispatch(self, request: Request, call_next):
		if request.url.path in ['/docs', '/redoc', '/openapi.json']:
			return await call_next(request)

		api_key = request.headers.get('X-API-KEY')

		if api_key and api_key == settings.api_key:
			return await call_next(request)

		return JSONResponse(
			status_code=HTTP_403_FORBIDDEN,
			content={'detail': 'Недействительный или отсутствующий API-ключ'},
		)
