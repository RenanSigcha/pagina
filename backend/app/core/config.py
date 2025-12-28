from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    project_name: str = "Credito Inventario API"
    api_v1_str: str = "/api/v1"
    database_url: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/credito"
    secret_key: str = "change-me"
    access_token_expire_minutes: int = 60 * 24
    create_tables_on_startup: bool = True


settings = Settings()
