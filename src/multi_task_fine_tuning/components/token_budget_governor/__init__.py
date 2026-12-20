"""Token Budget Governor.

Enforces per-request and global token ceilings before evidence reaches the answer stage.
"""

from multi_task_fine_tuning.components.token_budget_governor.adapter import ROLE, build
from multi_task_fine_tuning.components.token_budget_governor.config import CONFIG, TokenBudgetGovernorConfig
from multi_task_fine_tuning.components.token_budget_governor.errors import TokenBudgetGovernorError
from multi_task_fine_tuning.components.token_budget_governor.service import TokenBudgetGovernorService

__all__ = ["CONFIG", "ROLE", "build", "TokenBudgetGovernorConfig", "TokenBudgetGovernorError", "TokenBudgetGovernorService"]
