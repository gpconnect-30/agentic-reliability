# MCP Registry — Implementation Tasks

## 1. Foundation and database

- [ ] Create MCP Registry application module.
- [ ] Configure dedicated PostgreSQL database for the AI platform.
- [ ] Configure database connectivity and environment-specific settings.
- [ ] Define MCP server persistence model.
- [ ] Define MCP tool persistence model.
- [ ] Define server and tool lifecycle fields.
- [ ] Implement database migrations.
- [ ] Add repository and persistence tests.
- [ ] Verify that MCP Registry is the only component directly accessing its database.

## 2. Kubernetes service discovery

- [ ] Configure Kubernetes API access for MCP Registry.
- [ ] Define approved namespace and discovery-label criteria.
- [ ] Implement Kubernetes Service discovery.
- [ ] Implement Service change detection and reconciliation.
- [ ] Resolve internal Kubernetes Service endpoints.
- [ ] Handle Service creation, updates and deletion.
- [ ] Configure minimum required Kubernetes RBAC permissions.
- [ ] Add discovery and reconciliation tests.

## 3. MCP server authentication

- [ ] Define the expected workload identity format.
- [ ] Integrate with the platform-supported workload identity mechanism.
- [ ] Implement MCP server identity verification.
- [ ] Establish authenticated and encrypted MCP communication.
- [ ] Handle certificate renewal and rotation through platform identity infrastructure.
- [ ] Reject servers whose identity cannot be verified.
- [ ] Add authentication and trust-boundary tests.

## 4. MCP server registration and metadata discovery

- [ ] Implement automatic server registration after successful discovery and authentication.
- [ ] Retrieve MCP server metadata.
- [ ] Implement MCP tool discovery.
- [ ] Retrieve tool descriptions and input schemas.
- [ ] Validate discovered tool metadata and schemas.
- [ ] Associate each tool with its parent MCP server.
- [ ] Persist discovered server and tool definitions.
- [ ] Handle repeated discovery without creating duplicate records.
- [ ] Handle changed tool metadata and schema updates.
- [ ] Add discovery and persistence integration tests.

## 5. Tool approval and publication

- [ ] Implement tool approval-state management.
- [ ] Set newly discovered tools to `PENDING_APPROVAL`.
- [ ] Implement authorized approval operations.
- [ ] Implement approved-tool catalogue retrieval APIs.
- [ ] Prevent unapproved tools from appearing in runtime catalogue responses.
- [ ] Persist tool operation classification (`READ_ONLY` / `STATE_CHANGING`).
- [ ] Add approval and publication tests.

## 6. MCP server status and lifecycle

- [ ] Implement supported server statuses.
- [ ] Implement availability observation and health-check mechanism.
- [ ] Persist last-seen and last-health-check timestamps.
- [ ] Implement transition to `UNAVAILABLE` when server availability fails.
- [ ] Implement recovery to `ACTIVE` when availability is restored and lifecycle permits it.
- [ ] Implement administrative `DISABLED` status.
- [ ] Implement `DEPRECATED` status and replacement-server association.
- [ ] Implement `DECOMMISSIONED` status.
- [ ] Ensure transient availability failures do not overwrite administrative lifecycle decisions.
- [ ] Add server lifecycle and availability tests.

## 7. Tool lifecycle and retention

- [ ] Implement independent tool lifecycle management.
- [ ] Implement tool decommissioning.
- [ ] Prevent decommissioned tools from being published for new invocations.
- [ ] Implement minimum 14-day retention for decommissioned tools.
- [ ] Implement minimum 14-day retention for decommissioned servers.
- [ ] Implement eligibility checks before permanent removal.
- [ ] Preserve required historical audit references after catalogue removal.
- [ ] Add lifecycle and retention tests.

## 8. Registry APIs and integration

- [ ] Implement MCP server metadata retrieval API.
- [ ] Implement approved tool catalogue retrieval API.
- [ ] Implement tool schema and operation-classification retrieval.
- [ ] Implement server status retrieval API.
- [ ] Implement authorized registry management APIs.
- [ ] Implement API authentication and authorization.
- [ ] Define and document API contracts for Tool Integration.
- [ ] Add API contract and integration tests.
- [ ] Verify that Agent Registry and Tool Integration do not access the registry database directly.

## 9. Audit and observability

- [ ] Implement registry management audit records.
- [ ] Record server discovery and registration events.
- [ ] Record tool discovery and metadata changes.
- [ ] Record approval and rejection decisions where applicable.
- [ ] Record server and tool lifecycle changes.
- [ ] Add structured logging and correlation identifiers.
- [ ] Add distributed tracing for discovery and registry API operations.
- [ ] Expose Prometheus metrics.
- [ ] Add Grafana dashboards for discovery, availability, approval and registry health.
- [ ] Add observability tests.

## 10. Reliability and security validation

- [ ] Test Kubernetes API unavailability and recovery.
- [ ] Test MCP server unavailability and recovery.
- [ ] Test invalid workload identity rejection.
- [ ] Test malformed MCP tool metadata and schemas.
- [ ] Test PostgreSQL failure and recovery.
- [ ] Test duplicate discovery and reconciliation.
- [ ] Test concurrent registry updates.
- [ ] Test unauthorized management operations.
- [ ] Test decommissioning and 14-day retention enforcement.
- [ ] Verify no external Ingress dependency.
- [ ] Verify Tool Integration receives only approved tool definitions.
- [ ] Verify registry failure does not result in untrusted tools being published.
