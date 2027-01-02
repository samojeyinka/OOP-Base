from fastapi import APIRouter, Depends, Query

from app.core.topics import DifficultyLevel
from app.schemas.problem import TopicSummary
from app.services.problem_service import ProblemService

router = APIRouter(prefix='/topics', tags=['topics'])


def get_problem_service() -> ProblemService:
    return ProblemService()


@router.get('', response_model=list[TopicSummary])
async def list_topics(
    level: DifficultyLevel | None = Query(default=None),
    problem_service: ProblemService = Depends(get_problem_service),
) -> list[TopicSummary]:
    return problem_service.list_topics(level=level)


@router.get('/{slug}', response_model=TopicSummary)
async def get_topic(
    slug: str,
    problem_service: ProblemService = Depends(get_problem_service),
) -> TopicSummary:
    return problem_service.get_topic_by_slug(slug)
