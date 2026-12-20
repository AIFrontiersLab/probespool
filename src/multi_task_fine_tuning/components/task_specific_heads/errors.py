"""Errors raised by Task-Specific Heads. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from multi_task_fine_tuning.kernel.errors import StageError


class TaskSpecificHeadsError(StageError):
    code = "task_specific_heads_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("task_specific_heads", message, retryable=retryable, details=details)


class TaskSpecificHeadsContractViolation(TaskSpecificHeadsError):
    code = "task_specific_heads_contract_violation"
