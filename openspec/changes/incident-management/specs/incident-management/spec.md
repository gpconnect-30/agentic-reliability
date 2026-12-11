# Incident Management Specification

## ADDED Requirements

### Requirement: Alert ingestion

The platform SHALL receive alert notifications from the configured Alertmanager integration through the Incident Management boundary.

#### Scenario: Valid new alert is received

- **GIVEN** Alertmanager delivers a valid alert notification
- **WHEN** Incident Management accepts the notification
- **THEN** it validates and normalizes the alert
- **AND** it processes the alert idempotently
- **AND** it creates or updates the corresponding OneUptime incident according to the duplicate and recurrence rules
- **AND** it makes the alert available to the Correlation Engine.

#### Scenario: Invalid alert is received

- **GIVEN** an alert notification fails required validation
- **WHEN** Incident Management processes it
- **THEN** it rejects or quarantines the notification according to the configured ingestion policy
- **AND** records a safe diagnostic outcome
- **AND** does not create an invalid OneUptime incident.

### Requirement: Incident system of record

OneUptime SHALL be the system of record for incident records and incident lifecycle status. The AI platform SHALL retain investigation intelligence and the identifiers needed to correlate its records with OneUptime.

#### Scenario: New incident is created

- **GIVEN** Incident Management determines that a valid alert requires a new incident record
- **WHEN** the OneUptime create operation succeeds
- **THEN** Incident Management stores the OneUptime incident identifier
- **AND** stores the associated internal alert and investigation references
- **AND** the platform can correlate subsequent updates with the same incident.

#### Scenario: OneUptime is unavailable during incident creation

- **GIVEN** a valid alert requires a OneUptime incident
- **AND** OneUptime is temporarily unavailable
- **WHEN** Incident Management attempts to create the incident
- **THEN** the operation is durably recorded as pending
- **AND** the alert and investigation processing are not silently lost
- **AND** the operation can be retried after recovery.

### Requirement: Separation of incident and investigation decisions

Incident Management SHALL manage incident-record operations but SHALL NOT make root-cause or investigation-orchestration decisions. The Supervisor Agent SHALL own those decisions.

#### Scenario: Incident is recorded before investigation starts

- **GIVEN** a valid new alert is received
- **WHEN** Incident Management creates the OneUptime incident
- **THEN** creation of the incident record does not by itself mean an AI investigation has started
- **AND** candidate relationships are evaluated by the Correlation Engine
- **AND** the Supervisor decides whether an investigation is required.

#### Scenario: Candidate alert relationships are identified

- **GIVEN** the Correlation Engine identifies candidate relationships among alerts or incidents
- **WHEN** the candidates are presented for evaluation
- **THEN** the Supervisor evaluates the available evidence
- **AND** decides whether the alerts likely share a root cause
- **AND** Incident Management performs any resulting incident-record or relationship updates.

### Requirement: Duplicate alert handling

Incident Management SHALL handle duplicate alert deliveries and repeated alert occurrences without creating unintended duplicate incident records.

#### Scenario: Duplicate delivery of the same notification

- **GIVEN** the same logical Alertmanager notification is delivered more than once
- **WHEN** Incident Management processes the repeated delivery
- **THEN** it recognizes the duplicate using a stable deduplication identity
- **AND** does not create duplicate incident records or duplicate logical operations.

#### Scenario: Duplicate alert for an active incident

- **GIVEN** an alert matches an existing active incident
- **WHEN** Incident Management processes the alert
- **THEN** it updates the existing incident or its alert/occurrence metadata
- **AND** does not create an unnecessary new incident.

#### Scenario: Alert repeats for a resolved incident

- **GIVEN** an alert matches a previously resolved incident
- **WHEN** Incident Management evaluates the new occurrence
- **THEN** it distinguishes a repeated delivery from a genuine recurrence
- **AND** a genuine recurrence creates a new incident linked to the prior incident
- **AND** the prior incident and its investigation history remain preserved.

### Requirement: Related alerts and incidents

The platform SHALL preserve the agreed separation between candidate correlation, root-cause decisions, and incident relationship execution.

#### Scenario: Multiple alerts may share one root cause

- **GIVEN** multiple alerts may be related
- **WHEN** the Correlation Engine identifies candidate relationships
- **THEN** the Supervisor evaluates evidence rather than relying on time proximity alone
- **AND** the Supervisor decides whether a shared root cause is likely
- **AND** Incident Management applies the resulting incident updates or links.

#### Scenario: Related incidents are grouped

- **GIVEN** multiple incidents should be presented as related
- **WHEN** Incident Management updates OneUptime
- **THEN** it uses OneUptime Episodes for grouping where the deployed version supports the required semantics
- **AND** the AI platform preserves explicit parent-child relationship semantics where needed
- **AND** it does not assume an Episode is equivalent to a parent-child relationship.

### Requirement: Incident and investigation lifecycle separation

OneUptime SHALL own incident status. The AI platform SHALL own investigation execution state. The two state machines SHALL remain independent.

#### Scenario: Alert condition resolves

- **GIVEN** Alertmanager reports that an alert is no longer firing
- **WHEN** Incident Management receives the recovery notification
- **THEN** it records or synchronizes recovery information
- **AND** it does not automatically close the OneUptime incident solely because the alert resolved.

#### Scenario: Investigation completes

- **GIVEN** the Supervisor determines that an investigation is complete
- **WHEN** the investigation reaches its terminal outcome
- **THEN** the AI platform records the investigation outcome independently
- **AND** the incident may remain open or resolved in OneUptime until its incident lifecycle is advanced.

#### Scenario: Incident closure is recommended

