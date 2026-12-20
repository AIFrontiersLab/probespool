# Multi-Task Fine-Tuning

Balancing Enterprise Tasks with Multi-Task Fine-Tuning

[![CI](https://img.shields.io/badge/ci-pytest-blue)](.github/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Dependencies](https://img.shields.io/badge/runtime%20deps-zero-brightgreen)
![Architecture](https://img.shields.io/badge/architecture-hexagonal-purple)

This repository implements **Multi-Task Fine-Tuning** as **Hexagonal pipeline with pluggable stages**. The concept path centres on **Shared Encoder** and **Task-Specific Heads**. In this design, scoring and ordering stay behind swappable ports, and answers are assembled only from surviving evidence. The runtime uses only the Python standard library, so every behaviour in this README can be run and tested on a laptop in seconds.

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

Balance competing enterprise tasks.

Multi-task fine-tuning using a shared encoder with task-specific heads offers a balanced approach to handling multiple enterprise tasks efficiently. It optimizes resource use while maintaining task performance, though care must be taken to manage task interference through balanced batching and loss weighting.

Most write-ups of Hexagonal pipeline with pluggable stages stop at a box diagram. This repository goes further: every box is a module, every arrow is a port, and every failure mode named in the design has a test that injects it.

## Architecture at a glance

**Multi-Task Fine-Tuning** follows **Hexagonal pipeline with pluggable stages**.

Concept components and how they collaborate:

- **Shared Encoder** (`score`): A transformer-based encoder that processes input data to extract general features applicable to all tasks.

- **Task-Specific Heads** (`answer`): Separate linear layers or small neural networks for each task, taking the shared encoder's output to produce task-specific predictions.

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
    s3 --> s4["Shared Encoder<br/><i>score</i>"]
    s4 --> s5["Graceful Fallback<br/><i>fallback</i>"]
    s5 --> s6["Access Policy<br/><i>policy</i>"]
    s6 --> s7["Token Budget Governor<br/><i>budget</i>"]
    s7 --> s8["Audit Recorder<br/><i>audit</i>"]
    s8 --> s9["Task-Specific Heads<br/><i>answer</i>"]
    s9 --> out([Outcome: answer or abstain])
    orch -.-> obs[(Metrics / traces / audit)]
    orch -.-> store[(Run repository)]
```

### Data flow

1. Shared Encoder (score): A transformer-based encoder that processes input data to extract general features applicable to all tasks.
2. Task-Specific Heads (answer): Separate linear layers or small neural networks for each task, taking the shared encoder's output to produce task-specific predictions.

## Pipeline stages

For **Multi-Task Fine-Tuning**, the default stage order is `intake`, `corpus_retrieval`, `signal_enricher`, `ranking_cache`, `shared_encoder`, `graceful_fallback`, `access_policy`, `token_budget_governor`, `audit_recorder`, and `task_specific_heads`. Stages are ordered by role so ingest comes first, policy and budget gates sit before release, and answer assembly is last. Override the topology with `pipeline.stages` in any profile or `MULTI_TASK_FINE_TUNING_PIPELINE__STAGES`.

| # | Stage | Role | Critical | Source |
|---|---|---|---|---|
| 1 | `intake` (Intake) | `ingest` | yes | built-in |
| 2 | `corpus_retrieval` (Corpus Retrieval) | `retrieve` | no | built-in |
| 3 | `signal_enricher` (Signal Enricher) | `enrich` | no | [component](docs/components/signal_enricher.md) |
| 4 | `ranking_cache` (Ranking Cache) | `cache` | no | [component](docs/components/ranking_cache.md) |
| 5 | `shared_encoder` (Shared Encoder) | `score` | no | [component](docs/components/shared_encoder.md) |
| 6 | `graceful_fallback` (Graceful Fallback) | `fallback` | no | built-in |
| 7 | `access_policy` (Access Policy) | `policy` | yes | built-in |
| 8 | `token_budget_governor` (Token Budget Governor) | `budget` | no | [component](docs/components/token_budget_governor.md) |
| 9 | `audit_recorder` (Audit Recorder) | `audit` | no | [component](docs/components/audit_recorder.md) |
| 10 | `task_specific_heads` (Task-Specific Heads) | `answer` | yes | [component](docs/components/task_specific_heads.md) |

## Components

| Component | Role | Responsibility |
|---|---|---|
| [Shared Encoder](docs/components/shared_encoder.md) | `score` | A transformer-based encoder that processes input data to extract general features applicable to all tasks. |
| [Task-Specific Heads](docs/components/task_specific_heads.md) | `answer` | Separate linear layers or small neural networks for each task, taking the shared encoder's output to produce task-specific predictions. |
| [Signal Enricher](docs/components/signal_enricher.md) | `enrich` | Annotates candidates with token counts and query overlap, and collapses duplicate passages. |
| [Ranking Cache](docs/components/ranking_cache.md) | `cache` | Short-circuits repeated identical requests with a TTL-bounded ranking cache keyed by principal. |
| [Token Budget Governor](docs/components/token_budget_governor.md) | `budget` | Enforces per-request and global token ceilings before evidence reaches the answer stage. |
| [Audit Recorder](docs/components/audit_recorder.md) | `audit` | Writes a hash-chainable audit record for every run, including denials and degradations. |

Concept modules for **Multi-Task Fine-Tuning** live under `src/multi_task_fine_tuning/components/` (`shared_encoder/` and `task_specific_heads/`). Each folder owns its config, port, service, validators, models, metrics, errors, and registry adapter.

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
make test
python -m multi_task_fine_tuning describe
python -m multi_task_fine_tuning run examples/requests/governed_query.json
python -m multi_task_fine_tuning serve --port 8080
```

Library use for **Multi-Task Fine-Tuning**:

```python
from multi_task_fine_tuning import build_container
from multi_task_fine_tuning.application.commands import RunPipeline

container = build_container()
outcome = container.bus.handle(RunPipeline(request={
    "query": 'How does Multi-Task Fine-Tuning address: Balance competing enterprise tasks?',
    "principal": {"subject": "alice", "roles": ["reader"], "groups": ["eng"]},
    "candidates": [{"doc_id": "a", "text": 'Balance competing enterprise tasks.', "score": 0.8}],
}))
print(outcome["status"], outcome.get("answer"))
```

## HTTP API

| Method | Path | Purpose |
|---|---|---|
| GET | `/healthz` | Liveness for **Multi-Task Fine-Tuning** |
| GET | `/readyz` | Readiness (stages loaded, breakers closed, hooks healthy) |
| GET | `/metrics` | Prometheus exposition for this service |
| GET | `/v1/pipeline` | Stage topology for `multi_task_fine_tuning` |
| POST | `/v1/runs` | Execute a run of this pipeline |
| GET | `/v1/runs` | Recent run summaries |
| GET | `/v1/runs/{run_id}` | Full run record including checkpoints |

A run returns HTTP `200` when completed or abstained. Errors share one envelope: `{"error": {"code", "message", "details"}, "request_id"}`. Full reference: [docs/api/http.md](docs/api/http.md) and [docs/api/openapi.yaml](docs/api/openapi.yaml).

## Configuration

Configuration for **Multi-Task Fine-Tuning** follows precedence: code defaults < TOML profile (`--config` or `MULTI_TASK_FINE_TUNING_CONFIG`) < environment (`MULTI_TASK_FINE_TUNING_<SECTION>__<KEY>`). Unknown keys are rejected at startup.

Knobs that matter most for this design: `MULTI_TASK_FINE_TUNING_PIPELINE__TOP_K`, `MULTI_TASK_FINE_TUNING_CACHE__ENABLED`, `MULTI_TASK_FINE_TUNING_BUDGET__DEFAULT_TOKENS`, and `MULTI_TASK_FINE_TUNING_GOVERNANCE__REDACT_PII`.

```bash
MULTI_TASK_FINE_TUNING_PIPELINE__TOP_K=5 MULTI_TASK_FINE_TUNING_CACHE__ENABLED=false python -m multi_task_fine_tuning config
```

Profiles: [`config/default.toml`](config/default.toml), `development.toml`, `production.toml`, `test.toml`. Reference: [docs/api/configuration.md](docs/api/configuration.md).

## Governance model

Governance for **Multi-Task Fine-Tuning** is enforced by the stages in this pipeline (`audit`, `budget`, and `policy`).

- **Operation authorization:** callers need `run:create` before they can drive **Multi-Task Fine-Tuning**.
- **Fail-closed access policy:** tenant, clearance, and ACL checks deny by default; if the policy stage fails, no candidate survives.
- **PII redaction:** e-mail, phone, SSN, and card numbers are redacted before text reaches answer assembly in **Multi-Task Fine-Tuning**.
- **Budgets:** per-request token budgets are bounded by a hard ceiling before evidence is released.
- **Audit trail:** every run appends a redacted record with a verifiable hash chain.
- **Evidence-backed release:** answer assembly abstains when surviving evidence is insufficient for **Multi-Task Fine-Tuning**.

Details: [docs/architecture/governance.md](docs/architecture/governance.md), [docs/architecture/security.md](docs/architecture/security.md).

## Resilience model

**Multi-Task Fine-Tuning** treats `intake`, `access_policy`, and `task_specific_heads` as critical (failure stops or fails closed). Non-critical stages such as `corpus_retrieval`, `signal_enricher`, `ranking_cache`, `shared_encoder`, and `graceful_fallback` degrade and continue when possible.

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

Observability is first-class for **Multi-Task Fine-Tuning**:

- Structured JSON logs with run and request ids.
- In-process tracing with nested spans (`run` → `stage:<name>`).
- Prometheus metrics: `pipeline_runs_total`, `stage_executions_total`, `stage_duration_ms`, plus `component_shared_encoder_runs_total` and `component_task_specific_heads_runs_total`.
- Per-stage checkpoints stored with every run record.
- Domain events on an internal bus (`run.started`, `run.completed`, `run.abstained`, `run.failed`, `stage.degraded`, and `candidate.denied`).

## Design trade-offs

See [docs/trade-offs.md](docs/trade-offs.md).

The structural decisions are recorded as ADRs in [docs/adr/](docs/adr/).

## Failure modes


Per-stage behaviour in this repository:
| Stage | Role | On failure |
|---|---|---|
| `intake` (Intake) | `ingest` | Run fails; the request never reaches retrieval. |
| `corpus_retrieval` (Corpus Retrieval) | `retrieve` | Run degrades; supplied candidates (if any) continue. |
| `signal_enricher` (Signal Enricher) | `enrich` | Run degrades; candidates continue without annotations. |
| `ranking_cache` (Ranking Cache) | `cache` | Run degrades; the request is treated as a cache miss. |
| `shared_encoder` (Shared Encoder) | `score` | Run degrades; fallback restores upstream prior order. |
| `graceful_fallback` (Graceful Fallback) | `fallback` | Run degrades; ordering from the last healthy stage is kept. |
| `access_policy` (Access Policy) | `policy` | Run fails closed: no candidates survive, the run abstains with `policy_unavailable`. |
| `token_budget_governor` (Token Budget Governor) | `budget` | Run degrades; the answer stage still applies `top_k`. |
| `audit_recorder` (Audit Recorder) | `audit` | Run degrades; the answer is still returned and the gap is visible in metrics. |
| `task_specific_heads` (Task-Specific Heads) | `answer` | Run fails with `stage_failure:<name>`. |

These behaviours are listed in [docs/failure-modes.md](docs/failure-modes.md) and exercised in `tests/integration/test_degradation.py`.

## Project layout

```text
src/multi_task_fine_tuning/
├── kernel/          # Result, errors, ids, clock, specification helpers
├── config/          # typed settings, TOML + env loader
├── domain/          # entities, policies, and invariants for Multi-Task Fine-Tuning
├── ports/           # protocols the core needs
├── stages/          # role strategies used by this pipeline
├── components/      # concept components for Multi-Task Fine-Tuning
│   ├── shared_encoder/     # Shared Encoder (score)
│   ├── task_specific_heads/     # Task-Specific Heads (answer)
├── application/     # orchestrator, handlers, bus, unit of work
├── resilience/      # breaker, retry, deadline, bulkhead, rate limiter
├── governance/      # policy engine, budgets, RBAC, redaction
├── observability/   # logging, tracing, metrics, audit, health
├── workflows/       # run state machine and checkpoints
├── plugins/         # stage registry and lifecycle hooks
├── adapters/        # HTTP, CLI, and outbound adapters
├── container.py     # composition root
└── stage_catalog.py # default topology for multi-task-fine-tuning
tests/               # unit, integration, contract, property, e2e
docs/                # architecture, ADRs, components, runbooks, API
deploy/              # Kubernetes manifests and Helm chart
examples/            # sample requests and corpus for Multi-Task Fine-Tuning
benchmarks/          # throughput and latency harness
```

## Testing strategy

| Layer | Location | What it proves for **Multi-Task Fine-Tuning** |
|---|---|---|
| Unit | `tests/unit/` | each module in isolation with fake clocks and in-memory adapters |
| Component | `tests/unit/components/` | `test_component_shared_encoder.py` and `test_component_task_specific_heads.py` honour their contracts |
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

Register a new stage for **Multi-Task Fine-Tuning** without touching the orchestrator:

```python
from multi_task_fine_tuning.plugins.registry import StageRegistry
from multi_task_fine_tuning.stage_catalog import register_all
from multi_task_fine_tuning.stages.base import Stage

class MultiSignal(Stage):
    role = 'score'
    def process(self, ctx):
        # project-specific enrichment for Multi-Task Fine-Tuning
        for c in ctx.candidates:
            c.score += 0.01
        ctx.candidates.sort(key=lambda c: -c.score)

registry = StageRegistry()
register_all(registry)
registry.register('multi_signal', 'score', lambda s: MultiSignal('multi_signal', s), source="plugin")
```

Then add `'multi_signal'` to `pipeline.stages`. See
[docs/guides/extending-stages.md](docs/guides/extending-stages.md) and
[examples/custom_stage_plugin.py](examples/custom_stage_plugin.py).

## Deployment

- Container image: [`Dockerfile`](Dockerfile) (non-root, health-checked) for `multi_task_fine_tuning`.
- Local stack: [`docker-compose.yml`](docker-compose.yml).
- Kubernetes: [`deploy/k8s/`](deploy/k8s/) (Deployment, Service, HPA, PDB, NetworkPolicy, ConfigMap).
- Helm: [`deploy/helm/multi-task-fine-tuning/`](deploy/helm/multi-task-fine-tuning/).

```mermaid
flowchart LR
    lb[Ingress / load balancer] --> svc[Service]
    svc --> p1[multi-task-fine-tuning pod 1]
    svc --> p2[multi-task-fine-tuning pod 2]
    svc --> p3[multi-task-fine-tuning pod N]
    hpa[HorizontalPodAutoscaler] -. scales .-> p1
    cm[(ConfigMap: TOML profile)] -.-> p1
    prom[(Prometheus)] -. scrapes /metrics .-> svc
    pvc[(Volume: jsonl runs + audit)] -.-> p1
```

## Design integrity

Design decisions for **Multi-Task Fine-Tuning** are recorded as ADRs under [docs/adr/](docs/adr/). The executable test suite in this repository is the authoritative check of runtime behaviour.

## Limitations

- The reference scorer is lexical (BM25-style). Production deployments should register a learned relevance model behind the same `RelevanceScorer` port.
- Persistence is in-memory or JSON Lines. Use a transactional store behind `RunRepository` for multi-replica deployments of **Multi-Task Fine-Tuning**.
- The event bus and tracer are in-process. Bridge them to your platform's messaging and tracing systems via the provided ports.
- Budget accounting in the reference build is token-oriented; map monetary or tool-call ceilings onto the same budget port for production limits.

## License

MIT. See [LICENSE](LICENSE).
