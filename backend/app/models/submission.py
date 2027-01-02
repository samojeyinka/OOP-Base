from datetime import UTC, datetime
from typing import Any

from app.schemas.submission import SubmissionResponse

SUBMISSIONS_COLLECTION = 'submissions'


def to_submission_response(document: dict[str, Any]) -> SubmissionResponse:
    submitted_at = document.get('submitted_at')
    if not isinstance(submitted_at, datetime):
        submitted_at = datetime.now(UTC)

    return SubmissionResponse(
        id=str(document['_id']),
        user_id=str(document['user_id']),
        problem_slug=str(document['problem_slug']),
        problem_title=str(document['problem_title']),
        topic_slug=str(document['topic_slug']),
        difficulty=document['difficulty'],
        code=str(document['code']),
        status=document['status'],
        passed_tests=int(document.get('passed_tests', 0)),
        total_tests=int(document.get('total_tests', 0)),
        execution_time_ms=document.get('execution_time_ms'),
        summary=str(document.get('summary', '')),
        error_message=document.get('error_message'),
        submitted_at=submitted_at,
    )
