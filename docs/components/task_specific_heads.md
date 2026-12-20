# Task-Specific Heads

Separate linear layers or small neural networks for each task, taking the shared encoder's output to produce task-specific predictions.

| Property | Value |
|---|---|
| Stage | `task_specific_heads` |
| Role | `answer` |
| Interface | `process(ctx) -> None` |
| Critical | yes |
| Source | `src/multi_task_fine_tuning/components/task_specific_heads/` |
| Tests | `tests/unit/components/test_component_task_specific_heads.py` |

## Behaviour

Assembles a citation-backed answer, or abstains when evidence is insufficient.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Ordering is preserved or intentionally changed per role.

## On failure

Run fails with `stage_failure:<name>`.

## Metrics

- `component_task_specific_heads_runs_total`
- `component_task_specific_heads_candidates_out` (histogram)
- `component_task_specific_heads_removed_total`
