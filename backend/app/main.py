from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager
import time

from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from pymongo.errors import PyMongoError

from app.api.v1.router import api_router
from app.core.config import Settings, get_settings
from app.core.exceptions import register_exception_handlers
from app.core.logging import configure_logging, get_logger
from app.db.client import DatabaseManager
from app.db.repositories.submission_repository import SubmissionRepository
from app.db.repositories.token_repository import TokenRepository
from app.db.repositories.user_repository import UserRepository

logger = get_logger(__name__)


def create_app(
    settings: Settings | None = None,
    db_manager: DatabaseManager | None = None,
) -> FastAPI:
    active_settings = settings or get_settings()
    configure_logging(active_settings.log_level)
    active_db_manager = db_manager or DatabaseManager()

    @asynccontextmanager
    async def lifespan(application: FastAPI) -> AsyncIterator[None]:
        application.state.db_manager = active_db_manager
        application.state.settings = active_settings
        await active_db_manager.connect(active_settings)
        if active_db_manager.is_configured and db_manager is None:
            try:
                database = active_db_manager.get_database()
                await UserRepository(database).ensure_indexes()
                await TokenRepository(database).ensure_indexes()
                await SubmissionRepository(database).ensure_indexes()
            except PyMongoError as exc:
                logger.warning('Skipping index initialization on startup: %s', exc)
        logger.info('Starting %s (%s)', active_settings.app_name, active_settings.app_env)
        try:
            yield
        finally:
            await active_db_manager.disconnect()
            logger.info('Stopped %s', active_settings.app_name)

    application = FastAPI(
        title=active_settings.app_name,
        version=active_settings.app_version,
        debug=active_settings.debug,
        openapi_url=f'{active_settings.api_v1_prefix}/openapi.json',
        docs_url=f'{active_settings.api_v1_prefix}/docs',
        redoc_url=f'{active_settings.api_v1_prefix}/redoc',
        lifespan=lifespan,
    )
    application.state.db_manager = active_db_manager
    application.state.settings = active_settings
    if settings is not None:
        application.dependency_overrides[get_settings] = lambda: active_settings

    application.add_middleware(
        CORSMiddleware,
        allow_origins=active_settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=['GET', 'POST', 'PUT', 'PATCH', 'DELETE', 'OPTIONS'],
        allow_headers=['Authorization', 'Content-Type'],
    )

    @application.middleware('http')
    async def log_requests(
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        started_at = time.perf_counter()
        response = await call_next(request)
        duration_ms = (time.perf_counter() - started_at) * 1000
        logger.info(
            '%s %s -> %s (%.2fms)',
            request.method,
            request.url.path,
            response.status_code,
            duration_ms,
        )
        return response

    register_exception_handlers(application)
    application.include_router(api_router, prefix=active_settings.api_v1_prefix)
    return application


app = create_app()
