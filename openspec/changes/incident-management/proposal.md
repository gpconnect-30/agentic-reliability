# Incident Management Integration

## Why

The AI-powered Microservices Reliability Platform needs a reliable incident-management system without duplicating incident-record and lifecycle functionality. OneUptime will provide the incident system of record, while the AI platform retains investigation intelligence and orchestration.

The integration must preserve the agreed separation of responsibilities:

- Incident Management receives and processes alerts, maintains the integration mapping, and performs incident lifecycle operations in OneUptime.
- The Correlation Engine identifies candidate relationships between alerts and incidents.
- The Supervisor Agent evaluates evidence and decides whether an investigation is required, whether further investigation is needed, and whether an incident should be closed.
- The Workflow Coordinator manages investigation execution.
- Specialist Agents investigate and report findings.

## What Changes

- Integrate the platform's Incident Management capability with a self-hosted OneUptime deployment.
- Route normalized Alertmanager notifications through the platform's Incident Management integration before creating or updating OneUptime incidents.
- Keep OneUptime authoritative for incident records and incident status.
- Maintain platform-side references linking internal investigation identifiers to OneUptime incident identifiers.
- Synchronize relevant incident changes bidirectionally.
- Add durable, idempotent processing for alert ingestion and OneUptime operations.
- Preserve recurrence, duplicate-alert, related-incident, audit, and recovery behaviour.
- Use OneUptime Episodes for grouping related incidents where supported; preserve explicit parent-child relationship semantics in the AI platform where needed.

## Capabilities

### Added

- `incident-management`: reliable alert-to-incident processing and OneUptime integration.

## Scope

### In scope

- Alert ingestion from Alertmanager.
- Alert normalization, validation, and duplicate-delivery handling.
- Incident creation and updates in OneUptime.
- Incident-to-investigation identifier mapping.
- Incident lifecycle synchronization.
- Related-incident grouping and recurrence handling.
- Durable integration operations, retries, recovery, security, and audit metadata.

### Out of scope

- Replacing the Supervisor Agent or changing its approved responsibilities.
- Moving root-cause decisions into Incident Management or OneUptime.
- Replacing the Correlation Engine or Workflow Coordinator.
- Building a separate incident-management UI or a competing incident system of record.
- Replacing the existing Prometheus, Grafana, or Jaeger observability stack.
- Automatically closing incidents solely because an alert has resolved.
- Automatic remediation or state-changing infrastructure actions.

## Dependencies and Impact

- Alertmanager provides alert notifications.
- OneUptime provides incident records, lifecycle operations, API access, and incident grouping capabilities subject to verification against the deployed version.
- Correlation Engine supplies candidate relationships.
- Supervisor Agent makes investigation and closure recommendations.
- Workflow Coordinator manages investigation execution.
- Agent Communication carries specialist communications where required.

OneUptime API details, webhook event coverage, configurable status behaviour, episode semantics, and authentication options must be verified against the exact OneUptime version selected for deployment before implementation is considered complete.
