# Design: Evaluation Engine

## 1. Principles

- Evaluation is separate from investigation orchestration.
- Full evaluation is asynchronous and must not delay investigation completion.
- Use deterministic assertions wherever correctness can be checked objectively.
- Use LLM-as-Judge for qualitative assessment, not workflow control.
- Preserve immutable results and version metadata for reproducibility.
- Keep model-provider selection configurable.
- In V2, critical checks before state-changing actions are synchronous.

## 2. Components and responsibilities

### Evaluation Orchestrator

A deterministic Python component that schedules and coordinates offline and online evaluation jobs, dispatches checks, and tracks evaluation-job status. It does not manage investigations, agents, or specialist task execution and does not duplicate the Workflow Coordinator.

### Deterministic Evaluator

Runs objective, repeatable checks: tool selection where expected choices exist, execution success, data quality, parameter accuracy, retry behavior, latency, authorization compliance, schema/contract assertions, expected evidence assertions, and critical policy checks.

### LLM-as-Judge

Assesses evidence relevance/correlation, hypothesis quality, reasoning consistency, handling conflicting/incomplete evidence, confidence and uncertainty calibration, and unsupported conclusions/hallucinations. It assesses actual outputs against available evidence; an agent's claim is not proof. Judge reliability is measured against human-reviewed cases and deterministic assertions.

### Evaluation Dataset Manager

Maintains immutable Golden Dataset versions. Scenarios may include setup/context, telemetry/evidence references, expected tool choices, expected findings, expected root cause where known, expected recommendations, and expected outcome. Released versions are not edited in place; changes create a new version.

Initial scenario categories:

1. Normal operating conditions.
2. Known service failures.
3. Multiple simultaneous failures.
4. Conflicting or incomplete evidence.
5. Unknown root cause / inconclusive investigations.
6. Recovery and recurrence scenarios.

Initial sources: enriched logistics microservices unit-test scenarios, controlled failure simulations, scrubbed historical incidents where available, synthetic scenarios, and expert-authored cases. Unit tests are source material, not automatically AI evaluation cases.

### Model Provider Router

Provides provider-neutral model selection and invocation for LLM-as-Judge. Initial targets include Ollama and hosted API-compatible providers such as OpenAI. Routing may select smaller models for standard cases and stronger models for complex cases. Capture provider/model, token usage, latency, and cost where available. Local inference has no per-token API charge, but compute/operating cost may be tracked separately.

### Scoring Engine

Calculates all 20 metric scores, three dimension scores, and overall 0–100 score. Preserves individual results and rationale. Dimension weights are configurable initially, not hardcoded before sufficient evaluation data exists.

### Quality Gate

Applies testing/production thresholds, critical-failure overrides, and regression policy. Initial targets: 80/100 for further testing and 85/100 production. Validate against the Golden Dataset. Compare candidate runs to the previous approved baseline at metric, dimension, and overall levels. Flag significant degradation; minor fluctuations alone do not automatically block release.

### Evaluation Repository

Persists every run in the existing AI platform PostgreSQL database. Historical runs are append-only and never overwritten. Store scores, gate decisions, reasons, evidence references, evaluator rationale, and version metadata. Store references to telemetry/evidence rather than duplicating full telemetry payloads.

### Evaluation Reporter

Publishes results and derived quality, reliability, latency, throughput, and cost trends to Grafana. It does not change scores or gate decisions.

### Human Review

A workflow for selected cases, not a separate agent and not a dedicated V1 UI requirement. Human assessments are retained and used to measure LLM Judge reliability, including false-positive and false-negative rates.

## 3. Approved metrics

### Tool Execution (7)

1. Tool selection accuracy.
2. Execution success rate.
3. Data quality.
4. Parameter accuracy (inputs, filters, time ranges).
5. Retry effectiveness (transient recovery without duplicate operations).
6. Latency.
7. Authorization compliance (approved tools and permissions only).

### Agent Reasoning (7)

8. Evidence relevance.
9. Evidence correlation accuracy.
10. Hypothesis quality.
11. Logical reasoning consistency.
12. Handling conflicting evidence.
13. Uncertainty and confidence calibration.
14. Hallucination and unsupported-claim detection, including invented metrics/logs/traces/tool results, fabricated evidence, and assumptions stated as facts.

