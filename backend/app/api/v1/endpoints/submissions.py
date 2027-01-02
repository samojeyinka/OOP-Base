from typing import Any

from fastapi import APIRouter, Depends, Query, status
from pymongo.asynchronous.database import AsyncDatabase

from app.api.dependencies import get_current_user
from app.db.client import get_db
from app.db.repositories.submission_repository import SubmissionRepository
from app.execution.interface import CodeExecutionEngine, UnconfiguredExecutionEngine
from app.schemas.auth import UserPublic
from app.schemas.submission import (
    CreateSubmissionRequest,
    SubmissionListResponse,
    SubmissionResponse,
)
from app.services.problem_service import ProblemService
from app.services.submission_service import SubmissionService

router = APIRouter(prefix='/submissions', tags=['submissions'])


def get_submission_repository(
    database: AsyncDatabase[dict[str, Any]] = Depends(get_db),
) -> SubmissionRepository:
    return SubmissionRepository(database)


def get_execution_engine() -> CodeExecutionEngine:
    return UnconfiguredExecutionEngine()


def get_submission_service(
    submission_repository: SubmissionRepository = Depends(get_submission_repository),
    execution_engine: CodeExecutionEngine = Depends(get_execution_engine),
) -> SubmissionService:
    return SubmissionService(submission_repository, ProblemService(), execution_engine)


@router.post('', response_model=SubmissionResponse, status_code=status.HTTP_201_CREATED)
async def create_submission(
    payload: CreateSubmissionRequest,
    current_user: UserPublic = Depends(get_current_user),
    submission_service: SubmissionService = Depends(get_submission_service),
) -> SubmissionResponse:
    return await submission_service.create_submission(current_user.id, payload)


@router.get('', response_model=SubmissionListResponse)
async def list_submissions(
    problem_slug: str | None = Query(default=None, max_length=120),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    current_user: UserPublic = Depends(get_current_user),
    submission_service: SubmissionService = Depends(get_submission_service),
) -> SubmissionListResponse:
    return await submission_service.list_user_submissions(
        user_id=current_user.id,
        problem_slug=problem_slug,
        page=page,
        page_size=page_size,
    )


@router.get('/{submission_id}', response_model=SubmissionResponse)
async def get_submission(
    submission_id: str,
    current_user: UserPublic = Depends(get_current_user),
    submission_service: SubmissionService = Depends(get_submission_service),
) -> SubmissionResponse:
    return await submission_service.get_submission_for_user(submission_id, current_user.id)
