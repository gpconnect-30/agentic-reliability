# MCP Registry Specification

## ADDED Requirements

### Requirement: Dedicated Registry Persistence

The system SHALL persist MCP server and tool catalogue information in a dedicated PostgreSQL database owned by the AI platform.

The registry SHALL be the authoritative source of MCP server and tool metadata. Other platform capabilities SHALL access this information through registry APIs rather than directly accessing its database.

#### Scenario: Persist discovered server metadata

- GIVEN an MCP server has been successfully discovered and authenticated
- WHEN the registry registers the server
- THEN its server metadata SHALL be persisted in the dedicated PostgreSQL database.

#### Scenario: Registry database isolation

- GIVEN the logistics application has its own database
- WHEN the AI platform initializes MCP Registry persistence
- THEN MCP Registry SHALL use its dedicated database without sharing the logistics application's database.

### Requirement: Kubernetes MCP Server Discovery

The system SHALL dynamically discover candidate MCP servers through Kubernetes Services.

Discovery SHALL use approved namespaces and designated Kubernetes labels to identify candidate services. Kubernetes labels SHALL NOT be treated as proof of server identity.

#### Scenario: Discover an eligible MCP server

- GIVEN a Kubernetes Service exists in an approved namespace
- AND it has the designated MCP server discovery labels
- WHEN the registry performs discovery
- THEN the service SHALL be identified as a candidate MCP server.

#### Scenario: Ignore an ineligible service

- GIVEN a Kubernetes Service does not satisfy the approved namespace and label criteria
- WHEN the registry performs discovery
- THEN the service SHALL NOT be registered as an MCP server.

#### Scenario: Detect service changes

- GIVEN a previously discovered MCP server Service is updated or removed
- WHEN Kubernetes discovery detects the change
- THEN the registry SHALL reconcile its stored server information and status.

### Requirement: MCP Server Identity Verification

The system SHALL authenticate each candidate MCP server using a verifiable workload identity before trusting its MCP metadata.

Communication SHALL be encrypted and authenticated. Certificate issuance and rotation SHALL be managed by the platform rather than manually by the application.

#### Scenario: Authenticate a discovered server

- GIVEN a candidate MCP server has been discovered
- WHEN the registry establishes communication with it
- THEN the registry SHALL verify its workload identity before accepting its metadata.

#### Scenario: Reject an untrusted server

- GIVEN the registry cannot verify the workload identity of a candidate MCP server
- WHEN the registry attempts to establish communication
- THEN the registry SHALL reject the server and SHALL NOT trust or publish its tool metadata.

#### Scenario: Certificate rotation

- GIVEN the platform rotates a workload certificate
- WHEN the MCP server presents its renewed identity
- THEN the registry SHALL continue to authenticate the server using the platform-supported identity mechanism.

### Requirement: Automatic MCP Tool Discovery

The system SHALL automatically discover tools exposed by authenticated MCP servers and retrieve their metadata and input schemas.

Manual entry of individual tool definitions SHALL NOT be required.

#### Scenario: Discover available tools

- GIVEN an MCP server has been authenticated
- WHEN the registry performs MCP tool discovery
- THEN the registry SHALL retrieve the tools exposed by that server and their associated metadata and input schemas.

#### Scenario: Persist discovered tool metadata

- GIVEN a tool has been successfully discovered and validated
- WHEN the registry processes its metadata
- THEN the tool definition and its association with the MCP server SHALL be persisted.

#### Scenario: MCP discovery failure

- GIVEN an MCP server is unavailable or returns invalid discovery information
- WHEN the registry attempts tool discovery
- THEN the registry SHALL record the failure without publishing unverified tool definitions.

### Requirement: Tool Metadata Validation and Approval

The system SHALL validate discovered tool metadata and SHALL require explicit approval before newly discovered tools become available to Tool Integration.

The registry SHALL maintain the approval state of each discovered tool.

#### Scenario: Newly discovered tool

- GIVEN a tool has been discovered and its metadata has passed validation
- WHEN the registry stores the new tool definition
- THEN the tool SHALL enter `PENDING_APPROVAL`.

#### Scenario: Approve a discovered tool

- GIVEN a tool is in `PENDING_APPROVAL`
- WHEN an authorized approver approves it
- THEN the registry SHALL mark the tool as approved and make it available through registry discovery APIs.

#### Scenario: Reject or withhold approval

- GIVEN a tool has not received approval
- WHEN Tool Integration requests available tools
- THEN the registry SHALL NOT publish that tool as available for runtime invocation.

#### Scenario: Invalid tool metadata

- GIVEN a discovered tool has an invalid or incomplete schema
- WHEN the registry validates the metadata
- THEN the tool SHALL NOT be published as an approved tool.

### Requirement: Tool Operation Classification

The system SHALL maintain an operation classification for every registered tool.

Supported classifications SHALL include `READ_ONLY` and `STATE_CHANGING`.

#### Scenario: Store operation classification