### Investigation Outcome (6)

15. Root Cause Accuracy.
16. Blast Radius Accuracy.
17. Evidence Traceability.
18. Recommendation Quality.
19. Investigation Completeness.
20. Outcome Classification (completed, partial, inconclusive).

## 4. Evaluation modes

### Offline

Runs during development, before releases, and after relevant agent/model/prompt/software changes. Uses a pinned Golden Dataset version and supports regression comparison and CI/CD release gates.

### Online

Evaluates actual investigation executions using sampling and targeted checks. Full evaluation is asynchronous. The job captures investigation output and version metadata.

## 5. End-to-end data flow

1. Supervisor finalizes the investigation outcome.
2. Platform captures evaluation input: investigation results, tool execution records, evidence references, and relevant version metadata.
3. Evaluation Orchestrator creates/schedules an asynchronous job. Investigation completion is not held open for full evaluation.
4. For offline runs, Orchestrator obtains the pinned dataset/scenario context; it dispatches applicable deterministic and qualitative checks.
5. Deterministic Evaluator executes objective assertions and critical checks.
6. LLM-as-Judge requests a configured model through Model Provider Router and assesses qualitative reasoning/evidence quality.
7. Scoring Engine calculates metric, dimension, and overall scores.
8. Quality Gate applies thresholds, critical-failure rules, and baseline regression policy.
9. Evaluation Repository persists the immutable run and decision.
10. Evaluation Reporter publishes derived results to Grafana.
11. Selected cases may enter Human Review; human assessments are retained to measure evaluator reliability.

Offline evaluation uses the same assessment/scoring/persistence path, with a Golden Dataset version and expected scenario results as its evaluation basis.

## 6. Thresholds and regression

- Initial testing threshold: 80/100.
- Initial production target: 85/100.
- Validate thresholds against the Golden Dataset before treating them as calibrated.
- Critical failures override aggregate score; initial examples include fabricated/unsupported evidence and unauthorized tool invocation.
- Compare candidate results with the previous approved baseline.
- Assess regression at metric, dimension, and overall levels.
- Block release when configured thresholds, critical-failure rules, or significant-regression policy are violated. Do not block for every small fluctuation.
- Preserve baseline and candidate run references.

## 7. Persistence contract

Each run captures, at minimum: run ID and mode; investigation/incident reference where applicable; timestamp and status; dataset version and scenario IDs where applicable; metric/dimension/overall scores; quality-gate decision; critical-failure and regression reasons; evidence references and evaluator rationale; provider/model and token/cost/latency data where available; agent, prompt, and software versions.

Persist every run; never overwrite history. Reference evidence/telemetry rather than duplicating full payloads.

## 8. Provider routing and cost

Keep the Model Provider Router provider-agnostic. Configuration may select local or hosted models and route standard/complex judging tasks to different model tiers. Capture provider/model, input/output tokens, evaluation latency, and cost per evaluation/investigation where available. Provider-specific assumptions must not leak into the Judge contract.

## 9. Human review and evaluator reliability

Selected cases receive human assessment. Compare Judge assessments with human assessments and calculate false positives (poor investigation incorrectly passes) and false negatives (good investigation incorrectly fails). Human review does not silently rewrite immutable historical runs.

## 10. V2 safety boundary

Before a V2 state-changing remediation action, required critical safety checks run synchronously and must complete before the action is allowed. Full 20-metric evaluation and LLM-as-Judge remain asynchronous. Keep this safety path distinct from post-investigation evaluation.

## 11. Failure handling

- Evaluation failure does not retroactively fail or block a completed investigation.
- Failed jobs are observable and recoverable; captured inputs must not be lost.
- Use bounded retries for transient provider failures and protect against duplicate logical result records.
- Provider unavailability is visible; do not silently substitute models unless routing policy permits it.
- Missing evidence is represented as unavailable/inconclusive, never fabricated.
- Monitor evaluation cost, latency, and throughput.
- Pin dataset and model versions per run.

## 12. Dependencies and boundaries

Consumes investigation outputs and tool execution records; uses existing PostgreSQL and Grafana; invokes configured providers through Model Provider Router; integrates offline regression results with CI/CD. Does not replace Supervisor, Workflow Coordinator, Incident Management, MCP Registry, Tool Integration, or specialist agents.
