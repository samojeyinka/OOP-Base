from fastapi import APIRouter, Depends

from app.core.config import Settings, get_settings
from app.db.client import DatabaseManager, get_database_manager
from app.schemas.health import HealthResponse

router = APIRouter(tags=['health'])


@router.get('/health', response_model=HealthResponse)
async def health_check(
    settings: Settings = Depends(get_settings),
    db_manager: DatabaseManager = Depends(get_database_manager),
) -> HealthResponse:
    database_status = await db_manager.check_status()
    overall_status = 'ok' if database_status == 'connected' else 'degraded'
    return HealthResponse(
        status=overall_status,
        service=settings.app_name,
        version=settings.app_version,
        environment=settings.app_env,
        database=database_status,
    )
