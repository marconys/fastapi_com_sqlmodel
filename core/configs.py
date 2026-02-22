from pydantic_settings import BaseSettings
from pydantic import AnyUrl


class Settings(BaseSettings):
    API_V1_STR: str = "/api/v1"
    DB_URL: AnyUrl = "postgresql+asyncpg://postgres:123456@localhost:5433/faculdadedb"

    model_config = {
        "case_sensitive": True,
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }


# Instancie fora da classe para uso global no projeto
settings = Settings()
