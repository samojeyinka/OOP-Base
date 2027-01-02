from app.core.exceptions import ForbiddenError, ResourceNotFoundError
from app.db.repositories.submission_repository import SubmissionRepository
from app.execution.interface import CodeExecutionEngine, ExecutionRequest
from app.models.submission import to_submission_response
from app.schemas.submission import (
    CreateSubmissionRequest,
    SubmissionListResponse,
    SubmissionResponse,
)
from app.services.problem_service import ProblemService


class SubmissionService:
    def __init__(
        self,
        submission_repository: SubmissionRepository,
        problem_service: ProblemService,
        execution_engine: CodeExecutionEngine,
    ) -> None:
        self._submissions = submission_repository
        self._problems = problem_service
        self._engine = execution_engine

    async def create_submission(
        self,
        user_id: str,
        payload: CreateSubmissionRequest,
    ) -> SubmissionResponse:
        problem = self._problems.get_problem_record_by_slug(payload.problem_slug)

        created = await self._submissions.create_submission(
            {
                'user_id': user_id,
                'problem_slug': problem.slug,
                'problem_title': problem.title,
                'topic_slug': problem.topic_slug,
                'difficulty': problem.difficulty,
                'code': payload.code,
                'status': 'Pending',
                'passed_tests': 0,
                'total_tests': len(problem.hidden_tests),
                'execution_time_ms': None,
                'summary': 'Submission received.',
                'error_message': None,
            }
        )
        submission_id = str(created['_id'])

        execution_result = await self._engine.execute(
            ExecutionRequest(
                submission_id=submission_id,
                problem_slug=problem.slug,
                code=payload.code,
                validation_config=problem.validation_config,
                hidden_tests=problem.hidden_tests,
            )
        )

        updated = await self._submissions.update_evaluation(
            submission_id,
            {
                'status': execution_result.status,
                'passed_tests': execution_result.passed_tests,
                'total_tests': execution_result.total_tests,
                'execution_time_ms': execution_result.execution_time_ms,
                'summary': execution_result.summary,
                'error_message': execution_result.error_message,
            },
        )
        return to_submission_response(updated or created)

    async def list_user_submissions(
        self,
        user_id: str,
        problem_slug: str | None = None,
        page: int = 1,
        page_size: int = 20,
    ) -> SubmissionListResponse:
        documents, total = await self._submissions.list_by_user(
            user_id=user_id,
            problem_slug=problem_slug,
            page=page,
            page_size=page_size,
        )
        return SubmissionListResponse(
            items=[to_submission_response(doc) for doc in documents],
            total=total,
            page=page,
            page_size=page_size,
        )

    async def get_submission_for_user(
        self,
        submission_id: str,
        user_id: str,
    ) -> SubmissionResponse:
        document = await self._submissions.find_by_id(submission_id)
        if document is None:
            raise ResourceNotFoundError('Submission not found.')
        if str(document.get('user_id')) != user_id:
            raise ForbiddenError('You do not have permission to view this submission.')
        return to_submission_response(document)
