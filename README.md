# Full Tuning vs. Adapters

Navigating Full Tuning vs. Adapters: A Cost-Effective Approach to Model Adaptation

[![CI](https://img.shields.io/badge/ci-pytest-blue)](.github/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Dependencies](https://img.shields.io/badge/runtime%20deps-zero-brightgreen)
![Architecture](https://img.shields.io/badge/architecture-hexagonal-purple)

This repository implements **Full Tuning vs. Adapters** as **Adapter Techniques (LoRA)**. The concept path centres on **Frozen Base Model**, **LoRA Modules**, and **Training Loop**. In this design, scoring and ordering stay behind swappable ports. The runtime uses only the Python standard library, so every behaviour in this README can be run and tested on a laptop in seconds.

## Contents

- [Why this exists](#why-this-exists)
- [Architecture at a glance](#architecture-at-a-glance)
- [Pipeline stages](#pipeline-stages)
- [Components](#components)
- [Quick start](#quick-start)
- [HTTP API](#http-api)
- [Configuration](#configuration)
- [Governance model](#governance-model)
- [Resilience model](#resilience-model)
- [Observability](#observability)
- [Design trade-offs](#design-trade-offs)
- [Failure modes](#failure-modes)
- [Project layout](#project-layout)
- [Testing strategy](#testing-strategy)
- [Extending the pipeline](#extending-the-pipeline)
- [Deployment](#deployment)
- [Design integrity](#design-integrity)
- [Limitations](#limitations)

## Why this exists

Engineers face a critical trade-off when adapting Large Language Models (LLMs) to specific tasks: Full Tuning offers potential performance gains but requires prohibitive computational resources, whereas Adapter techniques (like LoRA) offer efficiency but may sacrifice marginal performance. This project addresses the challenge of achieving competitive task performance under a fixed computational budget.

Adapter techniques like LoRA provide a practical, high-ROI solution for adapting large models under strict budget constraints. They offer a near-optimal balance between computational efficiency and task performance, making advanced AI adaptation accessible to a wider range of engineering teams.

Most write-ups of Adapter Techniques (LoRA) stop at a box diagram. This repository goes further: every box is a module, every arrow is a port, and every failure mode named in the design has a test that injects it.

## Architecture at a glance

**Full Tuning vs. Adapters** follows **Adapter Techniques (LoRA)**.

LoRA is selected as the primary architecture because it freezes the pre-trained model weights and injects trainable low-rank decomposition matrices into the weight matrices of the transformer layers. This reduces the number of trainable parameters by up to 10,000x compared to Full Tuning, enabling training on consumer-grade hardware while maintaining performance parity in most downstream tasks.

Concept components and how they collaborate:

- **Frozen Base Model** (`score`): The original pre-trained LLM weights are loaded in inference mode (no gradients computed).

- **LoRA Modules** (`score`): Low-rank matrices (A and B) are inserted into the attention and/or feed-forward layers. Only these matrices are updated during backpropagation.

- **Training Loop** (`score`): Standard fine-tuning loop where gradients are computed only for LoRA parameters. The base model remains static.

The service is hexagonal: inbound adapters (HTTP, CLI) drive an application bus; domain rules and stage strategies sit inside; outbound adapters implement ports for persistence, corpus access, caching, events, and audit. Only `container.py` wires concrete classes.

```mermaid
flowchart TB
    subgraph Inbound[Inbound adapters]
        http[WSGI HTTP API]
        cli[CLI]
    end
    subgraph Application
        bus[Message bus] --> handlers[Use-case handlers]
        handlers --> orch[Orchestrator]
        handlers --> uow[Unit of work]
    end
    subgraph Core[Domain + stages]
        stages[Stage strategies] --> domain[Domain model and rules]
        components[Concept components] --> stages
    end
    subgraph CrossCutting[Cross-cutting]
        res[Resilience]
        gov[Governance]
        obs[Observability]
        wf[Workflows]
    end
    subgraph Outbound[Outbound adapters]
        repo[Run repositories]
        corpus[Corpus]
        cache[TTL cache]
        events[Event bus]
        audit[Audit sinks]
    end
    http --> bus
    cli --> bus
    orch --> stages
    orch --> res
    orch --> obs
    orch --> wf
    stages --> gov
    stages -. ports .-> Outbound
    uow -. ports .-> repo
```

### Request flow

```mermaid
flowchart LR
    client([Client]) --> api[HTTP / CLI adapter]
    api --> bus[[Message bus]]
    bus --> orch{{Orchestrator}}
    orch --> s0["Intake<br/><i>ingest</i>"]
    s0 --> s1["Corpus Retrieval<br/><i>retrieve</i>"]
    s1 --> s2["Signal Enricher<br/><i>enrich</i>"]
    s2 --> s3["Ranking Cache<br/><i>cache</i>"]
    s3 --> s4["Frozen Base Model<br/><i>score</i>"]
    s4 --> s5["LoRA Modules<br/><i>score</i>"]
    s5 --> s6["Training Loop<br/><i>score</i>"]
    s6 --> s7["Graceful Fallback<br/><i>fallback</i>"]
    s7 --> s8["Access Policy<br/><i>policy</i>"]
    s8 --> s9["Token Budget Governor<br/><i>budget</i>"]
    s9 --> s10["Answer Assembly<br/><i>answer</i>"]
    s10 --> out([Outcome: answer or abstain])
    orch -.-> obs[(Metrics / traces / audit)]
    orch -.-> store[(Run repository)]
```

### Data flow

1. Frozen Base Model (score): The original pre-trained LLM weights are loaded in inference mode (no gradients computed).
2. LoRA Modules (score): Low-rank matrices (A and B) are inserted into the attention and/or feed-forward layers. Only these matrices are updated during backpropagation.
3. Training Loop (score): Standard fine-tuning loop where gradients are computed only for LoRA parameters. The base model remains static.

## Pipeline stages

For **Full Tuning vs. Adapters**, the default stage order is `intake`, `corpus_retrieval`, `signal_enricher`, `ranking_cache`, `frozen_base_model`, `lora_modules`, `training_loop`, `graceful_fallback`, `access_policy`, `token_budget_governor`, and `answer_assembly`. Stages are ordered by role so ingest comes first, policy and budget gates sit before release, and answer assembly is last. Override the topology with `pipeline.stages` in any profile or `FULL_TUNING_VS_ADAPTERS_PIPELINE__STAGES`.

| # | Stage | Role | Critical | Source |
|---|---|---|---|---|
| 1 | `intake` (Intake) | `ingest` | yes | built-in |
| 2 | `corpus_retrieval` (Corpus Retrieval) | `retrieve` | no | built-in |
| 3 | `signal_enricher` (Signal Enricher) | `enrich` | no | [component](docs/components/signal_enricher.md) |
| 4 | `ranking_cache` (Ranking Cache) | `cache` | no | [component](docs/components/ranking_cache.md) |
| 5 | `frozen_base_model` (Frozen Base Model) | `score` | no | [component](docs/components/frozen_base_model.md) |
| 6 | `lora_modules` (LoRA Modules) | `score` | no | [component](docs/components/lora_modules.md) |
| 7 | `training_loop` (Training Loop) | `score` | no | [component](docs/components/training_loop.md) |
| 8 | `graceful_fallback` (Graceful Fallback) | `fallback` | no | built-in |
| 9 | `access_policy` (Access Policy) | `policy` | yes | built-in |
| 10 | `token_budget_governor` (Token Budget Governor) | `budget` | no | [component](docs/components/token_budget_governor.md) |
| 11 | `answer_assembly` (Answer Assembly) | `answer` | yes | built-in |

## Components

| Component | Role | Responsibility |
|---|---|---|
| [Frozen Base Model](docs/components/frozen_base_model.md) | `score` | The original pre-trained LLM weights are loaded in inference mode (no gradients computed). |
| [LoRA Modules](docs/components/lora_modules.md) | `score` | Low-rank matrices (A and B) are inserted into the attention and/or feed-forward layers. Only these matrices are updated during backpropagation. |
| [Training Loop](docs/components/training_loop.md) | `score` | Standard fine-tuning loop where gradients are computed only for LoRA parameters. The base model remains static. |
| [Signal Enricher](docs/components/signal_enricher.md) | `enrich` | Annotates candidates with token counts and query overlap, and collapses duplicate passages. |
| [Ranking Cache](docs/components/ranking_cache.md) | `cache` | Short-circuits repeated identical requests with a TTL-bounded ranking cache keyed by principal. |
| [Token Budget Governor](docs/components/token_budget_governor.md) | `budget` | Enforces per-request and global token ceilings before evidence reaches the answer stage. |

Concept modules for **Full Tuning vs. Adapters** live under `src/full_tuning_vs_adapters/components/` (`frozen_base_model/`, `lora_modules/`, and `training_loop/`). Each folder owns its config, port, service, validators, models, metrics, errors, and registry adapter.

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
make test
python -m full_tuning_vs_adapters describe
python -m full_tuning_vs_adapters run examples/requests/governed_query.json
python -m full_tuning_vs_adapters serve --port 8080
```

Library use for **Full Tuning vs. Adapters**:

```python
from full_tuning_vs_adapters import build_container
from full_tuning_vs_adapters.application.commands import RunPipeline

container = build_container()
outcome = container.bus.handle(RunPipeline(request={
    "query": 'How does Full Tuning vs. Adapters address: Compare adaptation strategies under a fixed budget?',
    "principal": {"subject": "alice", "roles": ["reader"], "groups": ["eng"]},
    "candidates": [{"doc_id": "a", "text": 'Compare adaptation strategies under a fixed budget.', "score": 0.8}],
}))
print(outcome["status"], outcome.get("answer"))
```

## HTTP API

| Method | Path | Purpose |
|---|---|---|
| GET | `/healthz` | Liveness for **Full Tuning vs. Adapters** |
| GET | `/readyz` | Readiness (stages loaded, breakers closed, hooks healthy) |
| GET | `/metrics` | Prometheus exposition for this service |
| GET | `/v1/pipeline` | Stage topology for `full_tuning_vs_adapters` |
| POST | `/v1/runs` | Execute a run of this pipeline |
| GET | `/v1/runs` | Recent run summaries |
| GET | `/v1/runs/{run_id}` | Full run record including checkpoints |

A run returns HTTP `200` when completed or abstained. Errors share one envelope: `{"error": {"code", "message", "details"}, "request_id"}`. Full reference: [docs/api/http.md](docs/api/http.md) and [docs/api/openapi.yaml](docs/api/openapi.yaml).

## Configuration

Configuration for **Full Tuning vs. Adapters** follows precedence: code defaults < TOML profile (`--config` or `FULL_TUNING_VS_ADAPTERS_CONFIG`) < environment (`FULL_TUNING_VS_ADAPTERS_<SECTION>__<KEY>`). Unknown keys are rejected at startup.

Knobs that matter most for this design: `FULL_TUNING_VS_ADAPTERS_PIPELINE__TOP_K`, `FULL_TUNING_VS_ADAPTERS_CACHE__ENABLED`, `FULL_TUNING_VS_ADAPTERS_BUDGET__DEFAULT_TOKENS`, and `FULL_TUNING_VS_ADAPTERS_GOVERNANCE__REDACT_PII`.

```bash
FULL_TUNING_VS_ADAPTERS_PIPELINE__TOP_K=5 FULL_TUNING_VS_ADAPTERS_CACHE__ENABLED=false python -m full_tuning_vs_adapters config
```

Profiles: [`config/default.toml`](config/default.toml), `development.toml`, `production.toml`, `test.toml`. Reference: [docs/api/configuration.md](docs/api/configuration.md).

## Governance model

Governance for **Full Tuning vs. Adapters** is enforced by the stages in this pipeline (`budget` and `policy`).

- **Operation authorization:** callers need `run:create` before they can drive **Full Tuning vs. Adapters**.
- **Fail-closed access policy:** tenant, clearance, and ACL checks deny by default; if the policy stage fails, no candidate survives.
- **PII redaction:** e-mail, phone, SSN, and card numbers are redacted before text reaches answer assembly in **Full Tuning vs. Adapters**.
- **Budgets:** per-request token budgets are bounded by a hard ceiling before evidence is released.
- **Evidence-backed release:** answer assembly abstains when surviving evidence is insufficient for **Full Tuning vs. Adapters**.

Details: [docs/architecture/governance.md](docs/architecture/governance.md), [docs/architecture/security.md](docs/architecture/security.md).

## Resilience model

**Full Tuning vs. Adapters** treats `intake`, `access_policy`, and `answer_assembly` as critical (failure stops or fails closed). Non-critical stages such as `corpus_retrieval`, `signal_enricher`, `ranking_cache`, `frozen_base_model`, and `lora_modules` degrade and continue when possible.

| Mechanism | Scope | Behaviour for this service |
|---|---|---|
| Circuit breaker | per stage | closed → open after N failures → half-open after reset |
| Retry | per stage call | exponential backoff, retryable errors only |
| Deadline | per stage | overruns are flagged in events and metrics |
| Bulkhead | per process | rejects work beyond the in-flight limit |
| Rate limiter | per tenant | token bucket on mutating HTTP calls |
| Fallback | pipeline | restores prior-score order when a non-critical stage degrades |

```mermaid
stateDiagram-v2
    [*] --> closed
    closed --> open: failures >= threshold
    open --> half_open: reset timeout elapsed
    half_open --> closed: probe succeeds
    half_open --> open: probe fails
```

Details: [docs/architecture/resilience.md](docs/architecture/resilience.md).

## Observability

Observability is first-class for **Full Tuning vs. Adapters**:

- Structured JSON logs with run and request ids.
- In-process tracing with nested spans (`run` → `stage:<name>`).
- Prometheus metrics: `pipeline_runs_total`, `stage_executions_total`, `stage_duration_ms`, plus `component_frozen_base_model_runs_total`, `component_lora_modules_runs_total`, and `component_training_loop_runs_total`.
- Per-stage checkpoints stored with every run record.
- Domain events on an internal bus (`run.started`, `run.completed`, `run.abstained`, `run.failed`, `stage.degraded`, and `candidate.denied`).

## Design trade-offs

**Selected:** Adapter Techniques (LoRA). LoRA is selected as the primary architecture because it freezes the pre-trained model weights and injects trainable low-rank decomposition matrices into the weight matrices of the transformer layers. This reduces the number of trainable parameters by up to 10,000x compared to Full Tuning, enabling training on consumer-grade hardware while maintaining performance parity in most downstream tasks.

The structural decisions are recorded as ADRs in [docs/adr/](docs/adr/).

## Failure modes


Per-stage behaviour in this repository:
| Stage | Role | On failure |
|---|---|---|
| `intake` (Intake) | `ingest` | Run fails; the request never reaches retrieval. |
| `corpus_retrieval` (Corpus Retrieval) | `retrieve` | Run degrades; supplied candidates (if any) continue. |
| `signal_enricher` (Signal Enricher) | `enrich` | Run degrades; candidates continue without annotations. |
| `ranking_cache` (Ranking Cache) | `cache` | Run degrades; the request is treated as a cache miss. |
| `frozen_base_model` (Frozen Base Model) | `score` | Run degrades; fallback restores upstream prior order. |
| `lora_modules` (LoRA Modules) | `score` | Run degrades; fallback restores upstream prior order. |
| `training_loop` (Training Loop) | `score` | Run degrades; fallback restores upstream prior order. |
| `graceful_fallback` (Graceful Fallback) | `fallback` | Run degrades; ordering from the last healthy stage is kept. |
| `access_policy` (Access Policy) | `policy` | Run fails closed: no candidates survive, the run abstains with `policy_unavailable`. |
| `token_budget_governor` (Token Budget Governor) | `budget` | Run degrades; the answer stage still applies `top_k`. |
| `answer_assembly` (Answer Assembly) | `answer` | Run fails with `stage_failure:<name>`. |

These behaviours are listed in [docs/failure-modes.md](docs/failure-modes.md) and exercised in `tests/integration/test_degradation.py`.

## Project layout

```text
src/full_tuning_vs_adapters/
├── kernel/          # Result, errors, ids, clock, specification helpers
├── config/          # typed settings, TOML + env loader
├── domain/          # entities, policies, and invariants for Full Tuning vs. Adapters
├── ports/           # protocols the core needs
├── stages/          # role strategies used by this pipeline
├── components/      # concept components for Full Tuning vs. Adapters
│   ├── frozen_base_model/     # Frozen Base Model (score)
│   ├── lora_modules/     # LoRA Modules (score)
│   ├── training_loop/     # Training Loop (score)
├── application/     # orchestrator, handlers, bus, unit of work
├── resilience/      # breaker, retry, deadline, bulkhead, rate limiter
├── governance/      # policy engine, budgets, RBAC, redaction
├── observability/   # logging, tracing, metrics, audit, health
├── workflows/       # run state machine and checkpoints
├── plugins/         # stage registry and lifecycle hooks
├── adapters/        # HTTP, CLI, and outbound adapters
├── container.py     # composition root
└── stage_catalog.py # default topology for full-tuning-vs-adapters
tests/               # unit, integration, contract, property, e2e
docs/                # architecture, ADRs, components, runbooks, API
deploy/              # Kubernetes manifests and Helm chart
examples/            # sample requests and corpus for Full Tuning vs. Adapters
benchmarks/          # throughput and latency harness
```

## Testing strategy

| Layer | Location | What it proves for **Full Tuning vs. Adapters** |
|---|---|---|
| Unit | `tests/unit/` | each module in isolation with fake clocks and in-memory adapters |
| Component | `tests/unit/components/` | `test_component_frozen_base_model.py`, `test_component_lora_modules.py`, and `test_component_training_loop.py` honour their contracts |
| Contract | `tests/contract/` | adapters satisfy ports; every registered stage honours the stage contract |
| Integration | `tests/integration/` | orchestrator, HTTP, CLI, budget exhaustion, degradation, and breaker behaviour |
| Property | `tests/property/` | seeded randomized requests never violate ordering or access invariants |
| Scenario | `tests/e2e/` | data-driven scenarios in `tests/fixtures/scenarios.json` |

```bash
make test
make test-fast
make bench
```

## Extending the pipeline

Register a new stage for **Full Tuning vs. Adapters** without touching the orchestrator:

```python
from full_tuning_vs_adapters.plugins.registry import StageRegistry
from full_tuning_vs_adapters.stage_catalog import register_all
from full_tuning_vs_adapters.stages.base import Stage

class FullSignal(Stage):
    role = 'score'
    def process(self, ctx):
        # project-specific enrichment for Full Tuning vs. Adapters
        for c in ctx.candidates:
            c.score += 0.01
        ctx.candidates.sort(key=lambda c: -c.score)

registry = StageRegistry()
register_all(registry)
registry.register('full_signal', 'score', lambda s: FullSignal('full_signal', s), source="plugin")
```

Then add `'full_signal'` to `pipeline.stages`. See
[docs/guides/extending-stages.md](docs/guides/extending-stages.md) and
[examples/custom_stage_plugin.py](examples/custom_stage_plugin.py).

## Deployment

- Container image: [`Dockerfile`](Dockerfile) (non-root, health-checked) for `full_tuning_vs_adapters`.
- Local stack: [`docker-compose.yml`](docker-compose.yml).
- Kubernetes: [`deploy/k8s/`](deploy/k8s/) (Deployment, Service, HPA, PDB, NetworkPolicy, ConfigMap).
- Helm: [`deploy/helm/full-tuning-vs-adapters/`](deploy/helm/full-tuning-vs-adapters/).

```mermaid
flowchart LR
    lb[Ingress / load balancer] --> svc[Service]
    svc --> p1[full-tuning-vs-adapters pod 1]
    svc --> p2[full-tuning-vs-adapters pod 2]
    svc --> p3[full-tuning-vs-adapters pod N]
    hpa[HorizontalPodAutoscaler] -. scales .-> p1
    cm[(ConfigMap: TOML profile)] -.-> p1
    prom[(Prometheus)] -. scrapes /metrics .-> svc
    pvc[(Volume: jsonl runs + audit)] -.-> p1
```

## Design integrity

Design decisions for **Full Tuning vs. Adapters** are recorded as ADRs under [docs/adr/](docs/adr/). The executable test suite in this repository is the authoritative check of runtime behaviour.

Selected approach: **Adapter Techniques (LoRA)**.

LoRA is selected as the primary architecture because it freezes the pre-trained model weights and injects trainable low-rank decomposition matrices into the weight matrices of the transformer layers. This reduces the number of trainable parameters by up to 10,000x compared to Full Tuning, enabling training on consumer-grade hardware while maintaining performance parity in most downstream tasks.

## Limitations

- The reference scorer is lexical (BM25-style). Production deployments should register a learned relevance model behind the same `RelevanceScorer` port.
- Persistence is in-memory or JSON Lines. Use a transactional store behind `RunRepository` for multi-replica deployments of **Full Tuning vs. Adapters**.
- The event bus and tracer are in-process. Bridge them to your platform's messaging and tracing systems via the provided ports.
- Budget accounting in the reference build is token-oriented; map monetary or tool-call ceilings onto the same budget port for production limits.

## License

MIT. See [LICENSE](LICENSE).
