# proposal.md

# Agent Communication

## Why

The Agentic AI platform requires reliable communication between independently executing specialist agents. During an investigation, one specialist may need information or findings from another specialist without routing every interaction through the Supervisor.

Without a standardized communication capability, agents would need to implement their own messaging, retry handling, health monitoring, security and interaction tracking. This would introduce duplicated logic and inconsistent behaviour as the number of specialists grows.

## What

Introduce a reusable Agent Communication capability that provides asynchronous, secure and reliable agent-to-agent communication.

The capability will support:

- Direct point-to-point communication between specialist agents.
- Standardized request and response message contracts.
- Interaction tracking through unique interaction IDs.
- At-least-once message delivery with idempotency and duplicate detection.
- Controlled delivery retries, timeouts and acknowledgements.
- Agent authentication and dynamic policy-based authorization.
- Agent health monitoring through heartbeats.
- Communication failure and health notifications to the Supervisor.
- Auditable interaction history with 90-day retention.

## Scope

### In scope

- Specialist-to-specialist asynchronous messaging.
- Message contracts and interaction lifecycle tracking.
- Delivery reliability and failure handling.
- Authentication and authorization enforcement.
- Agent health monitoring.
- Communication audit records.

### Out of scope

- Supervisor investigation planning and task delegation.
- Specialist selection and agent instantiation.
- Agent definition management.
- Context assembly and token management.
- General broadcast or publish-subscribe messaging.
- Incident management and remediation decisions.

## Expected outcome

All specialist agents use a common communication capability rather than implementing their own communication infrastructure. Communication remains secure, traceable, reliable and independent of the number of specialist agents introduced.
