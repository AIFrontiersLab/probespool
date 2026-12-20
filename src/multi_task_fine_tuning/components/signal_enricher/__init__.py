"""Signal Enricher.

Annotates candidates with token counts and query overlap, and collapses duplicate passages.
"""

from multi_task_fine_tuning.components.signal_enricher.adapter import ROLE, build
from multi_task_fine_tuning.components.signal_enricher.config import CONFIG, SignalEnricherConfig
from multi_task_fine_tuning.components.signal_enricher.errors import SignalEnricherError
from multi_task_fine_tuning.components.signal_enricher.service import SignalEnricherService

__all__ = ["CONFIG", "ROLE", "build", "SignalEnricherConfig", "SignalEnricherError", "SignalEnricherService"]
