# MCP Registry

## Summary

Introduce a centralized, database-backed MCP Registry to dynamically discover, register, validate, manage and publish MCP servers and their available tools.

The registry will use Kubernetes service discovery to identify eligible MCP servers, authenticate their workload identities, discover their tools and schemas, and persist catalogue metadata in a dedicated PostgreSQL database owned by the AI platform.

Newly discovered tools must pass an approval process before becoming available to Tool Integration.

## Motivation

The AI platform requires a reliable source of truth for MCP servers and tools.

Without a centralized registry:

- Tool definitions and server metadata may become duplicated across components.
- Agents and Tool Integration may become coupled to individual MCP server configurations.
- Tool discovery and lifecycle management become difficult as the platform grows.
- Unverified MCP servers or tools could enter the execution environment.

MCP Registry provides centralized catalogue ownership while keeping runtime execution responsibilities separate.

## Scope

### In scope

- Dedicated PostgreSQL persistence.
- Dynamic MCP server discovery through Kubernetes Services.
- Kubernetes namespace and label-based candidate filtering.
- MCP server workload identity verification.
- MCP server metadata registration and lifecycle management.
- Automatic MCP tool and input-schema discovery.
- Tool metadata validation and persistence.
- Approval workflow for newly discovered tools.
- MCP server availability and status management.
- Server and tool decommissioning with a minimum 14-day retention period.
- Registry APIs for discovery, lookup, registration and metadata management.
- Internal-only Kubernetes networking.
- Auditability of registry changes.

### Out of scope

- Runtime tool execution and invocation.
- Agent-specific tool permissions.
- Agent definition and lifecycle management.
- MCP connection pooling and invocation retries.
- Agent-to-agent communication.
- Context engineering and telemetry processing.
- MCP server implementation.
- External Ingress exposure.
- Registry administration UI.

## Architectural boundaries

- MCP Registry owns the complete MCP server and tool catalogue.
- Agent Registry owns agent-specific permitted tool references.
- Tool Integration consumes MCP Registry metadata and executes approved tools.
- Guardrails owns broader platform security policies.
- Tool Integration enforces relevant policies at runtime.

## Expected outcome

The platform can discover an eligible MCP server automatically, authenticate it, retrieve its available tools, persist their metadata, and publish only approved tools to Tool Integration.
