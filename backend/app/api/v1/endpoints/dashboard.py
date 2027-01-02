from fastapi import APIRouter, Depends

from app.api.dependencies import get_current_user
from app.schemas.auth import UserPublic
from app.schemas.dashboard import DashboardSummaryResponse
from app.services.dashboard_service import DashboardService

router = APIRouter(prefix='/dashboard', tags=['dashboard'])


def get_dashboard_service() -> DashboardService:
    return DashboardService()


@router.get('/summary', response_model=DashboardSummaryResponse)
async def get_dashboard_summary(
    current_user: UserPublic = Depends(get_current_user),
    dashboard_service: DashboardService = Depends(get_dashboard_service),
) -> DashboardSummaryResponse:
    return await dashboard_service.get_summary(current_user.id)
