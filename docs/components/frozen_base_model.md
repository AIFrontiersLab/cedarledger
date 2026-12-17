# Frozen Base Model

The original pre-trained LLM weights are loaded in inference mode (no gradients computed).

| Property | Value |
|---|---|
| Stage | `frozen_base_model` |
| Role | `score` |
| Interface | `process(ctx) -> None` |
| Critical | no |
| Source | `src/full_tuning_vs_adapters/components/frozen_base_model/` |
| Tests | `tests/unit/components/test_component_frozen_base_model.py` |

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

- `component_frozen_base_model_runs_total`
- `component_frozen_base_model_candidates_out` (histogram)
- `component_frozen_base_model_removed_total`
