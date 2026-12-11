# Correlation Engine Specification

## ADDED Requirements

### Requirement: Consume normalized alert and incident references

The system SHALL accept normalized alert and relevant incident references published by Incident Management for correlation processing.

#### Scenario: New normalized alert is made available

- **GIVEN** Incident Management has validated and normalized a new alert
- **AND** the alert has been made available to Correlation Engine
- **WHEN** Correlation Engine accepts the input
- **THEN** it SHALL retain traceable references to the input alert and related incident context
- **AND** it SHALL begin correlation processing without taking ownership of alert intake or incident lifecycle operations

#### Scenario: Updated incident context is made available

- **GIVEN** Incident Management publishes updated alert or incident references
- **WHEN** Correlation Engine processes the update
- **THEN** it SHALL evaluate updated context against relevant known records
- **AND** it SHALL preserve the provenance of the updated input

### Requirement: Identify candidate relationships across alerts and incidents

The system SHALL identify candidate relationships among alerts and incidents using available evidence, which may include affected services, service dependencies, metrics, traces, logs, and temporal context.

#### Scenario: Multiple alerts may share an underlying failure pattern

- **GIVEN** multiple alerts affect services with a known dependency relationship
- **AND** relevant telemetry supports a possible shared failure pattern
- **WHEN** Correlation Engine evaluates the evidence
- **THEN** it SHALL return a candidate relationship between relevant alert or incident references
- **AND** it SHALL include supporting evidence references and rationale

#### Scenario: Time proximity is the only shared signal

- **GIVEN** two alerts occur within a similar time window
- **AND** no other meaningful relationship evidence is available
- **WHEN** Correlation Engine evaluates the alerts
- **THEN** it SHALL NOT treat time proximity alone as sufficient proof of a shared failure
- **AND** it SHALL return no candidate or an explicitly uncertain result

#### Scenario: No meaningful relationship is found

- **GIVEN** available evidence does not support a relationship
- **WHEN** correlation processing completes
- **THEN** Correlation Engine SHALL return an explicit no-candidate result for that request

### Requirement: Return explainable correlation candidates

The system SHALL return candidate relationships with traceable input references, supporting evidence references, rationale, and an indication of confidence, strength, or uncertainty.

#### Scenario: Candidate relationship is returned

- **GIVEN** Correlation Engine identifies a candidate relationship
- **WHEN** it publishes the result
- **THEN** the result SHALL include candidate alert/incident references, supporting evidence references, concise rationale, and strategy/version metadata

#### Scenario: Evidence is incomplete or conflicting

- **GIVEN** relevant evidence is missing, unavailable, or conflicting
- **WHEN** Correlation Engine evaluates the input
- **THEN** it SHALL preserve and communicate that uncertainty
- **AND** it SHALL NOT fabricate evidence or present an unsupported relationship as confirmed

### Requirement: Preserve Supervisor investigation authority

The system SHALL provide correlation candidates to Supervisor without making final root-cause, investigation, or investigation-completion decisions.

#### Scenario: Candidate relationships are provided to Supervisor

- **GIVEN** Correlation Engine has produced candidate relationships
- **WHEN** results are made available to Supervisor
- **THEN** Supervisor SHALL evaluate candidates alongside other investigation evidence
- **AND** Correlation Engine SHALL NOT declare a confirmed root cause or decide investigation completion

#### Scenario: Correlation returns no candidate

- **GIVEN** Correlation Engine returns no candidate relationship
- **WHEN** Supervisor receives the result
- **THEN** Supervisor SHALL retain authority to decide whether other evidence warrants investigation

### Requirement: Preserve Incident Management ownership

Correlation Engine SHALL NOT perform alert intake, alert normalization, alert deduplication, OneUptime incident creation/update, or incident lifecycle status management.

#### Scenario: Correlation identifies related incidents

- **GIVEN** Correlation Engine identifies candidate relationships involving existing incidents
- **WHEN** it returns candidates
- **THEN** it SHALL return references and evidence to the consuming capability
- **AND** it SHALL NOT modify incident records or OneUptime lifecycle status

### Requirement: Persist correlation results and provenance

The system SHALL persist required correlation result metadata and provenance using existing AI platform PostgreSQL, while retaining references to telemetry rather than duplicating full telemetry payloads.

#### Scenario: Correlation result is persisted

- **GIVEN** correlation processing produces a result requiring durable storage
- **WHEN** the result is persisted
- **THEN** the system SHALL store result identity, input references, candidate references, evidence references, rationale metadata, strategy/version, and timestamps
- **AND** it SHALL NOT copy full metrics, logs, or trace payloads into the correlation record

### Requirement: Process inputs idempotently and handle evidence-source failures

The system SHALL handle duplicate input delivery and unavailable evidence sources without creating uncontrolled duplicate results or fabricating evidence.

#### Scenario: Duplicate input is delivered

- **GIVEN** the same normalized alert or incident input is delivered more than once
- **WHEN** Correlation Engine processes the repeated input
- **THEN** it SHALL use stable input identity or equivalent idempotent semantics
- **AND** it SHALL avoid uncontrolled duplicate results

#### Scenario: An evidence source is temporarily unavailable

- **GIVEN** a telemetry or dependency evidence source is temporarily unavailable
- **WHEN** correlation processing attempts to retrieve evidence
- **THEN** the system SHALL record or report the unavailable evidence condition
- **AND** it SHALL NOT fabricate substitute evidence
- **AND** it SHALL expose an incomplete or recoverable result state as appropriate

### Requirement: Enforce platform security and traceability

The system SHALL access alert, incident, and observability data through approved platform interfaces and applicable Guardrails policies, and SHALL preserve correlation traceability.

#### Scenario: Correlation accesses protected evidence

- **GIVEN** correlation processing requires protected alert, incident, or observability data
- **WHEN** Correlation Engine requests access
- **THEN** it SHALL use approved integration interfaces and applicable authorization controls
- **AND** it SHALL NOT bypass Guardrails or Tool Integration

#### Scenario: Correlation result is reviewed

- **GIVEN** a correlation result is retrieved for investigation or evaluation
- **WHEN** the result is inspected
- **THEN** its input references, evidence provenance, and strategy/version SHALL be traceable
