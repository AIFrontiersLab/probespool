"""Stage catalog for Multi-Task Fine-Tuning.

Declares the default stage order and registers every built-in and component stage
with the plugin registry. Imports of stage classes are deferred so configuration
modules can read ``DEFAULT_STAGE_ORDER`` without import cycles.
"""

from __future__ import annotations

DEFAULT_STAGE_ORDER = [
    "intake",
    "corpus_retrieval",
    "signal_enricher",
    "ranking_cache",
    "shared_encoder",
    "graceful_fallback",
    "access_policy",
    "token_budget_governor",
    "audit_recorder",
    "task_specific_heads",
]

BUILTINS = {
    "intake": "ingest",
    "corpus_retrieval": "retrieve",
    "relevance_scoring": "score",
    "access_policy": "policy",
    "graceful_fallback": "fallback",
    "answer_assembly": "answer",
}

COMPONENTS = [
    {"name": 'Shared Encoder', "slug": "shared_encoder", "role": "score", "origin": "spec"},
    {"name": 'Task-Specific Heads', "slug": "task_specific_heads", "role": "answer", "origin": "spec"},
    {"name": 'Signal Enricher', "slug": "signal_enricher", "role": "enrich", "origin": "padded"},
    {"name": 'Ranking Cache', "slug": "ranking_cache", "role": "cache", "origin": "padded"},
    {"name": 'Token Budget Governor', "slug": "token_budget_governor", "role": "budget", "origin": "padded"},
    {"name": 'Audit Recorder', "slug": "audit_recorder", "role": "audit", "origin": "padded"},
]


def register_all(registry) -> None:
    from multi_task_fine_tuning.components import COMPONENT_FACTORIES
    from multi_task_fine_tuning.stages import ROLE_CLASSES

    for name, role in BUILTINS.items():
        cls = ROLE_CLASSES[role]
        registry.register(name, role, lambda services, cls=cls, name=name: cls(name, services), source="builtin")
    for name, (role, factory) in COMPONENT_FACTORIES.items():
        registry.register(name, role, factory, source="component")