- **GIVEN** the Supervisor determines that an incident should be closed
- **WHEN** the closure decision is issued
- **THEN** Incident Management performs the corresponding OneUptime lifecycle update
- **AND** OneUptime remains authoritative for the resulting incident status.

#### Scenario: Resolved incident requires further investigation

- **GIVEN** an incident is in a resolved state but has not been closed
- **AND** new evidence warrants further investigation
- **WHEN** the Supervisor decides that investigation should resume
- **THEN** Incident Management requests the corresponding OneUptime status transition where supported
- **AND** the transition is recorded in incident history
- **AND** previous investigation findings are preserved.

#### Scenario: Operator changes incident status in OneUptime

- **GIVEN** an operator manually acknowledges, resolves, reopens, or closes an incident in OneUptime
- **WHEN** the platform receives the corresponding supported change notification or reconciles the change
- **THEN** it updates its local incident reference and synchronized status view
- **AND** records the external source of the change
- **AND** does not overwrite the operator's change with stale platform state.

### Requirement: Bidirectional synchronization

Incident Management SHALL synchronize relevant incident changes between OneUptime and the AI platform while preserving OneUptime as the incident status authority.

#### Scenario: Platform-originated incident update

- **GIVEN** the Supervisor or an authorized platform workflow issues an approved incident lifecycle decision
- **WHEN** Incident Management applies the update to OneUptime
- **THEN** the operation is correlated with the internal incident and investigation references
- **AND** the resulting OneUptime status is synchronized back to the platform.

#### Scenario: External change notification is duplicated or delayed

- **GIVEN** OneUptime delivers a duplicate or out-of-order change notification
- **WHEN** Incident Management processes it
- **THEN** it applies idempotent and ordering-aware synchronization
- **AND** does not regress a newer known incident state based solely on a stale notification.

### Requirement: Minimum incident data contract

Incident Management SHALL maintain the agreed minimum incident data contract when creating or updating OneUptime incidents, subject to fields supported by the deployed OneUptime version.

The minimum logical fields are:

- OneUptime incident ID.
- Title and description.
- Severity.
- Affected service or services.
- Alert references.
- Internal AI investigation reference.
- Created and updated timestamps.

#### Scenario: Incident data is synchronized

- **GIVEN** Incident Management creates or updates an incident
- **WHEN** it sends data to OneUptime
- **THEN** it supplies the applicable fields from the minimum logical contract
- **AND** stores the mapping between the OneUptime incident ID and internal platform references
- **AND** does not assume every logical field maps to a native field without version-specific verification.

### Requirement: Durable integration operations

Incident Management SHALL durably process OneUptime integration operations so temporary outages do not silently lose alert or incident updates.

#### Scenario: Transient OneUptime failure occurs

- **GIVEN** a OneUptime API operation fails due to a transient error
- **WHEN** Incident Management handles the failure
- **THEN** it retries according to a bounded exponential-backoff policy
- **AND** uses an idempotency identity to prevent duplicate logical operations
- **AND** persists operation state across application restarts.

#### Scenario: Retry limit is exhausted

- **GIVEN** a pending operation exhausts its configured retry policy
- **WHEN** the operation cannot be completed
- **THEN** it is moved to a recoverable failed or dead-letter state
- **AND** an operational alert is raised
- **AND** the operation remains inspectable and eligible for controlled recovery.

#### Scenario: OneUptime recovers

- **GIVEN** pending integration operations exist
- **AND** OneUptime becomes available
- **WHEN** recovery processing resumes
- **THEN** pending operations are retried safely
- **AND** successful operations are marked complete
- **AND** duplicate incidents or updates are not created.

#### Scenario: OneUptime is unavailable during an investigation

- **GIVEN** an investigation is running while OneUptime is unavailable
- **WHEN** the platform continues investigation work
- **THEN** the Supervisor, Workflow Coordinator, and specialists can continue their authorized work
- **AND** required incident updates remain durably pending
- **AND** OneUptime unavailability does not by itself terminate the investigation.

### Requirement: Security and authorization

The integration SHALL authenticate to OneUptime securely and use least-privilege permissions.

#### Scenario: Platform authenticates to OneUptime

- **GIVEN** Incident Management needs to call OneUptime
- **WHEN** it establishes an authenticated API request
- **THEN** it obtains credentials from an approved secure secret store
- **AND** does not expose credentials to agents, LLM prompts, or ordinary logs.

#### Scenario: Unauthorized operation is attempted

- **GIVEN** an integration identity lacks permission for an operation
- **WHEN** the operation is attempted
- **THEN** the request is rejected
- **AND** the authorization failure is recorded without logging secrets.

### Requirement: Auditability

Incident Management SHALL audit incident integration operations without storing credentials or secrets in audit records.

#### Scenario: Incident operation is performed

- **GIVEN** Incident Management creates, updates, changes status, or changes an incident relationship
- **WHEN** the operation is attempted and its outcome is known
- **THEN** an audit record captures the incident ID, operation, timestamp, source component, outcome, and correlation ID
- **AND** includes relevant internal alert or investigation references where applicable
- **AND** excludes credentials, tokens, passwords, and secrets.

### Requirement: OneUptime capability verification

Implementation SHALL verify API and lifecycle behaviour against the exact OneUptime version deployed by the project.

#### Scenario: Integration contract is implemented

- **GIVEN** the selected OneUptime version is deployed
- **WHEN** implementation finalizes API and event mappings
- **THEN** it verifies incident create/update operations, authentication, event or webhook coverage, custom-field support, status configuration and transitions, and Episode semantics
- **AND** documents any unsupported behaviour and the approved platform-side handling
- **AND** does not assume undocumented native idempotency or parent-child relationship behaviour.
