from skuf import BaseSettings


class Settings(BaseSettings):
	api_key: str

	postgres_dsn: str


settings = Settings()
