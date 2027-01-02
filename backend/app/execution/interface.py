from dataclasses import dataclass, field
from typing import Protocol

from app.schemas.problem import HiddenTestCase, ValidationConfig
from app.schemas.submission import SubmissionStatus


@dataclass(frozen=True)
class ExecutionRequest:
    submission_id: str
    problem_slug: str
    code: str
    validation_config: ValidationConfig
    hidden_tests: tuple[HiddenTestCase, ...]


@dataclass(frozen=True)
class ExecutionTestResult:
    name: str
    passed: bool
    is_structural: bool = False
    message: str | None = None


@dataclass(frozen=True)
class ExecutionResult:
    status: SubmissionStatus
    passed_tests: int
    total_tests: int
    summary: str
    execution_time_ms: int | None = None
    error_message: str | None = None
    test_results: tuple[ExecutionTestResult, ...] = field(default_factory=tuple)


class CodeExecutionEngine(Protocol):
    async def execute(self, request: ExecutionRequest) -> ExecutionResult:
        ...


class UnconfiguredExecutionEngine:
    async def execute(self, request: ExecutionRequest) -> ExecutionResult:
        return ExecutionResult(
            status='Pending',
            passed_tests=0,
            total_tests=len(request.hidden_tests),
            summary='Submission saved. Isolated code execution engine is not connected yet.',
        )
