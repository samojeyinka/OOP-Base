from typing import Literal

from pydantic import BaseModel

DatabaseState = Literal['connected', 'disconnected', 'not_configured']


class HealthResponse(BaseModel):
    status: Literal['ok', 'degraded']
    service: str
    version: str
    environment: str
    database: DatabaseState
