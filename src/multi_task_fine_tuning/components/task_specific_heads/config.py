"""Static configuration for the Task-Specific Heads component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TaskSpecificHeadsConfig:
    name: str = "task_specific_heads"
    display_name: str = 'Task-Specific Heads'
    role: str = "answer"
    interface: str = 'process(ctx) -> None'
    responsibility: str = "Separate linear layers or small neural networks for each task, taking the shared encoder's output to produce task-specific predictions."
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = TaskSpecificHeadsConfig()
