"""Extension points: stage factories and lifecycle hooks."""

from multi_task_fine_tuning.plugins.hooks import HookManager
from multi_task_fine_tuning.plugins.registry import StageRegistry

__all__ = ["HookManager", "StageRegistry"]
