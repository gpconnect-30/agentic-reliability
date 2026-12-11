# Specification: Evaluation Engine

## ADDED Requirements

### Requirement: Asynchronous evaluation of completed investigations

The system SHALL accept an evaluation input for a completed investigation and create an asynchronous evaluation job.
The system SHALL allow the investigation to complete without waiting for full evaluation.
The system SHALL retain the captured evaluation input so that a failed or interrupted evaluation can be recovered.
The system SHALL support online evaluation using configurable sampling and targeted selection.

#### Scenario: Investigation completes

- **WHEN** the Supervisor finalizes an investigation outcome
- **THEN** the platform makes the investigation result, tool execution records, evidence references, and relevant version metadata available for evaluation
- **AND** the Evaluation Orchestrator schedules evaluation asynchronously
- **AND** investigation completion is not delayed by full evaluation.

#### Scenario: Evaluation job fails

- **WHEN** an evaluation job fails after its input has been captured
- **THEN** the failure is recorded and observable
- **AND** the job can be retried or recovered without losing the captured input
- **AND** the completed investigation remains completed.

### Requirement: Offline evaluation and regression testing

The system SHALL support offline evaluation against a pinned Golden Evaluation Dataset version.
The system SHALL make offline evaluation results available to CI/CD release workflows.
The system SHALL capture dataset, scenario, model/provider, agent, prompt, and software version metadata needed for meaningful comparisons.

#### Scenario: Evaluate a candidate release

- **WHEN** an offline evaluation is run for a candidate release
- **THEN** the run uses an identified Golden Dataset version
- **AND** the resulting scores and quality-gate decision can be compared with the previous approved baseline.

### Requirement: Immutable versioned Golden Evaluation Dataset

The system SHALL maintain uniquely identified Golden Dataset versions.
The system SHALL treat released dataset versions as immutable.
The system SHALL create a new version when scenarios or expected results change.
The system SHALL support scenarios for normal operation, known failures, simultaneous failures, conflicting/incomplete evidence, unknown or inconclusive root causes, and recovery/recurrence.

#### Scenario: Update a released scenario

- **WHEN** an existing released scenario needs to change
- **THEN** the existing released version remains unchanged
- **AND** the change is represented in a new dataset version.

### Requirement: Deterministic evaluation

The system SHALL perform objective, repeatable checks for applicable tool execution, data quality, parameter accuracy, retry effectiveness, latency, authorization compliance, and expected scenario assertions.
The system SHALL record assertion outcomes and supporting references.
The system SHALL identify configured critical violations, including unauthorized tool invocation and fabricated or unsupported evidence.

#### Scenario: Unauthorized tool invocation

- **WHEN** an investigation record shows invocation of a tool outside the approved authorization boundary
- **THEN** the Deterministic Evaluator records a critical failure
- **AND** the Quality Gate fails the evaluation regardless of aggregate score.

### Requirement: LLM-as-Judge evaluation

The system SHALL use LLM-as-Judge for qualitative assessment of evidence relevance and correlation, hypothesis quality, reasoning consistency, conflicting/incomplete evidence handling, uncertainty calibration, and unsupported claims.
The system SHALL provide the Judge with the actual investigation output and available evidence references.
The system SHALL not treat an agent assertion as proof without supporting evidence.
The system SHALL record the provider and model used and the Judge's structured assessment.
The system SHALL measure Judge reliability against human-reviewed cases.

#### Scenario: Evidence is unavailable

- **WHEN** a conclusion cannot be supported by available evidence
- **THEN** the Judge records the limitation or an inconclusive assessment
- **AND** does not invent evidence to fill the gap.

### Requirement: Provider-agnostic model routing

The system SHALL invoke Judge models through a provider-neutral Model Provider Router.
The system SHALL support configurable provider and model selection, including local Ollama and hosted API-compatible providers.
The system SHALL permit routing policy to select models according to evaluation task or complexity.
The system SHALL record provider/model identity, token usage, latency, and cost where available.
The system SHALL make provider substitution explicit through configuration or routing policy rather than silently changing models.

#### Scenario: Change the configured Judge provider