- GIVEN a tool has been discovered
- WHEN its metadata is registered
- THEN its operation classification SHALL be stored in the registry.

#### Scenario: Tool Integration retrieves classification

- GIVEN an approved tool is requested by Tool Integration
- WHEN the registry returns the tool definition
- THEN the response SHALL include its operation classification.

### Requirement: MCP Server Lifecycle and Status Management

The system SHALL maintain the lifecycle and availability status of each registered MCP server.

Supported server statuses SHALL include:

- `ACTIVE`
- `UNAVAILABLE`
- `DISABLED`
- `DEPRECATED`
- `DECOMMISSIONED`

#### Scenario: Active server

- GIVEN a registered MCP server is available and enabled
- WHEN its status is evaluated
- THEN its status SHALL be `ACTIVE`.

#### Scenario: Unavailable server

- GIVEN a registered MCP server cannot be reached or fails its availability check
- WHEN the registry detects the failure
- THEN its status SHALL be updated to `UNAVAILABLE`.

#### Scenario: Server becomes available again

- GIVEN a registered MCP server has status `UNAVAILABLE`
- WHEN the registry successfully verifies its availability again
- THEN its status SHALL return to `ACTIVE`, provided it has not been administratively disabled, deprecated or decommissioned.

#### Scenario: Administratively disabled server

- GIVEN an administrator disables a registered MCP server
- WHEN its status is updated
- THEN its status SHALL become `DISABLED` and it SHALL NOT be published as available for new tool invocations.

#### Scenario: Deprecated server

- GIVEN a registered MCP server is being phased out
- WHEN its status is changed to `DEPRECATED`
- THEN the registry SHALL retain its metadata and identify any configured replacement server, while allowing the existing transition policy to be respected.

#### Scenario: Decommissioned server

- GIVEN an MCP server is permanently retired
- WHEN its status is changed to `DECOMMISSIONED`
- THEN the registry SHALL prevent it from being published for new tool invocations and retain its record for at least 14 days.

### Requirement: Tool Lifecycle and Decommissioning

The system SHALL maintain the lifecycle of individual tool definitions independently from the lifecycle of their parent MCP servers.

A decommissioned tool SHALL NOT be published as available for new invocations.

#### Scenario: Decommission an individual tool

- GIVEN a registered tool is being retired
- WHEN its lifecycle status is changed to `DECOMMISSIONED`
- THEN the registry SHALL prevent it from being published for new invocations.

#### Scenario: Retain decommissioned tool metadata

- GIVEN a tool has been decommissioned
- WHEN fewer than 14 days have elapsed since decommissioning
- THEN its registry record and historical metadata SHALL be retained.

#### Scenario: Remove a decommissioned tool

- GIVEN a tool has been decommissioned
- AND at least 14 days have elapsed
- WHEN an authorized removal operation is performed
- THEN the registry MAY permanently remove its active catalogue record while preserving required historical audit references.

### Requirement: Registry API Access

The system SHALL expose APIs for authorized platform components to retrieve MCP server and tool catalogue information and for authorized management operations to update registry metadata and approval states.

Tool Integration SHALL be the runtime consumer of approved tool definitions.

#### Scenario: Retrieve approved tools

- GIVEN Tool Integration requests the available tool catalogue
- WHEN the registry processes the request
- THEN it SHALL return only eligible, approved tools with their server association, input schema and operation classification.

#### Scenario: Retrieve server metadata

- GIVEN an authorized platform component requests MCP server metadata
- WHEN the registry processes the request
- THEN it SHALL return the registered server information and current status.

#### Scenario: Unauthorized registry operation

- GIVEN a caller is not authorized to perform a registry management operation
- WHEN the caller attempts that operation
- THEN the registry SHALL reject the request.

### Requirement: Internal-Only Networking

The system SHALL support communication between MCP Registry, Tool Integration and MCP servers through internal Kubernetes networking.

MCP servers SHALL NOT require external Ingress exposure for platform communication.

#### Scenario: Internal MCP communication

- GIVEN MCP Registry or Tool Integration needs to communicate with an MCP server
- WHEN it resolves the server endpoint
- THEN communication SHALL use the internal Kubernetes Service endpoint.

#### Scenario: External exposure

- GIVEN an MCP server is deployed for platform use
- WHEN its networking resources are configured
- THEN the deployment SHALL NOT require an externally exposed Ingress endpoint.

### Requirement: Registry Change Auditability

The system SHALL record relevant registry management changes, including server registration, metadata changes, tool discovery, approval decisions, lifecycle changes and decommissioning.

Audit records SHALL identify the affected resource, action, actor where applicable, and timestamp.

#### Scenario: Record tool approval

- GIVEN an authorized approver approves a discovered tool
- WHEN the registry applies the approval
- THEN the registry SHALL record the approval action and its actor and timestamp.

#### Scenario: Record server decommissioning

- GIVEN an MCP server is decommissioned
- WHEN the registry changes its status
- THEN the registry SHALL record the lifecycle change and timestamp.
