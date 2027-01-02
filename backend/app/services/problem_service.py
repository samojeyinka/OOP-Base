from app.core.exceptions import ResourceNotFoundError
from app.core.topics import DifficultyLevel, OOP_TOPICS
from app.data.seed_problems import SEED_PROBLEMS
from app.models.problem import ProblemRecord, to_problem_detail, to_problem_summary
from app.schemas.problem import ProblemDetail, ProblemListResponse, TopicSummary


class ProblemService:
    def __init__(self, records: tuple[ProblemRecord, ...] = SEED_PROBLEMS) -> None:
        self._records = records

    def list_topics(self, level: DifficultyLevel | None = None) -> list[TopicSummary]:
        counts: dict[str, int] = {}
        for record in self._records:
            counts[record.topic_slug] = counts.get(record.topic_slug, 0) + 1

        topics = [
            TopicSummary(
                order=topic.order,
                slug=topic.slug,
                title=topic.title,
                description=topic.description,
                level=topic.level,
                problem_count=counts.get(topic.slug, 0),
                target_problem_count=topic.total_problems,
            )
            for topic in OOP_TOPICS
            if level is None or topic.level == level
        ]
        return topics

    def get_topic_by_slug(self, slug: str) -> TopicSummary:
        normalized = slug.strip().lower()
        for topic in self.list_topics():
            if topic.slug == normalized:
                return topic
        raise ResourceNotFoundError('Topic not found.')

    def list_problems(
        self,
        topic: str | None = None,
        difficulty: DifficultyLevel | None = None,
        search: str | None = None,
        page: int = 1,
        page_size: int = 20,
    ) -> ProblemListResponse:
        filtered = list(self._records)

        if topic:
            normalized_topic = topic.strip().lower()
            filtered = [item for item in filtered if item.topic_slug == normalized_topic]

        if difficulty:
            filtered = [item for item in filtered if item.difficulty == difficulty]

        if search and search.strip():
            query = search.strip().lower()
            filtered = [
                item
                for item in filtered
                if query in item.title.lower()
                or query in item.summary.lower()
                or query in item.topic_title.lower()
                or any(query in concept.lower() for concept in item.concepts)
            ]

        total = len(filtered)
        start = (page - 1) * page_size
        end = start + page_size
        page_items = [to_problem_summary(record) for record in filtered[start:end]]

        return ProblemListResponse(
            items=page_items,
            total=total,
            page=page,
            page_size=page_size,
        )

    def get_problem_record_by_slug(self, slug: str) -> ProblemRecord:
        normalized = slug.strip().lower()
        for record in self._records:
            if record.slug == normalized:
                return record
        raise ResourceNotFoundError('Problem not found.')

    def get_problem_by_slug(self, slug: str) -> ProblemDetail:
        return to_problem_detail(self.get_problem_record_by_slug(slug))
