# Training Loop

Standard fine-tuning loop where gradients are computed only for LoRA parameters. The base model remains static.

| Property | Value |
|---|---|
| Stage | `training_loop` |
| Role | `score` |
| Interface | `process(ctx) -> None` |
| Critical | no |
| Source | `src/full_tuning_vs_adapters/components/training_loop/` |
| Tests | `tests/unit/components/test_component_training_loop.py` |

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

- `component_training_loop_runs_total`
- `component_training_loop_candidates_out` (histogram)
- `component_training_loop_removed_total`
