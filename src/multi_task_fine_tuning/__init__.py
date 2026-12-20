"""Multi-Task Fine-Tuning: governed reference service.

Balancing Enterprise Tasks with Multi-Task Fine-Tuning

Public entry points:

* ``build_container`` - wire the full object graph from settings.
* ``run`` - execute a single request and return the outcome as a dict.
"""

from multi_task_fine_tuning.application.pipeline import run
from multi_task_fine_tuning.container import build_container
from multi_task_fine_tuning.version import __version__

__all__ = ["__version__", "build_container", "run"]
