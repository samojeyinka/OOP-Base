import pytest
from pydantic import ValidationError

from app.core.config import Settings


def test_default_database_name_is_oopbase() -> None:
    settings = Settings(app_env='testing', mongodb_uri=None)
    assert settings.mongodb_db_name == 'oopbase'


def test_cors_origins_parsing() -> None:
    settings = Settings(
        app_env='testing',
        cors_origins='http://localhost:5173, https://oopbase.example.com ,',
    )
    assert settings.cors_origins_list == [
        'http://localhost:5173',
        'https://oopbase.example.com',
    ]


def test_api_prefix_normalizes_trailing_slash() -> None:
    settings = Settings(app_env='testing', api_v1_prefix='/api/v1/')
    assert settings.api_v1_prefix == '/api/v1'


def test_api_prefix_requires_leading_slash() -> None:
    with pytest.raises(ValidationError):
        Settings(app_env='testing', api_v1_prefix='api/v1')


def test_invalid_log_level_rejected() -> None:
    with pytest.raises(ValidationError):
        Settings(app_env='testing', log_level='VERBOSE')
