"""Pre- and post-conditions for Shared Encoder.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from multi_task_fine_tuning.components.shared_encoder.config import SharedEncoderConfig
from multi_task_fine_tuning.components.shared_encoder.errors import SharedEncoderContractViolation
from multi_task_fine_tuning.components.shared_encoder.models import SharedEncoderInput


def validate_input(ctx, config: SharedEncoderConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise SharedEncoderContractViolation(
            "too many candidates for shared_encoder",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: SharedEncoderInput, config: SharedEncoderConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise SharedEncoderContractViolation("duplicate candidate ids after shared_encoder")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise SharedEncoderContractViolation(
                "shared_encoder introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise SharedEncoderContractViolation("shared_encoder produced an unsorted ranking")
