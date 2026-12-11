# Tasks: Evaluation Engine

## 1. Contracts and foundation

- [ ] 1.1 Define Evaluation input contracts for offline and online runs.
- [ ] 1.2 Define run identity, lifecycle/status, and idempotency behavior.
- [ ] 1.3 Define dataset/scenario, model/provider, agent, prompt, and software version metadata.
- [ ] 1.4 Define metric, dimension, overall score, quality-gate, and regression result contracts.
- [ ] 1.5 Confirm integration boundaries with Supervisor, Workflow Coordinator, Tool Integration, MCP Registry, PostgreSQL, Grafana, and CI/CD.

## 2. Golden Evaluation Dataset

- [ ] 2.1 Define scenario schema and required evidence/expected-result fields.
- [ ] 2.2 Implement dataset versioning and immutable released versions.
- [ ] 2.3 Build initial scenarios from enriched logistics microservices unit-test cases.
- [ ] 2.4 Add controlled failure scenarios.
- [ ] 2.5 Cover all six approved scenario categories.
- [ ] 2.6 Define use of historical, synthetic, and expert-authored scenarios.
- [ ] 2.7 Validate dataset completeness and evidence references.

## 3. Evaluation Orchestrator

- [ ] 3.1 Implement deterministic Python orchestration for evaluation jobs.
- [ ] 3.2 Support offline and online modes.
- [ ] 3.3 Dispatch deterministic and LLM-based evaluation work.
- [ ] 3.4 Track status and recover failed/interrupted jobs.
- [ ] 3.5 Ensure full evaluation does not delay investigation completion.
- [ ] 3.6 Add bounded retry and duplicate-run protection.

## 4. Deterministic Evaluator

- [ ] 4.1 Implement objective tool execution and outcome assertions.
- [ ] 4.2 Validate tool authorization against approved permissions.
- [ ] 4.3 Validate parameters and relevant data quality.
- [ ] 4.4 Validate evidence references and expected scenario assertions.
- [ ] 4.5 Implement critical-failure detection and structured reasons.
- [ ] 4.6 Add unit and integration tests.

## 5. Model Provider Router and LLM-as-Judge

- [ ] 5.1 Define provider-neutral model invocation contract.
- [ ] 5.2 Implement configurable provider/model selection.
- [ ] 5.3 Add initial Ollama integration.
- [ ] 5.4 Add hosted API-compatible provider integration.
- [ ] 5.5 Capture provider/model, token usage, latency, and cost where available.
- [ ] 5.6 Define structured LLM Judge input/output contracts.
- [ ] 5.7 Implement qualitative assessment for the seven Agent Reasoning metrics.
- [ ] 5.8 Require evidence-grounded conclusions and explicit unknown/inconclusive handling.
- [ ] 5.9 Test provider failures, routing policy, and model output validation.

## 6. Scoring Engine and Quality Gate

- [ ] 6.1 Define scoring scales and aggregation rules for all 20 metrics.
- [ ] 6.2 Implement three dimension scores.
- [ ] 6.3 Implement configurable weights and overall 0–100 score.
- [ ] 6.4 Implement initial 80/100 testing threshold.
- [ ] 6.5 Implement initial 85/100 production target.
- [ ] 6.6 Implement critical-failure overrides.
- [ ] 6.7 Compare baselines at metric, dimension, and overall levels.
- [ ] 6.8 Implement significant-regression policy and release-gate output.
- [ ] 6.9 Calibrate thresholds and weights against Golden Dataset results.

## 7. Persistence and reporting

- [ ] 7.1 Add Evaluation-owned tables to existing PostgreSQL.
- [ ] 7.2 Persist immutable runs and version metadata.
- [ ] 7.3 Persist scores, gate decisions, reasons, and evidence references.
- [ ] 7.4 Persist rationale and provider/token/cost/latency metadata.
- [ ] 7.5 Implement historical and baseline comparison queries.
- [ ] 7.6 Publish evaluation metrics for Grafana.
- [ ] 7.7 Build Grafana views for quality, regressions, evaluator reliability, latency, throughput, and cost.

## 8. Human review and evaluator reliability

- [ ] 8.1 Define selection policy for human-reviewed cases.
- [ ] 8.2 Define review record contract without requiring a dedicated V1 UI.
- [ ] 8.3 Persist human assessments linked to evaluation runs.
- [ ] 8.4 Calculate Judge false-positive and false-negative rates against human-reviewed cases.
- [ ] 8.5 Report evaluator reliability trends.

## 9. Integration and release validation

- [ ] 9.1 Integrate online evaluation with completed investigation outputs.
- [ ] 9.2 Integrate offline evaluation with CI/CD release workflows.
- [ ] 9.3 Verify investigation completion is not blocked by asynchronous evaluation.
- [ ] 9.4 Verify failed jobs are recoverable without losing captured inputs.
- [ ] 9.5 Verify immutable history and reproducibility using pinned versions.
- [ ] 9.6 Verify Grafana reporting and operational visibility for failed/stuck jobs.
- [ ] 9.7 Run end-to-end evaluation against Golden Dataset and document baseline results.

## 10. V2

- [ ] 10.1 Define synchronous critical safety-check contract for remediation actions.
- [ ] 10.2 Implement synchronous checks before remediation execution.
- [ ] 10.3 Verify full asynchronous evaluation remains separate from synchronous safety checks.
