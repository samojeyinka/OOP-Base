from fastapi import APIRouter, Depends, Query

from app.core.topics import DifficultyLevel
from app.schemas.problem import ProblemDetail, ProblemListResponse
from app.services.problem_service import ProblemService

router = APIRouter(prefix='/problems', tags=['problems'])


def get_problem_service() -> ProblemService:
    return ProblemService()


@router.get('', response_model=ProblemListResponse)
async def list_problems(
    topic: str | None = Query(default=None),
    difficulty: DifficultyLevel | None = Query(default=None),
    search: str | None = Query(default=None, max_length=120),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    problem_service: ProblemService = Depends(get_problem_service),
) -> ProblemListResponse:
    return problem_service.list_problems(
        topic=topic,
        difficulty=difficulty,
        search=search,
        page=page,
        page_size=page_size,
    )


@router.get('/{slug}', response_model=ProblemDetail)
async def get_problem(
    slug: str,
    problem_service: ProblemService = Depends(get_problem_service),
) -> ProblemDetail:
    return problem_service.get_problem_by_slug(slug)
