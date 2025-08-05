import pytest_asyncio
from fastapi import FastAPI
from fastapi.testclient import TestClient

from api.middlewares import CheckAPIKeyMiddleware
from config import settings


@pytest_asyncio.fixture(scope='session')
async def test_client():
	settings.api_key = 'valid-api-key'
	app = FastAPI()

	app.add_middleware(CheckAPIKeyMiddleware)

	client = TestClient(app)

	@app.get('/test')
	async def test_endpoint():
		return {'message': 'ok'}

	yield client


def test_valid_api_key(test_client):
	response = test_client.get('/test', headers={'X-API-KEY': settings.api_key})
	assert response.status_code == 200
	assert response.json() == {'message': 'ok'}


def test_missing_api_key(test_client):
	response = test_client.get('/test')
	assert response.status_code == 403
	assert response.json() == {'detail': 'Недействительный или отсутствующий API-ключ'}


def test_invalid_api_key(test_client):
	response = test_client.get('/test', headers={'X-API-KEY': 'wrong-key'})
	assert response.status_code == 403
	assert response.json() == {'detail': 'Недействительный или отсутствующий API-ключ'}
