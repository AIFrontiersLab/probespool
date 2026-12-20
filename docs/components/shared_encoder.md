# Shared Encoder

A transformer-based encoder that processes input data to extract general features applicable to all tasks.

| Property | Value |
|---|---|
| Stage | `shared_encoder` |
| Role | `score` |
| Interface | `process(ctx) -> None` |
| Critical | no |
| Source | `src/multi_task_fine_tuning/components/shared_encoder/` |
| Tests | `tests/unit/components/test_component_shared_encoder.py` |

## Behaviour

Blends upstream prior scores with query-aware relevance and reorders candidates.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Output is sorted by descending score.

## On failure

Run degrades; fallback restores upstream prior order.

## Metrics

- `component_shared_encoder_runs_total`
- `component_shared_encoder_candidates_out` (histogram)
- `component_shared_encoder_removed_total`
