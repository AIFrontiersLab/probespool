"""Errors raised by Shared Encoder. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from multi_task_fine_tuning.kernel.errors import StageError


class SharedEncoderError(StageError):
    code = "shared_encoder_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("shared_encoder", message, retryable=retryable, details=details)


class SharedEncoderContractViolation(SharedEncoderError):
    code = "shared_encoder_contract_violation"
