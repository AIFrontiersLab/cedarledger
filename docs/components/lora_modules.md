# LoRA Modules

Low-rank matrices (A and B) are inserted into the attention and/or feed-forward layers. Only these matrices are updated during backpropagation.

| Property | Value |
|---|---|
| Stage | `lora_modules` |
| Role | `score` |
| Interface | `process(ctx) -> None` |
| Critical | no |
| Source | `src/full_tuning_vs_adapters/components/lora_modules/` |
| Tests | `tests/unit/components/test_component_lora_modules.py` |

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

- `component_lora_modules_runs_total`
- `component_lora_modules_candidates_out` (histogram)
- `component_lora_modules_removed_total`
