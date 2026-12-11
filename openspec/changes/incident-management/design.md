# Incident Management Integration Design

## Context

The platform investigates reliability incidents across logistics microservices. It already has distinct capabilities for Supervisor orchestration, Workflow Coordinator execution, specialist agents, alert correlation, Agent Communication, and tool access.

The agreed architectural decision is to adopt self-hosted OneUptime as the incident system of record rather than build a competing incident-management product. The AI platform retains investigation intelligence, investigation state, evidence, hypotheses, and orchestration.

## Goals

- Keep incident records and incident lifecycle authoritative in OneUptime.
- Preserve the approved Supervisor and Workflow Coordinator responsibilities.
- Process Alertmanager notifications reliably and idempotently.
- Keep incident lifecycle separate from investigation lifecycle.
- Support duplicate alerts, recurrence, related incidents, and external operator changes.
- Continue investigation work during temporary OneUptime outages.
- Secure and audit all integration operations.

## Non-Goals

- Replacing the Supervisor Agent, Correlation Engine, Workflow Coordinator, or specialist agents.
- Moving root-cause decisions into OneUptime or Incident Management.
- Reimplementing a full incident-management product.
- Replacing Prometheus, Grafana, Jaeger, or the existing observability foundation.
- Automatically closing incidents when alerts resolve.
- Implementing remediation or state-changing infrastructure operations.

## Component Responsibilities

| Component                       | Responsibility                                                                                                           |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Alertmanager                    | Sends alert and recovery notifications                                                                                   |
| Incident Management integration | Validates, normalizes, deduplicates, maps, synchronizes, and executes OneUptime incident operations                      |
| Correlation Engine              | Identifies candidate relationships among alerts/incidents                                                                |
| Supervisor Agent                | Evaluates evidence; decides investigation, root-cause assessment, further investigation, and closure recommendation      |
| Workflow Coordinator            | Deterministic execution coordination, task dispatch, tracking, pause/resume, approval routing, checkpoints, and recovery |
| Specialist Agents               | Perform assigned investigations and report findings                                                                      |
| OneUptime                       | System of record for incident records and incident lifecycle                                                             |

The Supervisor does not receive raw alerts as the first processing component and does not directly own incident-record management. Incident Management does not make root-cause or investigation-orchestration decisions.

## Interaction Flow

1. Prometheus/Alertmanager detects and emits an alert notification.
2. Incident Management receives, validates, normalizes, and deduplicates the notification.
3. Incident Management creates or updates the corresponding OneUptime incident according to duplicate and recurrence rules.
4. The alert and relevant incident references are made available to the Correlation Engine.
5. The Correlation Engine identifies candidate relationships.
6. The Supervisor evaluates evidence and decides whether an investigation is required and whether alerts likely share a root cause.
7. If investigation is required, the Supervisor coordinates through the Workflow Coordinator.
8. The Workflow Coordinator dispatches and tracks specialist tasks.
9. Specialists investigate and return findings to the Supervisor.
10. The Supervisor determines further investigation and final investigation outcome.
11. If the Supervisor recommends an incident lifecycle change, Incident Management applies the corresponding update to OneUptime.
12. Relevant OneUptime changes are synchronized back to the AI platform.

Incident creation is not equivalent to investigation initiation.

## Data Ownership

### OneUptime owns

- Incident record and OneUptime incident identifier.
- Incident status and lifecycle history.
- Incident-facing title, description, severity, affected services, and alert references, mapped to fields supported by the deployed version.
- Incident grouping through Episodes where appropriate and supported.

### AI platform owns

- Investigation state and execution history.
- Hypotheses, findings, evidence references, and investigation outcome.
- Internal alert and investigation references.
- Mapping between internal identifiers and OneUptime incident identifiers.
- Explicit parent-child relationship semantics when those semantics are needed beyond OneUptime Episode grouping.
- Durable integration operation state and audit metadata for platform-originated operations.

Do not create a competing platform-side incident status authority. A local synchronized view or cached reference may exist, but OneUptime remains authoritative for incident status.

## Lifecycle Separation

OneUptime owns incident status. The AI platform owns investigation state.

The following sequence is a conceptual incident progression, not a requirement to hard-code these exact status names: `NEW → ACKNOWLEDGED → INVESTIGATING → RESOLVED → CLOSED`.

The deployed OneUptime version has its own native status model and may support configurable states and transitions. The implementation must verify the exact status names, configuration, ordering, and allowed transitions. Use OneUptime's native incident statuses rather than introducing a competing status model.

The investigation lifecycle is separate and is maintained by the AI platform. Investigation completion does not automatically close an incident. Alert recovery does not automatically close an incident. The Supervisor recommends closure; Incident Management performs the OneUptime update.

If new evidence warrants investigation while an incident is resolved but not closed, the Supervisor may decide to resume investigation and Incident Management requests the corresponding OneUptime transition where supported. Preserve prior findings and lifecycle history.

## Alert Processing and Correlation

