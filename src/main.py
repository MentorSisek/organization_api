from fastapi import FastAPI

from api.handlers import routers
from api.middlewares import CheckAPIKeyMiddleware

description = """
При запросе к каждому эндпоинту необходимо передать в заголовке X-API-KEY.
"""


app = FastAPI(title='Organization API', description=description, version='0.1.0')

[app.include_router(router) for router in routers]

app.add_middleware(CheckAPIKeyMiddleware)
