# Tool Integration

## Why

Specialist agents need a secure, reliable and standardized mechanism to discover and execute approved tools during incident investigations.

Without a centralized integration capability, individual agents would need to manage tool discovery, registry communication, authentication, authorization, MCP connections, invocation and failure handling independently.

This would introduce duplicated logic, inconsistent security enforcement and tight coupling between agents and tool infrastructure.

Tool Integration provides a centralized runtime execution boundary between specialist agents and MCP servers.

## What Changes

Introduce a Tool Integration capability that:

- Provides a common tool invocation interface for specialist agents.
- Retrieves agent-specific permitted tool references from Agent Registry.
- Retrieves tool definitions, input schemas and MCP server connection metadata from MCP Registry.
- Caches registry information using a configurable 10-minute TTL.
- Invalidates permission cache entries immediately when Agent Registry reports permission changes.
- Authenticates the requesting agent and enforces authorization before tool execution.
- Validates tool arguments against registered input schemas.
- Communicates with independently deployed MCP servers using Streamable HTTP.
- Establishes MCP connections on demand and reuses available connections.
- Maintains independent connection pools within each Tool Integration replica.
- Supports concurrent tool execution with per-server and global concurrency limits.
- Provides bounded queues, timeout handling, retries, circuit breakers and failure isolation.
- Enforces the V1 read-only execution boundary.
- Records invocation metadata, execution outcomes and evidence references.
- Exposes operational metrics, logs and traces through the existing observability infrastructure.

## Scope

### In Scope — V1

- Centralized tool discovery and invocation.
- Agent Registry and MCP Registry integration.
- Permission and tool metadata caching.
- Permission-change event handling and cache invalidation.
- Authenticated agent identity and execution-time authorization.
- Tool input schema validation.
- Streamable HTTP communication with Kubernetes-hosted MCP servers.
- On-demand connection establishment and reuse.
- Per-replica connection management.
- Independent invocation contexts.
- Per-MCP-server and global concurrency controls.
- Bounded request queues and overload protection.
- Configurable retries, timeouts and circuit breakers.
- Read-only tool execution enforcement.
- Invocation audit and operational observability.

### Out of Scope — V1

- MCP tool catalogue management and lifecycle administration, owned by MCP Registry.
- Agent definition management and permission assignment, owned by Agent Registry.
- Automatic agent permission escalation or temporary tool access.
- Agent-to-agent communication.
- Context retrieval, filtering and summarization, owned by Context Engineering.
- State-changing tool execution and automated remediation.
- Human approval workflow implementation for remediation.
- Sophisticated dynamic connection-pool scaling and advanced scheduling mechanisms.

## Impact

Tool Integration depends on:

- **Agent Registry:** Source of approved agent-specific tool permissions.
- **MCP Registry:** Source of tool definitions, schemas, operation classifications and server connection metadata.
- **Guardrails:** Source of applicable security and execution policies.
- **Existing observability infrastructure:** Prometheus, Grafana and distributed tracing.

Tool Integration provides the common execution boundary used by specialist agents without requiring them to manage registry access or MCP connections directly.

MCP servers remain independently deployable and maintainable services.
