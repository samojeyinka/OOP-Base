from dataclasses import dataclass, field

from app.core.topics import DifficultyLevel
from app.schemas.problem import (
    HiddenTestCase,
    ProblemDetail,
    ProblemExample,
    ProblemSummary,
    ValidationConfig,
)

PROBLEMS_COLLECTION = 'problems'


@dataclass(frozen=True)
class ProblemRecord:
    id: str
    slug: str
    title: str
    topic_slug: str
    topic_title: str
    difficulty: DifficultyLevel
    concepts: tuple[str, ...]
    summary: str
    description: str
    requirements: tuple[str, ...]
    starter_code: str
    expected_behavior: tuple[str, ...]
    examples: tuple[ProblemExample, ...]
    hints: tuple[str, ...]
    estimated_minutes: int
    validation_config: ValidationConfig
    hidden_tests: tuple[HiddenTestCase, ...] = field(default_factory=tuple)


def to_problem_summary(record: ProblemRecord) -> ProblemSummary:
    return ProblemSummary(
        id=record.id,
        slug=record.slug,
        title=record.title,
        topic_slug=record.topic_slug,
        topic_title=record.topic_title,
        difficulty=record.difficulty,
        concepts=list(record.concepts),
        summary=record.summary,
        estimated_minutes=record.estimated_minutes,
    )


def to_problem_detail(record: ProblemRecord) -> ProblemDetail:
    return ProblemDetail(
        id=record.id,
        slug=record.slug,
        title=record.title,
        topic_slug=record.topic_slug,
        topic_title=record.topic_title,
        difficulty=record.difficulty,
        concepts=list(record.concepts),
        summary=record.summary,
        estimated_minutes=record.estimated_minutes,
        description=record.description,
        requirements=list(record.requirements),
        starter_code=record.starter_code,
        expected_behavior=list(record.expected_behavior),
        examples=list(record.examples),
        hints=list(record.hints),
    )
