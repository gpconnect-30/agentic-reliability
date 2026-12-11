# Tool Integration — Technical Design

## 1. Overview

Tool Integration provides a centralized runtime capability through which specialist agents discover and execute approved tools.

It abstracts registry access, authentication, authorization, MCP communication, connection management, invocation execution, concurrency control, failure handling and operational telemetry.

Specialist agents interact only with Tool Integration. They do not directly access Agent Registry, MCP Registry or MCP servers for managed tool execution.

## 2. Architectural Boundaries

### Agent Registry

Owns:

- Agent definitions.
- Agent-specific permitted tool references.
- Approved permissions associated with each agent.

Agent Registry does not own the complete tool catalogue or MCP connection details.

### MCP Registry

Owns:

- Complete tool catalogue.
- Tool identifiers and descriptions.
- Tool input schemas.
- MCP server association and connection metadata.
- Tool operation classification: READ_ONLY or STATE_CHANGING.
- Tool availability and lifecycle information.

MCP Registry does not execute tools.

### Tool Integration

Owns:

- Agent-facing tool invocation interface.
- Registry integration and caching.
- Authenticated caller identity handling.
- Runtime authorization enforcement.
- Tool input validation.
- MCP connection management.
- Tool invocation execution and response handling.
- Concurrency control and failure handling.
- Invocation audit and operational telemetry.

### Guardrails

Owns broader platform security and execution policies.

Tool Integration enforces applicable policies at the tool execution boundary.

### Context Engineering

Owns context selection, retrieval, organization and preparation for LLM consumption.

Tool Integration returns tool execution results and relevant evidence references. It does not own investigation-context assembly or semantic summarization.

## 3. High-Level Architecture

```text
                 Specialist Agents
                        |
                        | Tool invocation request
                        v
                +-------------------+
                |  Tool Integration |
                +-------------------+
                        |
             +----------+-----------+
             |                      |
             v                      v
      +--------------+       +--------------+
      | Agent Registry|       | MCP Registry |
      |              |       |              |
      | Agent tool   |       | Tool catalog |
      | permissions  |       | Schemas       |
      +--------------+       | Server info   |
             |                +--------------+
             |                      |
             +----------+-----------+
                        |
                 Authorization
                 and validation
                        |
                        v
                +-------------------+
                | Invocation Manager|
                +-------------------+
                        |
                        v
                +-------------------+
                | Connection Manager|
                +-------------------+
                        |
                 Streamable HTTP
                        |
            +-----------+-----------+
            |                       |
            v                       v
     +--------------+        +--------------+
     | Prometheus   |        | Kubernetes   |
     | MCP Server   |        | MCP Server   |
     +--------------+        +--------------+
            |                       |
            v                       v
      Prometheus                Kubernetes API
```

The diagram represents logical responsibilities, not a requirement that every responsibility be a separate microservice.

## 4. Tool Invocation Flow

The expected execution flow is:

1. Specialist Agent sends a tool invocation request to Tool Integration.
2. Tool Integration authenticates the caller and derives the agent identity from authenticated execution credentials.
3. Tool Integration retrieves the agent's permitted tool references from Agent Registry, using valid cached information when available.
4. Tool Integration retrieves the tool definition, input schema, operation classification and MCP server metadata from MCP Registry, using valid cached information when available.
5. Tool Integration evaluates the applicable authorization and Guardrails policies.
6. Tool Integration validates the requested tool arguments against the registered input schema.
7. Tool Integration creates an independent invocation context.
8. Invocation Manager obtains execution capacity under the applicable concurrency limits.
9. Connection Manager reuses an available connection or establishes one on demand.
10. Tool Integration invokes the requested MCP tool through Streamable HTTP.
11. Tool Integration processes the result or error and correlates it with the original invocation.
12. Invocation metadata and execution outcome are recorded.
13. The result or structured error is returned to the requesting specialist.

An unauthorized, invalid or prohibited invocation MUST be rejected before tool execution.

## 5. Registry Integration and Caching

### 5.1 Agent Permission Retrieval

Tool Integration obtains the permitted tool references from Agent Registry.

The authenticated identity of the caller determines which agent definition and permissions are evaluated.

Tool Integration MUST NOT trust a caller-supplied agent ID as proof of identity.

### 5.2 MCP Tool Metadata Retrieval

Tool Integration obtains tool definitions from MCP Registry, including:

- Tool name and identifier.
- Input schema.
- Associated MCP server.
- Server endpoint and connection metadata.
- Operation classification.
- Availability information.

### 5.3 Cache Strategy

The initial V1 cache is an in-memory cache maintained independently by each Tool Integration replica.

Initial TTL: 10 minutes.

Cached information:

- Agent permitted tool references.
- MCP tool definitions and input schemas.
- MCP server metadata and configuration.

### 5.4 Permission Cache Invalidation

When Agent Registry changes an agent's permitted tools:

1. Agent Registry publishes a permission-change notification.
2. Tool Integration receives the notification.
3. The affected agent's cached permission information is invalidated.
4. Subsequent invocations retrieve updated permission information.

