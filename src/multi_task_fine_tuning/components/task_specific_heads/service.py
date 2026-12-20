"""Task-Specific Heads service.

Role: ``answer``. Assembles a citation-backed answer, or abstains when evidence is insufficient.

Responsibility (from the architecture specification):
    Separate linear layers or small neural networks for each task, taking the shared encoder's output to produce task-specific predictions.

The service specialises :class:`AnswerStage` and wraps it with this
component's contract checks, metrics, and per-run report.
"""

from __future__ import annotations

from multi_task_fine_tuning.components.task_specific_heads.config import CONFIG, TaskSpecificHeadsConfig
from multi_task_fine_tuning.components.task_specific_heads.models import TaskSpecificHeadsInput, TaskSpecificHeadsReport
from multi_task_fine_tuning.components.task_specific_heads.validators import validate_input, validate_output
from multi_task_fine_tuning.stages.answer import AnswerStage

METRIC_PREFIX = "component_task_specific_heads"
RUNS = f"{METRIC_PREFIX}_runs_total"
CANDIDATES_OUT = f"{METRIC_PREFIX}_candidates_out"
REMOVED = f"{METRIC_PREFIX}_removed_total"


def record_metrics(metrics, report: TaskSpecificHeadsReport) -> None:
    if metrics is None:
        return
    metrics.inc(RUNS)
    metrics.observe(CANDIDATES_OUT, report.candidates_out)
    if report.removed:
        metrics.inc(REMOVED, len(report.removed))


class TaskSpecificHeadsService(AnswerStage):
    def __init__(self, services, config: TaskSpecificHeadsConfig = CONFIG) -> None:
        super().__init__(config.name, services, description=config.responsibility)
        self.config = config

    def process(self, ctx) -> None:
        validate_input(ctx, self.config)
        before = TaskSpecificHeadsInput.from_context(ctx)
        super().process(ctx)
        if ctx.halted and not ctx.candidates:
            report = TaskSpecificHeadsReport.diff(self.name, before, [], halted=True)
        else:
            validate_output(ctx, before, self.config)
            report = TaskSpecificHeadsReport.diff(self.name, before, [c.doc_id for c in ctx.candidates])
        ctx.metadata.setdefault("reports", {})[self.name] = report.to_dict()
        record_metrics(self.services.metrics, report)

    def describe(self) -> dict:
        info = super().describe()
        info.update({"display_name": self.config.display_name, "interface": self.config.interface})
        return info
