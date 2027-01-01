from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = BACKEND_ROOT / '.env'

Environment = Literal['development', 'testing', 'staging', 'production']


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding='utf-8',
        case_sensitive=False,
        extra='ignore',
    )

    app_env: Environment = 'development'
    app_name: str = 'OOP-Base API'
    app_version: str = '0.1.0'
    api_v1_prefix: str = '/api/v1'
    debug: bool = False
    log_level: str = 'INFO'

    mongodb_uri: str | None = None
    mongodb_db_name: str = 'oopbase'
    mongodb_server_selection_timeout_ms: int = Field(default=5000, ge=500, le=60000)

    cors_origins: str = 'http://localhost:5173'

    jwt_secret_key: str | None = None
    jwt_algorithm: str = 'HS256'
    access_token_expire_minutes: int = Field(default=30, ge=1, le=10080)

    @field_validator('api_v1_prefix')
    @classmethod
    def validate_api_prefix(cls, value: str) -> str:
        normalized = value.strip().rstrip('/')
        if not normalized.startswith('/'):
            raise ValueError('api_v1_prefix must start with /')
        return normalized

    @field_validator('log_level')
    @classmethod
    def validate_log_level(cls, value: str) -> str:
        normalized = value.strip().upper()
        allowed = {'DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL'}
        if normalized not in allowed:
            raise ValueError(f'log_level must be one of: {", ".join(sorted(allowed))}')
        return normalized

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(',') if origin.strip()]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
