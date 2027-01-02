from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, field_validator

from app.core.topics import DifficultyLevel

SubmissionStatus = Literal[
    'Pending',
    'Accepted',
    'Wrong Answer',
    'Syntax Error',
    'Runtime Error',
    'Time Limit Exceeded',
]


class CreateSubmissionRequest(BaseModel):
    problem_slug: str = Field(min_length=1, max_length=120)
    code: str = Field(min_length=1, max_length=50000)

    @field_validator('problem_slug')
    @classmethod
    def normalize_slug(cls, value: str) -> str:
        cleaned = value.strip().lower()
        if not cleaned:
            raise ValueError('Problem slug is required.')
        return cleaned

    @field_validator('code')
    @classmethod
    def validate_non_empty_code(cls, value: str) -> str:
        if not value.strip():
            raise ValueError('Submission code cannot be empty.')
        return value


class SubmissionResponse(BaseModel):
    id: str
    user_id: str
    problem_slug: str
    problem_title: str
    topic_slug: str
    difficulty: DifficultyLevel
    code: str
    status: SubmissionStatus
    passed_tests: int = Field(ge=0)
    total_tests: int = Field(ge=0)
    execution_time_ms: int | None = None
    summary: str
    error_message: str | None = None
    submitted_at: datetime


class SubmissionListResponse(BaseModel):
    items: list[SubmissionResponse]
    total: int = Field(ge=0)
    page: int = Field(ge=1)
    page_size: int = Field(ge=1, le=100)