The 10-minute TTL provides a fallback if an invalidation notification is missed.

If authorization information is invalidated or expired and cannot be refreshed, Tool Integration MUST fail closed.

Tool metadata cache entries expire according to their configured TTL. A separate event-driven tool-metadata invalidation mechanism is not required by this initial design.

## 6. Authentication and Authorization

Tool Integration authenticates every requesting agent.

The authenticated execution identity is associated with the invocation context.

Authorization is evaluated using:

- Authenticated agent identity.
- Agent's approved tool permissions.
- Requested tool.
- Applicable incident/task context.
- Applicable Guardrails policies.
- Tool operation classification.

The Agent Registry provides agent-specific permissions.

The MCP Registry provides tool definitions and operation classifications.

Guardrails provides applicable policy requirements.

Tool Integration enforces the combined authorization decision before invoking the MCP server.

Underlying MCP server and target-system credentials and permissions remain independently protected. Tool Integration authorization does not replace infrastructure-level access control.

The exact workload identity, credential and service-to-service authentication implementation will be selected during implementation design.

## 7. Tool Invocation Contract

Tool Integration exposes a common invocation interface.

Illustrative request:

```json
{
  "tool_name": "query_prometheus",
  "arguments": {
    "query": "rate(http_requests_total[5m])"
  },
  "incident_id": "INC-101",
  "task_id": "TASK-101",
  "interaction_id": "INT-501"
}
```

The authenticated caller identity is obtained from the authentication context rather than trusted from the request body.

Tool Integration generates a unique invocation ID for each execution.

The invocation context contains:

- Incident ID.
- Task ID.
- Interaction ID.
- Authenticated agent ID.
- Invocation ID.
- Execution status.
- Timeout information.
- Cancellation state.

### Input Validation

MCP Registry provides the tool input schema.

Tool Integration validates the supplied arguments before execution.

Invalid arguments are rejected without invoking the MCP tool.

### Response Handling

Tool Integration returns a consistent execution outcome:

- Successful execution with the tool result.
- Authorization error.
- Input validation error.
- Tool unavailable error.
- Connection error.
- Timeout error.
- Execution failure.
- Overload error.

The underlying tool result remains available to the requesting agent, with relevant evidence references.

Context Engineering owns subsequent context selection and semantic summarization.

## 8. MCP Transport and Deployment

### 8.1 Transport

V1 uses MCP Streamable HTTP.

Tool Integration acts as an MCP client.

MCP servers expose independent HTTP endpoints.

### 8.2 Deployment

MCP servers are independently deployed in Kubernetes.

Example deployments:

- Prometheus MCP Server.
- Kubernetes MCP Server.
- Grafana MCP Server.

Each server has its own deployment, service, configuration and lifecycle.

MCP server changes and upgrades should not require changes to specialist-agent implementations or the core Tool Integration invocation contract.

### 8.3 Stateless MCP Server Behaviour

V1 MCP servers are designed to process independent tool requests without owning agent investigation state or maintaining shared incident execution state.

Incident, task and invocation context is supplied with each tool invocation.

MCP servers execute the requested operation and return its result.

Investigation state remains owned by the relevant specialist agent and Supervisor.

## 9. Connection Management

### 9.1 Connection Manager

Connection Manager is an internal responsibility of Tool Integration.

It manages connections to MCP server endpoints.

### 9.2 Connection Lifecycle

1. Establish a connection when a tool invocation first requires an MCP server.
2. Reuse a suitable existing connection for subsequent invocations.
3. Maintain connections while active or reusable.
4. Release idle connections after a configurable timeout.
5. Detect disconnected or unhealthy connections.
6. Re-establish connections when required.

Connection lifecycle is independent of incident lifecycle.

Completing one incident MUST NOT close a connection still needed by another invocation.

### 9.3 Per-Replica Connection Pools

Every Tool Integration replica maintains its own independent connection pool.

No centralized shared connection-pool service is required.

Connection pool state is not shared between replicas.

### 9.4 Connection Limits

Connection limits are configurable per MCP server.

No fixed universal connection count is defined in the initial architecture.

Actual connection limits and pool sizing will be established through load testing against the selected MCP server implementations and infrastructure.

Connection pooling must distinguish reusable HTTP network connections from protocol-level MCP session state. It must not assume that one HTTP connection necessarily represents one MCP session.

## 10. Invocation Isolation

Every invocation receives an independent execution context.

The invocation context includes its identifiers, execution status, timeout and cancellation information.

Invocation Manager is responsible for coordinating independent execution.

The implementation must:

- Avoid shared mutable incident-specific state across invocations.
- Correlate responses with invocation IDs.
- Support out-of-order completion.
- Isolate timeout and cancellation.
- Preserve unrelated execution when another invocation fails.
- Prevent results from one incident being returned to another incident.

The shared connection infrastructure must not compromise invocation isolation.

## 11. Concurrency Management