- **WHEN** an operator changes the configured provider/model
- **THEN** subsequent eligible evaluation jobs use the new configuration
- **AND** prior evaluation records retain the provider/model identity used at the time.

### Requirement: Evaluation scoring

The system SHALL calculate all 20 approved metrics, the three dimension scores, and an overall quality score from 0 to 100.
The system SHALL preserve metric-level results and rationale.
The system SHALL support configurable dimension weights.
The system SHALL not require fixed dimension weights before calibration data is available.

#### Scenario: Produce an evaluation score

- **WHEN** the applicable deterministic and qualitative assessments are available
- **THEN** the Scoring Engine calculates the 20 metric scores, three dimension scores, and overall score
- **AND** preserves the component scores for inspection.

### Requirement: Quality gates and regression policy

The system SHALL support an initial testing threshold of 80/100 and production target of 85/100, configurable and subject to calibration against the Golden Dataset.
The system SHALL fail the quality gate when a configured critical violation occurs, regardless of aggregate score.
The system SHALL compare candidate evaluation results with the previous approved baseline at metric, dimension, and overall levels.
The system SHALL distinguish significant regression from ordinary score fluctuation.
The system SHALL expose a clear pass/fail decision and reasons to release workflows.

#### Scenario: Critical failure overrides score

- **WHEN** an evaluation has an overall score above the configured threshold but contains a critical violation
- **THEN** the Quality Gate returns FAIL
- **AND** includes the critical-failure reason.

#### Scenario: Minor score fluctuation

- **WHEN** a candidate score changes slightly without breaching thresholds or significant-regression policy
- **THEN** the Quality Gate does not block release solely because of that fluctuation.

### Requirement: Immutable evaluation history

The system SHALL persist every evaluation run in the existing AI platform PostgreSQL database.
The system SHALL not overwrite historical evaluation results.
The system SHALL persist run identity, mode, timestamp/status, applicable investigation/incident references, dataset/scenario versions, all scores, quality-gate decisions, critical/regression reasons, evidence references, evaluator rationale, and relevant model/agent/prompt/software version metadata.
The system SHALL store references to telemetry/evidence rather than duplicate complete telemetry payloads.

#### Scenario: Re-evaluate an investigation

- **WHEN** the same investigation is evaluated again with a different dataset, model, or agent version
- **THEN** the new evaluation is stored as a separate run
- **AND** the earlier run remains unchanged.

### Requirement: Evaluation reporting

The system SHALL publish evaluation results and derived metrics for Grafana reporting.
Reporting SHALL include quality scores and trends, metric/dimension-level degradation, evaluator reliability, false-positive and false-negative rates, evaluation latency, throughput, token consumption, and cost where available.
The Reporter SHALL NOT alter evaluation scores or quality-gate decisions.

#### Scenario: Publish evaluation results

- **WHEN** an evaluation result is persisted
- **THEN** its reporting data becomes available to Grafana
- **AND** the persisted result remains the source of truth.

### Requirement: Human review and evaluator reliability

The system SHALL support selecting evaluation cases for human review without requiring a dedicated V1 review UI.
The system SHALL retain human assessments linked to the corresponding evaluation runs.
The system SHALL calculate or support calculation of Judge false-positive and false-negative rates against human-reviewed cases.

#### Scenario: Human review disagrees with Judge

- **WHEN** a human reviewer assesses a case differently from the LLM Judge
- **THEN** the human assessment is retained alongside the Judge result
- **AND** the disagreement contributes to evaluator-reliability measurement
- **AND** the historical Judge result is not overwritten.

### Requirement: Synchronous safety checks for V2 remediation

For V2 state-changing remediation actions, the system SHALL execute required critical safety checks synchronously before allowing the action.
The system SHALL keep full investigation evaluation, including LLM-as-Judge assessment, asynchronous and separate from this pre-action safety path.

#### Scenario: Remediation requested

- **WHEN** a V2 state-changing remediation action is requested
- **THEN** required critical safety checks complete before the action is allowed
- **AND** the full asynchronous evaluation workflow is not substituted for these checks.
