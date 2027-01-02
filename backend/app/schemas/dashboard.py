from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

from app.core.topics import DifficultyLevel

SubmissionVerdict = Literal[
    'Accepted',
    'Wrong Answer',
    'Syntax Error',
    'Runtime Error',
    'Time Limit Exceeded',
]


class OverallProgress(BaseModel):
    solved_problems: int = Field(ge=0)
    in_progress_problems: int = Field(ge=0)
    total_problems: int = Field(ge=0)
    topics_started: int = Field(ge=0)
    total_topics: int = Field(ge=0)
    completion_percentage: float = Field(ge=0.0, le=100.0)


class DifficultyProgress(BaseModel):
    difficulty: DifficultyLevel
    solved: int = Field(ge=0)
    total: int = Field(ge=0)


class TopicProgress(BaseModel):
    order: int = Field(ge=1)
    slug: str
    title: str
    description: str
    level: DifficultyLevel
    solved: int = Field(ge=0)
    in_progress: int = Field(ge=0)
    total: int = Field(ge=0)


class RecentActivityItem(BaseModel):
    problem_slug: str
    problem_title: str
    topic_title: str
    difficulty: DifficultyLevel
    status: SubmissionVerdict
    submitted_at: datetime


class DashboardSummaryResponse(BaseModel):
    overall: OverallProgress
    difficulty_breakdown: list[DifficultyProgress]
    topics: list[TopicProgress]
    recent_activity: list[RecentActivityItem]
