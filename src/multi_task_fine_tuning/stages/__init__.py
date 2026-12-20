"""Role implementations. Components specialise one of these strategies."""

from multi_task_fine_tuning.stages.answer import AnswerStage
from multi_task_fine_tuning.stages.approval import ApprovalStage
from multi_task_fine_tuning.stages.audit import AuditStage
from multi_task_fine_tuning.stages.base import Stage, StageServices
from multi_task_fine_tuning.stages.budget import BudgetStage
from multi_task_fine_tuning.stages.cache import CacheStage
from multi_task_fine_tuning.stages.enrich import EnrichStage
from multi_task_fine_tuning.stages.fallback import FallbackStage
from multi_task_fine_tuning.stages.ingest import IngestStage
from multi_task_fine_tuning.stages.policy import PolicyStage
from multi_task_fine_tuning.stages.retrieve import RetrieveStage
from multi_task_fine_tuning.stages.score import ScoreStage

ROLE_CLASSES: dict[str, type[Stage]] = {
    "ingest": IngestStage,
    "retrieve": RetrieveStage,
    "enrich": EnrichStage,
    "score": ScoreStage,
    "cache": CacheStage,
    "policy": PolicyStage,
    "budget": BudgetStage,
    "approval": ApprovalStage,
    "fallback": FallbackStage,
    "audit": AuditStage,
    "answer": AnswerStage,
}

__all__ = ["ROLE_CLASSES", "Stage", "StageServices", *[cls.__name__ for cls in ROLE_CLASSES.values()]]
