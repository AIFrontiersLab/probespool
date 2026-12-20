"""Concept-specific components. Each one specialises a stage role with its own
configuration, validation, metrics, and errors."""

from multi_task_fine_tuning.components.audit_recorder import adapter as _audit_recorder
from multi_task_fine_tuning.components.ranking_cache import adapter as _ranking_cache
from multi_task_fine_tuning.components.shared_encoder import adapter as _shared_encoder
from multi_task_fine_tuning.components.signal_enricher import adapter as _signal_enricher
from multi_task_fine_tuning.components.task_specific_heads import adapter as _task_specific_heads
from multi_task_fine_tuning.components.token_budget_governor import adapter as _token_budget_governor

COMPONENT_FACTORIES = {
    "shared_encoder": (_shared_encoder.ROLE, _shared_encoder.build),
    "task_specific_heads": (_task_specific_heads.ROLE, _task_specific_heads.build),
    "signal_enricher": (_signal_enricher.ROLE, _signal_enricher.build),
    "ranking_cache": (_ranking_cache.ROLE, _ranking_cache.build),
    "token_budget_governor": (_token_budget_governor.ROLE, _token_budget_governor.build),
    "audit_recorder": (_audit_recorder.ROLE, _audit_recorder.build),
}
