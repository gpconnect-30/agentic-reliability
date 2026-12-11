# Design: Correlation Engine

## Context

Multiple alerts or incidents may represent symptoms of a shared underlying problem. Temporal proximity or a shared service name alone is insufficient to establish a relationship. Correlation is separated from Incident Management so its algorithms and evidence sources can evolve independently.

## Goals

- Identify candidate relationships among normalized alerts and incidents.
- Use service dependency and observability evidence where available.
- Return explainable, traceable candidates rather than root-cause conclusions.
- Preserve uncertainty and conflicting evidence.
- Reuse existing platform persistence and observability infrastructure.

## Non-Goals

- Alert intake, normalization, deduplication, or OneUptime operations.
- Final root-cause or investigation decisions.
- Specialist task dispatch, workflow state, or remediation.
- Replacing Prometheus, Jaeger, centralized logging, or logistics data stores.

## Capability Boundaries

| Capability / system   | Responsibility                                                                                                                                           |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Incident Management   | Receives, validates, normalizes and deduplicates alerts; manages alert-to-incident mappings; integrates with OneUptime; publishes normalized references. |
| Correlation Engine    | Analyzes normalized alerts/incidents and available evidence; returns candidate relationships, rationale and evidence references.                         |
| Supervisor Agent      | Evaluates candidates and other evidence; decides whether investigation is needed, what to investigate next, and the overall outcome.                     |
| Workflow Coordinator  | Dispatches and tracks tasks/workflows, checkpoints, pause/resume and recovery.                                                                           |
| Specialist Agents     | Perform assigned investigations and report findings/evidence to Supervisor.                                                                              |
| Observability systems | Remain sources of metrics, traces and logs.                                                                                                              |
| OneUptime             | Remains the system of record for incident records and native incident lifecycle status.                                                                  |

## High-Level Flow

1. Prometheus/Alertmanager emits an alert.
2. Incident Management receives, validates, normalizes and deduplicates it.
3. Incident Management creates or updates the OneUptime incident according to its rules.
4. Incident Management makes normalized alert and relevant incident references available to Correlation Engine.
5. Correlation Engine evaluates the input against relevant known records and available dependency/observability evidence.
6. Correlation Engine returns zero or more candidate relationships with evidence references, rationale and uncertainty.
7. Supervisor evaluates candidates alongside other evidence.
8. Supervisor decides whether investigation is required and coordinates specialists through Workflow Coordinator.
9. Specialists investigate and return findings; Supervisor determines the outcome.
10. Incident Management applies any Supervisor-approved incident lifecycle operation to OneUptime. Correlation Engine never performs incident updates.

## Correlation Evidence

Correlation may consider:

- Affected service identity and known service dependencies.
- Upstream/downstream relationships.
- Related metric anomalies or degradation windows.
- Trace relationships and observed dependency failures.
- Log evidence and shared error/signature patterns where available.
- Temporal context as supporting evidence, not sufficient proof.
- Existing alert/incident relationships and prior correlation history.

The engine must not infer a confirmed common root cause solely from time proximity, shared labels, or one weak signal. It should return an inconclusive/no-candidate result when evidence is insufficient. Exact algorithms, weights, thresholds, and initial evidence-source coverage remain implementation decisions to be validated against telemetry and evaluation scenarios.

## Triggering and Re-evaluation

The initial contract is event-driven: process normalized new or updated alert/incident references published by Incident Management. The policy for scheduled/periodic re-evaluation of active incidents is intentionally left open for implementation design and is not required for the initial flow.

## Result Contract

A result should include:

- Correlation result identifier.
- Input alert and incident references.
- Candidate related alert/incident references.
- Candidate affected services, when known.
- Supporting evidence references and source types.
- Concise rationale.
- Confidence/strength or explicit uncertainty/inconclusive indication.
- Correlation strategy/version and creation timestamp.
- Correlation/request identifier for traceability.

A result is a candidate relationship, not a root-cause assertion. Supervisor interprets it.

## Persistence and Data Ownership

- Use existing AI platform PostgreSQL for durable correlation metadata and references.
- Store references and concise derived metadata, not duplicate full metrics, logs, or traces.
- Incident Management remains authoritative for alert/incident mappings and OneUptime integration state.
- OneUptime remains authoritative for incident status and lifecycle history.
- Observability systems remain authoritative for telemetry.
- Correlation Engine owns its correlation result records and strategy/version metadata.
- Do not introduce a separate database for this capability in V1.

## Reliability and Failure Handling

- Use stable input references and correlation/request identifiers for traceability.
- Duplicate delivery must not create uncontrolled duplicate results; use stable identities/idempotent processing.
- Missing or unavailable evidence must be represented as incomplete, not fabricated.
- Transient dependency failures must not corrupt Incident Management records.
- Correlation Engine failure must not change OneUptime status or block Incident Management's primary operations.
- A failed or inconclusive correlation must be visible to Supervisor, not silently interpreted as proof that no relationship exists.

## Security and Governance

- Access alert, incident, and observability data through approved interfaces and applicable Guardrails policies.
- Use approved tool/integration interfaces; do not bypass Tool Integration or Guardrails.
- Preserve evidence provenance and strategy/version metadata.
- Do not expose secrets or sensitive payloads in rationale or logs.

## V1 / V2

### V1

Read-only correlation of alert/incident relationships; evidence-backed candidate results for Supervisor; existing platform persistence and observability sources; no remediation or incident lifecycle authority.

### V2

Continue supplying correlation context to controlled remediation investigations. Correlation Engine has no independent remediation authority; actions remain subject to Supervisor, Guardrails, and Human-in-the-Loop approval.

### Post-V2

Additional correlation strategies and algorithmic sophistication may be introduced based on evaluation and operational evidence. Scheduled/periodic re-evaluation can be considered after the initial event-driven flow is validated.
