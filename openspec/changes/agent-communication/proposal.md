# design.md

# Agent Communication — Technical Design

## 1. Architectural Overview

Agent Communication is a reusable infrastructure capability responsible for asynchronous communication between specialist agents.

It provides message contracts, delivery reliability, interaction tracking, security enforcement, health monitoring and auditability.

It does not own investigation planning, task delegation, specialist selection or overall investigation decisions.

## 2. Communication Model

The platform uses asynchronous point-to-point communication.

General broadcast messaging is not part of the agreed architecture.

Example:

Observability Agent needs Kubernetes workload information during an investigation.

1. Observability Agent creates a communication request.
2. Agent Communication authenticates the sender.
3. Authorization policies are evaluated.
4. The request is delivered to Kubernetes Agent.
5. Kubernetes Agent acknowledges receipt and processes the request.
6. Kubernetes Agent returns its response using the original interaction ID.
7. Agent Communication records the interaction lifecycle.
8. Observability Agent consumes the response and continues its investigation.

The requesting agent does not need to block while the receiving agent performs its work.

## 3. Message Contracts

### Request

A standard request contains:

- interaction_id
- sender_agent_id
- receiver_agent_id
- incident_id
- task_id
- request_type
- request_payload
- created_at
- timeout information

### Response

A standard response contains:

- interaction_id
- sender_agent_id
- receiver_agent_id
- incident_id
- task_id
- response_status
- findings
- evidence_references
- error_details, when applicable
- completed_at

The interaction ID connects the request and response. The task ID identifies the broader investigation activity.

## 4. Interaction Lifecycle

The communication lifecycle distinguishes delivery from processing.

Example statuses:

- CREATED
- SENT
- ACKNOWLEDGED
- PROCESSING
- COMPLETED
- FAILED
- TIMED_OUT

A delivery acknowledgement indicates receipt, not completion of the requested investigation.

## 5. Delivery Reliability

The communication model follows at-least-once delivery.

- Delivery acknowledgements confirm receipt.
- Bounded retries handle transient delivery failures.
- Timeouts prevent indefinite waiting.
- Duplicate detection prevents repeated execution of the same logical request.
- The same interaction ID is retained across delivery retries.
- Retry exhaustion generates failure notifications.

The receiver must be idempotent when processing repeated delivery of the same logical request.

The requesting specialist decides whether further investigation or another request is necessary after a communication failure.

## 6. Security Architecture

Security is enforced at the Agent Communication boundary.

### Authentication

Every sender must prove its identity before communication is accepted.

Potential mechanisms include:

- Trusted workload identity.
- Mutual TLS certificates.

Knowing an agent name or endpoint is not sufficient to authenticate.

### Authorization

Authorization is dynamic and policy-based.

The authorization decision considers:

- Authenticated sender identity.
- Target agent.
- Current task and incident context.
- Applicable security policies and permissions.

There will be no hardcoded agent-to-agent permission matrix.

Unknown identities and unauthorized requests are rejected by default.

Agent Registry remains the catalogue of approved agent definitions. It is not an authentication authority.

## 7. Agent Health Monitoring

Agent Communication owns health monitoring for specialist agents.

### Heartbeats

Specialist agents periodically send heartbeat information.

Agent Communication tracks:

- Agent identity.
- Health status.
- Last-seen timestamp.
- Heartbeat timeout.

A missed heartbeat beyond the configured threshold results in an unhealthy-agent notification to Supervisor.

### Responsibility boundaries

- Agent Communication detects and reports communication and health failures.
- Supervisor decides how the investigation should proceed.
- Agent Factory is responsible for creating specialist instances.

Agent Communication does not independently decide to replace a specialist.

## 8. Audit and Persistence

Communication audit information is retained in the platform database.

Each interaction record includes:

- Interaction ID.
- Sender and receiver.
- Incident and task references.
- Request and response information.
- Timestamps.
- Delivery acknowledgements.
- Retry attempts.
- Processing and failure status.
- Authorization outcome.

Sensitive values such as credentials, passwords, access tokens and sensitive personal information must not be persisted.

Large telemetry data should be represented through evidence references where possible.

Audit records have a 90-day retention period.

## 9. Component Responsibilities

| Component            | Responsibility                                                            |
| -------------------- | ------------------------------------------------------------------------- |
| Agent Communication  | Message exchange, tracking, delivery reliability and health monitoring    |
| Supervisor Agent     | Investigation decisions and response to agent-health notifications        |
| Specialist Agents    | Initiate and process communication requests                               |
| Workflow Coordinator | Investigation workflow execution tracking                                 |
| Agent Registry       | Approved agent definitions                                                |
| Agent Factory        | Specialist instance creation                                              |
| Context Engineering  | Retrieval and assembly of relevant context                                |
| Security enforcement | Authentication and policy-based authorization at communication boundaries |

## 10. Architectural Boundaries

Agent Communication MUST NOT:

- Decide which specialists participate in an investigation.
- Delegate investigation tasks on behalf of Supervisor.
- Own specialist definitions.
- Create specialist instances.
- Decide investigation completion.
- Maintain a shared LLM working context.
- Broadcast incident information to every specialist.
- Decide root cause or remediation actions.

## 11. Implementation Considerations

The specific messaging technology, transport protocol, broker selection, database schema, heartbeat interval, retry/backoff values, certificate lifecycle and policy-engine implementation remain technical implementation decisions.

These choices must satisfy the approved requirements and design boundaries.

## 12. Future Extensibility

The communication contracts should allow additional approved specialist agents to participate without requiring changes to the core communication framework.

Future communication patterns can be evaluated when a concrete requirement emerges. They are not part of the current approved scope.
