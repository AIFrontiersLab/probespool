"""Task-Specific Heads.

Separate linear layers or small neural networks for each task, taking the shared encoder's output to produce task-specific predictions.
"""

from multi_task_fine_tuning.components.task_specific_heads.adapter import ROLE, build
from multi_task_fine_tuning.components.task_specific_heads.config import CONFIG, TaskSpecificHeadsConfig
from multi_task_fine_tuning.components.task_specific_heads.errors import TaskSpecificHeadsError
from multi_task_fine_tuning.components.task_specific_heads.service import TaskSpecificHeadsService

__all__ = ["CONFIG", "ROLE", "build", "TaskSpecificHeadsConfig", "TaskSpecificHeadsError", "TaskSpecificHeadsService"]
