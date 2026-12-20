"""Port and registry adapter for Shared Encoder.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from multi_task_fine_tuning.components.shared_encoder.config import CONFIG
from multi_task_fine_tuning.components.shared_encoder.service import SharedEncoderService
from multi_task_fine_tuning.domain.models import PipelineContext

ROLE = CONFIG.role


class SharedEncoderPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> SharedEncoderService:
    return SharedEncoderService(services)
