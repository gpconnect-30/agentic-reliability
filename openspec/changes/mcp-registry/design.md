# MCP Registry — Technical Design

## 1. Purpose

MCP Registry is the centralized catalogue and lifecycle-management capability for MCP servers and their tools.

It provides a trusted source of metadata to Tool Integration without taking responsibility for runtime tool execution.

## 2. Architecture and ownership

### Component responsibilities

| Component          | Responsibility                                                                                                      |
| ------------------ | ------------------------------------------------------------------------------------------------------------------- |
| MCP Registry       | Server discovery, authentication verification, tool discovery, catalogue persistence, approval and lifecycle status |
| PostgreSQL         | Persistent MCP server and tool catalogue                                                                            |
| Kubernetes API     | Discovery of eligible Services and their changes                                                                    |
| MCP Servers        | Expose tools and their metadata through MCP                                                                         |
| Tool Integration   | Consume approved tool metadata and execute tool invocations                                                         |
| Agent Registry     | Maintain agent-specific permitted tool references                                                                   |
| Guardrails         | Define broader platform security policies                                                                           |
| Prometheus/Grafana | Operational metrics and dashboards                                                                                  |

MCP Registry SHALL NOT maintain agent-specific permissions or execute tools.

## 3. High-level architecture

```mermaid
flowchart TB
    subgraph K8S["AI Platform Kubernetes Cluster"]
        KAPI["Kubernetes API"]
        REG["MCP Registry"]
        DB[("Dedicated PostgreSQL")]
        TI["Tool Integration"]

        subgraph SERVERS["MCP Servers"]
            P["Prometheus MCP"]
            K["Kubernetes MCP"]
            G["Grafana MCP"]
        end

        KAPI -->|"Service discovery"| REG
        REG <-->|"Registry persistence"| DB
        REG -->|"Authenticated MCP discovery"| P
        REG -->|"Authenticated MCP discovery"| K
        REG -->|"Authenticated MCP discovery"| G

        TI -->|"Retrieve approved tool definitions"| REG
        TI -->|"Runtime invocation"| P
        TI -->|"Runtime invocation"| K
        TI -->|"Runtime invocation"| G
    end

    AR["Agent Registry"] -.->|"Agent-specific permissions"| TI
```

## 4. Dynamic server discovery

### Discovery mechanism

MCP Registry uses Kubernetes Service discovery to identify candidate MCP servers.

Discovery criteria:

- Service belongs to an approved namespace.
- Service carries designated MCP discovery labels.
- Service exposes the expected internal endpoint information.

The registry observes Kubernetes Service creation, updates and deletion, and reconciles its catalogue accordingly.

### Important distinction

Kubernetes labels identify candidate services. They do not establish trust.

A candidate server must successfully authenticate before its MCP metadata can be trusted.

### Discovery lifecycle

1. Kubernetes Service is created or updated.
2. Registry identifies the Service using namespace and label criteria.
3. Registry resolves its internal Service endpoint.
4. Registry verifies the server's workload identity.
5. Registry establishes secure MCP communication.
6. Registry retrieves server and tool metadata.
7. Registry validates the discovered metadata.
8. Tool definitions are persisted in PostgreSQL.
9. New tools enter `PENDING_APPROVAL`.
10. Approved tools become available to Tool Integration.

## 5. Server authentication and trust

MCP Registry SHALL verify server workload identity before trusting discovered metadata.

### Security principles

- Workload identity is the basis for server authentication.
- Communication is encrypted and authenticated.
- Certificate issuance and rotation are managed by the Kubernetes platform or approved identity infrastructure.
- Service-mesh mTLS is a possible implementation, not a mandatory V1 dependency.
- Registry SHALL fail closed when server identity cannot be verified.

### Candidate identification versus authentication

| Mechanism                             | Purpose                                        |
| ------------------------------------- | ---------------------------------------------- |
| Kubernetes namespace and labels       | Identify candidate MCP servers                 |
| Workload identity                     | Verify the actual server identity              |
| Encrypted authenticated communication | Protect communication and establish peer trust |

## 6. Registry data model

The initial logical data model contains two primary catalogue entities.

### MCP Server

| Field                   | Purpose                                      |
| ----------------------- | -------------------------------------------- |
| server_id               | Stable unique identifier                     |
| server_name             | Human-readable server name                   |
| namespace               | Kubernetes namespace                         |
| service_name            | Kubernetes Service name                      |
| endpoint                | Internal MCP endpoint                        |
| workload_identity       | Expected authenticated identity              |
| status                  | Current server lifecycle/availability status |
| discovered_at           | Initial discovery timestamp                  |
| last_seen_at            | Last successful availability observation     |
| last_health_check_at    | Last availability check                      |
| replacement_server_id   | Optional replacement server reference        |
| created_at / updated_at | Record timestamps                            |

### MCP Tool

| Field            | Purpose                         |
| ---------------- | ------------------------------- |
| tool_id          | Stable registry identifier      |
| server_id        | Parent MCP server reference     |
| tool_name        | MCP tool name                   |
| description      | Tool description                |
| input_schema     | Discovered input schema         |
| operation_type   | `READ_ONLY` or `STATE_CHANGING` |
| approval_status  | `PENDING_APPROVAL` or approved  |
| lifecycle_status | Current tool lifecycle state    |
| discovered_at    | Initial discovery timestamp     |
| updated_at       | Last metadata update            |

