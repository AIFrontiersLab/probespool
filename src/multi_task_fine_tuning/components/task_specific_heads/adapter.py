"""Port and registry adapter for Task-Specific Heads.

Interface from the architecture specification: ``process(ctx) -> None``
"""

from __future__ import annotations

from typing import Protocol

from multi_task_fine_tuning.components.task_specific_heads.config import CONFIG
from multi_task_fine_tuning.components.task_specific_heads.service import TaskSpecificHeadsService
from multi_task_fine_tuning.domain.models import PipelineContext

ROLE = CONFIG.role


class TaskSpecificHeadsPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> TaskSpecificHeadsService:
    return TaskSpecificHeadsService(services)