- Use a stable deduplication identity for repeated delivery of the same logical alert notification.
- A duplicate delivery must not create duplicate logical operations.
- A repeated alert matching an active incident updates the existing incident or its occurrence metadata.
- A genuine recurrence after resolution creates a new incident linked to the prior incident; preserve the prior record and investigation.
- Multiple alerts may share a root cause. The Correlation Engine identifies candidates; the Supervisor evaluates evidence. Time proximity alone is insufficient.
- Incident Management executes the resulting record updates and relationship operations.

## Related Incidents and Episodes

Use OneUptime Episodes for grouping related incidents where the deployed version supports the required grouping behaviour. Do not assume an Episode is equivalent to a parent-child relationship.

Preserve explicit parent-child relationship semantics in the AI platform when needed. Verify whether OneUptime supports the desired relationship semantics natively before deciding whether any relationship metadata must remain platform-side.

## Integration Boundary and Synchronization

The integration is bidirectional:

- AI platform to OneUptime: incident create/update and Supervisor-approved lifecycle decisions.
- OneUptime to AI platform: operator changes and supported incident lifecycle notifications.

Use supported OneUptime API and event/webhook mechanisms after version-specific verification. Handle duplicate, delayed, and out-of-order notifications safely. OneUptime remains authoritative for incident status; platform updates must not overwrite newer operator changes based on stale state.

The logical minimum incident data contract includes:

- OneUptime incident ID.
- Title and description.
- Severity.
- Affected service(s).
- Alert references.
- Internal AI investigation reference.
- Created and updated timestamps.

Persist the mapping between OneUptime incident IDs and internal alert/investigation references. Verify which fields are native, custom, or require platform-side mapping.

## Durable Processing and Failure Handling

- Persist incoming alert processing state before acknowledging successful durable receipt, according to the selected ingestion design.
- Persist outbound OneUptime operations and inbound synchronization events so they survive application restarts.
- Use bounded retries with exponential backoff for transient failures.
- Use stable idempotency identities for logical operations. Do not assume OneUptime natively supports idempotency keys; enforce duplicate prevention in the integration if necessary.
- Do not retry permanent validation or authorization failures as transient errors.
- After retry exhaustion, retain the operation in a recoverable failed/dead-letter state and raise an operational alert.
- Resume pending operations after OneUptime recovery.
- OneUptime unavailability must not terminate or block otherwise authorized investigation work. Incident updates remain durably pending.

Exact retry counts, backoff parameters, queue technology, and dead-letter recovery procedures are implementation decisions to be selected and tested; they are not fixed by this architecture contract.

## Security

- Authenticate platform requests to OneUptime using an approved service identity/API credential mechanism supported by the deployed version.
- Store credentials in an approved secret store.
- Apply least-privilege permissions.
- Never expose credentials to agents, LLM prompts, or ordinary logs.
- Record authorization failures without logging secrets.
- Verify credential rotation and operational handling for the chosen deployment.

## Audit

Audit create, update, status-change, and relationship operations. Record at minimum:

- Incident ID.
- Operation.
- Timestamp.
- Source component.
- Outcome.
- Correlation ID.
- Relevant internal alert/investigation references where applicable.

Never record credentials, tokens, passwords, or secrets. Retention duration and storage location must align with the platform's audit policy; no specific retention duration is set by this capability decision.

## OneUptime Version Verification

Before implementation is considered complete, verify against the exact deployed OneUptime version:

- Incident create and update API operations.
- Authentication and least-privilege configuration.
- Event/webhook coverage for relevant operator and lifecycle changes.
- Custom-field support for internal investigation references.
- Native status names, custom status configuration, ordering, and transitions.
- Episode creation/update and grouping semantics.
- Whether any native idempotency mechanism exists.
- Rate limits, error responses, pagination, and retry guidance.

Document gaps and implement platform-side adapters or reconciliation where required. Do not infer undocumented behaviour from product terminology or assume that Episodes provide parent-child semantics.

## Risks and Mitigations

| Risk                                                          | Mitigation                                                              |
| ------------------------------------------------------------- | ----------------------------------------------------------------------- |
| OneUptime API or event behaviour differs by version           | Verify against deployed version and isolate details behind an adapter   |
| Duplicate webhook deliveries create duplicate records         | Stable deduplication identity and durable idempotent processing         |
| Out-of-order external status notifications regress local view | Version/timestamp-aware reconciliation and OneUptime authority          |
| OneUptime outage loses incident updates                       | Durable operation queue, bounded retries, recoverable dead-letter state |
| Episode semantics do not match parent-child semantics         | Preserve explicit relationship semantics in AI platform                 |
| External operator changes conflict with platform updates      | OneUptime remains status authority; synchronize and reconcile changes   |
| Integration credentials leak                                  | Secret store, least privilege, no secrets in prompts/logs/audit         |

## Open Implementation Choices

The following are intentionally not fixed by this design and must be resolved during implementation planning or technical discovery:

- Exact OneUptime version and deployment configuration.
- Exact REST endpoints, payload schemas, and webhook/event contracts.
- Exact status mapping and transition configuration.
- Queue technology and operational topology.
- Retry count, backoff, timeout, and dead-letter replay controls.
- Audit retention period.
- Whether any relationship data can be represented natively or must remain platform-side.
