from pydantic_settings import BaseSettings

class Settings(BaseSettings):
	app_name: str = "blan"
	secret_key: str = "changeme"
	algorithm: str = "HS256"
	access_token_expire_minutes: int = 60
	database_url: str = "postgresql+psycopg://blan:blan@db:5432/blan"

	class Config:
		env_file = ".env"

settings = Settings()
