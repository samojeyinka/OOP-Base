from typing import Literal

from pydantic import BaseModel, Field

from app.core.topics import DifficultyLevel

ValidationStrategy = Literal['behavioural', 'structural', 'hybrid']


class ProblemExample(BaseModel):
    input: str
    output: str
    explanation: str


class HiddenTestCase(BaseModel):
    name: str
    test_code: str
    is_structural: bool = False


class ValidationConfig(BaseModel):
    strategy: ValidationStrategy
    required_classes: list[str] = Field(default_factory=list)
    required_methods: dict[str, list[str]] = Field(default_factory=dict)
    timeout_seconds: int = Field(default=3, ge=1, le=10)
    memory_limit_mb: int = Field(default=64, ge=16, le=256)


class TopicSummary(BaseModel):
    order: int = Field(ge=1)
    slug: str
    title: str
    description: str
    level: DifficultyLevel
    problem_count: int = Field(ge=0)
    target_problem_count: int = Field(ge=1)


class ProblemSummary(BaseModel):
    id: str
    slug: str
    title: str
    topic_slug: str
    topic_title: str
    difficulty: DifficultyLevel
    concepts: list[str]
    summary: str
    estimated_minutes: int = Field(ge=1)


class ProblemDetail(ProblemSummary):
    description: str
    requirements: list[str]
    starter_code: str
    expected_behavior: list[str]
    examples: list[ProblemExample]
    hints: list[str]


class ProblemListResponse(BaseModel):
    items: list[ProblemSummary]
    total: int = Field(ge=0)
    page: int = Field(ge=1)
    page_size: int = Field(ge=1, le=100)
