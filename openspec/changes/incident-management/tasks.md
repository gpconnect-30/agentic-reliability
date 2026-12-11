# Incident Management Tasks

## 1. OneUptime Deployment and API Discovery

- [ ] Confirm the OneUptime version and deployment configuration used by the project.
- [ ] Verify incident create and update API operations and request/response schemas.
- [ ] Verify authentication mechanism and least-privilege service identity configuration.
- [ ] Verify available event/webhook notifications for operator changes and incident lifecycle changes.
- [ ] Verify support for custom fields or another safe way to store the internal investigation reference.
- [ ] Verify native incident statuses, custom status configuration, ordering, and allowed transitions.
- [ ] Verify Episode creation/update and grouping semantics.
- [ ] Verify whether native idempotency keys are supported; document the result.
- [ ] Document API rate limits, pagination, error categories, and retry guidance.

## 2. Alert Ingestion

- [ ] Define the Alertmanager webhook contract consumed by Incident Management.
- [ ] Implement alert validation and normalization.
- [ ] Define a stable deduplication identity for logical alert notifications.
- [ ] Persist accepted alert notifications before treating ingestion as durable.
- [ ] Handle duplicate webhook deliveries idempotently.
- [ ] Handle alert recovery notifications without automatically closing incidents.

## 3. Incident Record Integration

- [ ] Implement a OneUptime client/adapter behind the Incident Management boundary.
- [ ] Implement incident creation for valid new alerts.
- [ ] Implement updates for alerts matching active incidents.
- [ ] Persist the mapping between OneUptime incident IDs and internal alert/investigation references.
- [ ] Map the minimum logical incident data contract to fields supported by the deployed OneUptime version.
- [ ] Ensure incident creation does not automatically initiate an AI investigation.

## 4. Correlation and Supervisor Integration

- [ ] Publish normalized alert and incident references to the Correlation Engine.
- [ ] Ensure Correlation Engine returns candidate relationships rather than final root-cause decisions.
- [ ] Ensure Supervisor evaluates candidate relationships and decides whether alerts likely share a root cause.
- [ ] Ensure Supervisor decides whether an investigation is required.
- [ ] Ensure Incident Management executes resulting incident-record updates without taking over Supervisor decisions.
- [ ] Ensure investigation task execution remains coordinated by Workflow Coordinator.

## 5. Duplicate, Recurrence, and Relationship Handling

- [ ] Implement active-incident duplicate matching and occurrence metadata updates.
- [ ] Distinguish repeated delivery from a genuine recurrence after resolution.
- [ ] Create a new incident for genuine recurrence and link it to the prior incident.
- [ ] Preserve prior incident and investigation history.
- [ ] Implement OneUptime Episode grouping where supported and appropriate.
- [ ] Preserve explicit parent-child relationship semantics in the AI platform where required.
- [ ] Verify and document that Episode grouping is not treated as parent-child relationship semantics unless the deployed version proves equivalence.

## 6. Lifecycle and Bidirectional Synchronization

- [ ] Keep OneUptime as the incident status authority.
- [ ] Keep AI investigation state independent from incident status.
- [ ] Implement platform-originated incident updates for Supervisor-approved decisions.
- [ ] Implement synchronization of supported OneUptime operator and lifecycle changes back to the AI platform.
- [ ] Handle duplicate, delayed, and out-of-order notifications without regressing newer state.
- [ ] Implement the Supervisor closure recommendation → Incident Management update flow.
- [ ] Ensure alert recovery does not automatically close an incident.
- [ ] Support further investigation when new evidence arrives for a resolved but not closed incident, subject to OneUptime transition support.
- [ ] Preserve prior investigation findings and incident history when investigation resumes.

## 7. Durable Processing and Recovery

- [ ] Select and document the durable persistence/queue mechanism for inbound and outbound integration operations.
- [ ] Persist pending OneUptime operations across application restarts.
- [ ] Implement bounded retries with exponential backoff for transient errors.
- [ ] Use stable idempotency identities for outbound logical operations.
- [ ] Avoid retrying permanent validation and authorization failures as transient failures.
- [ ] Implement recoverable failed/dead-letter state after retry exhaustion.
- [ ] Raise operational alerts for exhausted or stuck integration operations.
- [ ] Implement controlled replay/recovery of pending operations.
- [ ] Verify investigation execution can continue while OneUptime is unavailable.

## 8. Security and Audit

- [ ] Store OneUptime credentials in the approved secret store.
- [ ] Configure least-privilege integration permissions.
- [ ] Ensure credentials are never exposed to agents or LLM prompts.
- [ ] Ensure credentials and secrets are excluded from ordinary logs and audit records.
- [ ] Audit incident create, update, status-change, and relationship operations.
- [ ] Include incident ID, operation, timestamp, source component, outcome, and correlation ID in audit records.
- [ ] Include relevant internal references where applicable.
- [ ] Define audit retention and access controls according to platform policy.

## 9. Testing and Validation

- [ ] Test valid and invalid Alertmanager notifications.
- [ ] Test duplicate delivery and active-incident duplicate handling.
- [ ] Test genuine recurrence after resolution.
- [ ] Test multiple candidate alerts and Supervisor root-cause decision boundary.
- [ ] Test incident creation separately from investigation initiation.
- [ ] Test alert recovery without automatic incident closure.
- [ ] Test investigation completion while incident remains open.
- [ ] Test Supervisor closure recommendation and OneUptime update.
- [ ] Test operator-originated status changes and bidirectional synchronization.
- [ ] Test delayed and out-of-order notifications.
- [ ] Test OneUptime outage, durable pending operations, retry exhaustion, and recovery replay.
- [ ] Test application restart while operations are pending.
- [ ] Test least-privilege failures and secret redaction.
- [ ] Test Episode grouping and platform-side parent-child semantics.
- [ ] Run end-to-end incident investigation tests across Alertmanager, Incident Management, Correlation Engine, Supervisor, Workflow Coordinator, and specialists.

## 10. OpenSpec Completion

- [ ] Review implementation against every Incident Management requirement and scenario.
- [ ] Confirm OneUptime version-specific assumptions are documented and tested.
- [ ] Run `openspec validate incident-management`.
- [ ] Resolve validation errors and review warnings.
- [ ] Obtain architecture review and approval before implementation is considered complete.
