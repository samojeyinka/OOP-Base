from app.core.topics import DIFFICULTY_TOTALS, OOP_TOPICS
from app.schemas.dashboard import (
    DashboardSummaryResponse,
    DifficultyProgress,
    OverallProgress,
    TopicProgress,
)


class DashboardService:
    async def get_summary(self, _user_id: str) -> DashboardSummaryResponse:
        total_problems = sum(topic.total_problems for topic in OOP_TOPICS)
        topics = [
            TopicProgress(
                order=topic.order,
                slug=topic.slug,
                title=topic.title,
                description=topic.description,
                level=topic.level,
                solved=0,
                in_progress=0,
                total=topic.total_problems,
            )
            for topic in OOP_TOPICS
        ]
        difficulty_breakdown = [
            DifficultyProgress(difficulty=level, solved=0, total=total)
            for level, total in DIFFICULTY_TOTALS
        ]
        overall = OverallProgress(
            solved_problems=0,
            in_progress_problems=0,
            total_problems=total_problems,
            topics_started=0,
            total_topics=len(OOP_TOPICS),
            completion_percentage=0.0,
        )
        return DashboardSummaryResponse(
            overall=overall,
            difficulty_breakdown=difficulty_breakdown,
            topics=topics,
            recent_activity=[],
        )
