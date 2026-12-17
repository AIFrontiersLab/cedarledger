# Components (C4 level 3)

| # | Stage | Role | Critical | Source |
|---|---|---|---|---|
| 1 | `intake` (Intake) | `ingest` | yes | built-in |
| 2 | `corpus_retrieval` (Corpus Retrieval) | `retrieve` | no | built-in |
| 3 | `signal_enricher` (Signal Enricher) | `enrich` | no | [component](../components/signal_enricher.md) |
| 4 | `ranking_cache` (Ranking Cache) | `cache` | no | [component](../components/ranking_cache.md) |
| 5 | `frozen_base_model` (Frozen Base Model) | `score` | no | [component](../components/frozen_base_model.md) |
| 6 | `lora_modules` (LoRA Modules) | `score` | no | [component](../components/lora_modules.md) |
| 7 | `training_loop` (Training Loop) | `score` | no | [component](../components/training_loop.md) |
| 8 | `graceful_fallback` (Graceful Fallback) | `fallback` | no | built-in |
| 9 | `access_policy` (Access Policy) | `policy` | yes | built-in |
| 10 | `token_budget_governor` (Token Budget Governor) | `budget` | no | [component](../components/token_budget_governor.md) |
| 11 | `answer_assembly` (Answer Assembly) | `answer` | yes | built-in |

Each concept component follows the same internal layout so reviewers can navigate
any of them blind: `config.py`, `port.py`, `service.py`, `validators.py`, `models.py`,
`metrics.py`, `errors.py`, `adapter.py`.