Tool Integration supports concurrent execution.

### 11.1 Per-MCP-Server Limit

Each MCP server has an independently configurable concurrent execution limit.

When the limit is reached, additional requests enter a bounded queue.

When capacity becomes available, queued requests may proceed.

### 11.2 Global Limit

Each Tool Integration replica also has a configurable global concurrency ceiling.

This protects the replica's CPU, memory and execution capacity across all MCP servers.

The global limit is independent of the per-server limits.

### 11.3 Overload Protection

Queues must have configurable capacity.

Requests exceeding the applicable capacity are rejected with an overload error.

Connection counts and concurrent execution counts are separate configuration concerns.

Actual values will be established through load testing.

## 12. Retry and Failure Handling

Initial V1 policy:

| Parameter                   | Initial value                      |
| --------------------------- | ---------------------------------- |
| Maximum attempts            | 4 total, including initial attempt |
| Retries                     | 3                                  |
| Per-attempt timeout         | 20 seconds                         |
| Overall invocation deadline | 60 seconds                         |
| Retry strategy              | Exponential backoff                |
| Circuit breaker             | Per MCP server                     |

Only transient, retryable failures trigger automatic retries.

Authorization failures and input validation failures are not retried.

The retry mechanism retains the original invocation context.

When the overall deadline or maximum attempt count is reached, Tool Integration returns a structured failure.

### Circuit Breaker

Each MCP server has an independent circuit breaker.

The breaker supports:

- Closed: Normal execution.
- Open: Requests fail fast while the server is considered unhealthy.
- Half-open: Limited recovery testing.

A failure affecting one MCP server must not automatically open circuit breakers for other MCP servers.

The exact failure thresholds, recovery interval and retry backoff parameters are configurable implementation values.

Automatic retry of future state-changing operations will require separate idempotency safeguards and policy approval. V1 does not execute state-changing operations.

## 13. V1 Security Boundary

V1 is read-only.

MCP Registry classifies each tool operation as:

- READ_ONLY
- STATE_CHANGING

Tool Integration rejects all STATE_CHANGING operations during V1, even if the requesting agent definition includes that tool.

Guardrails defines the applicable security policies.

Tool Integration enforces those policies before execution.

Underlying infrastructure permissions provide an additional security boundary.

V2 controlled remediation, human approval and state-changing execution are outside the implementation scope of this change.

## 14. Audit and Operational Observability

### 14.1 Audit

Tool Integration retains invocation metadata, execution status and evidence references.

Audit information includes:

- Invocation ID.
- Incident ID.
- Task ID.
- Interaction ID.
- Authenticated agent ID.
- Tool name.
- MCP server.
- Start and completion timestamps.
- Execution outcome.
- Retry count.
- Relevant error category.
- Evidence references.

Complete request and response payloads are not unnecessarily retained.

Credentials, tokens and sensitive personal information MUST NOT be persisted in audit records.

No fixed audit retention period is established by this design.

### 14.2 Operational Metrics

Tool Integration exposes metrics for:

- Tool invocation count.
- Execution latency.
- Execution failure rate.
- MCP server availability.
- Connection pool utilization.
- Concurrent execution count.
- Queue depth and wait time.
- Retry count.
- Circuit-breaker state.
- Cache hit and miss rates.

### 14.3 Logs and Traces

Tool Integration emits structured logs and distributed traces.

Relevant identifiers are propagated to support investigation across:

Specialist Agent → Tool Integration → MCP Server → Target System.

### 14.4 Existing Observability Infrastructure

The existing platform observability infrastructure is reused:

- Prometheus for metrics.
- Grafana for visualization.
- Existing distributed tracing infrastructure for trace correlation.

Tool Integration does not introduce a separate monitoring stack.

Operational observability is a cross-cutting platform requirement. Each capability owns its instrumentation and follows the common platform standards.

## 15. Configuration

The following values are configurable:

- Cache TTL.
- Per-MCP-server connection limits.
- Connection idle timeout.
- Per-MCP-server concurrency limit.
- Global concurrency limit per replica.
- Queue capacity and queue-wait timeout.
- Per-attempt timeout.
- Overall invocation deadline.
- Retry count and backoff.
- Circuit-breaker thresholds and recovery interval.

Initial agreed V1 values:

- Cache TTL: 10 minutes.
- Maximum attempts: 4 total.
- Per-attempt timeout: 20 seconds.
- Overall invocation deadline: 60 seconds.

Connection, concurrency, queue and circuit-breaker capacity values will be determined through testing.

## 16. V1 Implementation Boundaries

V1 focuses on reliable, secure, read-only tool execution.

The design does not require:

- A centralized connection-pool service.
- Advanced dynamic scaling.
- Sophisticated scheduling algorithms.
- Distributed agent execution state.
- Tool catalogue administration inside Tool Integration.
- Automatic permission escalation.
- State-changing remediation execution.

Implementation should use established asynchronous execution and connection-management mechanisms rather than introducing a custom concurrency framework without a demonstrated need.