The data model is logical; physical table design, indexes and migration strategy are implementation tasks.

## 7. Lifecycle management

### MCP server status

| Status         | Meaning                                                      |
| -------------- | ------------------------------------------------------------ |
| ACTIVE         | Registered and available                                     |
| UNAVAILABLE    | Registered but currently unreachable or unhealthy            |
| DISABLED       | Administratively disabled; not available for new invocations |
| DEPRECATED     | Being phased out; replacement may be configured              |
| DECOMMISSIONED | Permanently retired; retained for at least 14 days           |

Availability status and administrative lifecycle status must be handled carefully. A transient health failure must not overwrite an administrative disablement or decommissioning decision.

### Tool lifecycle

Tool approval and tool lifecycle are separate concepts.

- Newly discovered tools require approval.
- Approved tools can be published to Tool Integration.
- Decommissioned tools are excluded from new tool discovery responses.
- Decommissioned server and tool records are retained for at least 14 days before permanent removal is permitted.

### Replacement association

Deprecated servers may reference a replacement server through `replacement_server_id`.

The registry records the relationship; it does not automatically migrate active invocations or change agent permissions.

## 8. Availability management

MCP Registry owns the server's registered availability status.

The registry maintains:

- Current server status.
- Last successful availability observation.
- Last health-check timestamp.
- Relevant discovery or health-check failure information.

A configurable health-check/reconciliation mechanism determines whether a server remains available.

The precise interval and probing mechanism are implementation-level configuration decisions.

### Ownership boundary

- MCP Registry maintains server availability status.
- Tool Integration manages invocation failures and its own circuit-breaker state.
- Prometheus/Grafana expose operational metrics.

Registry availability and Tool Integration circuit-breaker state are separate concerns.

## 9. Tool discovery and approval

MCP Registry discovers tool definitions and input schemas directly from authenticated MCP servers.

### Tool metadata processing

1. Retrieve discovered tool metadata.
2. Validate required metadata and input schema.
3. Associate the tool with its parent server.
4. Determine or validate its operation classification.
5. Persist the definition.
6. Set approval status to `PENDING_APPROVAL`.
7. Expose it to authorized reviewers through registry management APIs.
8. Publish it to Tool Integration only after approval.

### Operation classification

Every registered tool is classified as:

- `READ_ONLY`
- `STATE_CHANGING`

Tool Integration uses this metadata to enforce V1's read-only execution policy.

MCP Registry stores the classification; it does not enforce runtime invocation policy.

## 10. API boundary

MCP Registry exposes two broad API responsibilities.

### Catalogue APIs

- Retrieve eligible MCP server metadata.
- Retrieve approved tool definitions.
- Retrieve tool schemas and operation classifications.
- Retrieve server status.

### Management APIs

- Apply authorized tool approval decisions.
- Update permitted server lifecycle states.
- Update permitted tool lifecycle states.
- Decommission and remove eligible records.
- Retrieve registry management history.

No administration UI is required in V1.

The API contract, authentication and authorization details will be defined during implementation within the platform's security standards.

## 11. Networking and deployment

- MCP Registry is deployed inside the AI platform Kubernetes cluster.
- MCP servers are independently deployed Kubernetes workloads.
- Internal Kubernetes Services and DNS provide connectivity.
- No Ingress is required for registry-to-server or Tool Integration-to-server communication.
- MCP servers are not externally exposed for platform communication.
- MCP Registry has the minimum Kubernetes API permissions required for Service discovery and reconciliation.

## 12. Failure handling

| Failure                    | Expected behaviour                                                            |
| -------------------------- | ----------------------------------------------------------------------------- |
| Kubernetes API unavailable | Preserve existing registry records; resume reconciliation when access returns |
| MCP server unreachable     | Mark availability as `UNAVAILABLE` when confirmed by health checks            |
| Workload identity invalid  | Reject the server and do not trust discovered metadata                        |
| MCP discovery fails        | Preserve existing valid metadata; record discovery failure                    |
| Invalid tool schema        | Do not publish the invalid tool                                               |
| PostgreSQL unavailable     | Do not report successful persistence; recover through retry/reconciliation    |
| Tool approval unavailable  | Keep tool unpublished until approval is recorded                              |

The registry must avoid deleting previously valid catalogue information merely because a temporary discovery or connectivity failure occurs.

## 13. Observability and audit

Reuse the platform's existing Prometheus, Grafana, structured logging and distributed tracing infrastructure.

Monitor:

- Discovery attempts and failures.
- Number of registered MCP servers.
- Server availability and health-check failures.
- Tool discovery counts and failures.
- Pending and approved tool counts.
- Authentication failures.
- Registry API latency and error rates.
- Database availability and persistence failures.
- Decommissioning and retention operations.

Registry management changes must be auditable, including the actor and timestamp where applicable.

## 14. Implementation boundaries

MCP Registry implementation SHALL focus on:

- Kubernetes Service discovery.
- Workload identity verification.
- MCP tool discovery and schema validation.
- PostgreSQL persistence.
- Tool approval and publication.
- Server status and lifecycle management.
- Registry APIs and observability.

It SHALL NOT introduce:

- Runtime tool execution.
- Agent-specific authorization logic.
- Connection pools.
- Tool invocation retries or circuit breakers.
- A service mesh dependency solely for registry functionality.
- An administration UI.
