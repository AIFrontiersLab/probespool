"""Pre- and post-conditions for Task-Specific Heads.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from multi_task_fine_tuning.components.task_specific_heads.config import TaskSpecificHeadsConfig
from multi_task_fine_tuning.components.task_specific_heads.errors import TaskSpecificHeadsContractViolation
from multi_task_fine_tuning.components.task_specific_heads.models import TaskSpecificHeadsInput


def validate_input(ctx, config: TaskSpecificHeadsConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise TaskSpecificHeadsContractViolation(
            "too many candidates for task_specific_heads",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: TaskSpecificHeadsInput, config: TaskSpecificHeadsConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise TaskSpecificHeadsContractViolation("duplicate candidate ids after task_specific_heads")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise TaskSpecificHeadsContractViolation(
                "task_specific_heads introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise TaskSpecificHeadsContractViolation("task_specific_heads produced an unsorted ranking")
