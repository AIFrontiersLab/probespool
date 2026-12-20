"""Ports: the interfaces the application core requires from the outside world.

Adapters under ``multi_task_fine_tuning.adapters`` implement these protocols. The core never
imports an adapter directly; the composition root (``container.py``) wires them.
"""

from multi_task_fine_tuning.ports.audit import AuditSink
from multi_task_fine_tuning.ports.cache import RankingCache
from multi_task_fine_tuning.ports.corpus import CorpusRepository
from multi_task_fine_tuning.ports.event_bus import EventBus
from multi_task_fine_tuning.ports.repository import RunRepository
from multi_task_fine_tuning.ports.scorer import RelevanceScorer

__all__ = ["AuditSink", "CorpusRepository", "EventBus", "RankingCache", "RelevanceScorer", "RunRepository"]
