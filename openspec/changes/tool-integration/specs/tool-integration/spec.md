# Tool Integration

## ADDED Requirements

### Requirement: Centralized Tool Invocation

The system MUST provide a centralized tool invocation interface for specialist agents.

Specialist agents MUST request tool execution through Tool Integration rather than directly accessing Agent Registry, MCP Registry or MCP servers.

Tool Integration MUST return the execution result or a structured error to the requesting agent.

#### Scenario: Agent requests tool execution

- WHEN an authenticated specialist agent requests an approved tool
- THEN Tool Integration MUST process the request
- AND return the execution result or an appropriate error.

#### Scenario: Agent attempts direct registry or MCP access

- WHEN an agent attempts to bypass Tool Integration for managed tool execution
- THEN the platform MUST enforce the configured access boundary.

### Requirement: Agent Permission Discovery and Authorization

Tool Integration MUST retrieve permitted tool references from Agent Registry.

Tool Integration MUST authenticate the requesting agent and MUST derive its identity from authenticated execution credentials rather than trusting an agent ID supplied in the request.

Tool Integration MUST authorize every tool invocation against the agent's approved permissions and applicable security policies.

Unauthorized tool invocations MUST be rejected before execution.

The system MUST fail closed when required authorization cannot be established.

#### Scenario: Authorized agent invokes a permitted tool

- WHEN an authenticated agent requests a tool included in its approved permissions
- THEN Tool Integration MUST allow the request to proceed to the remaining validation and execution stages.

#### Scenario: Agent requests an unauthorized tool

- WHEN an authenticated agent requests a tool not included in its approved permissions
- THEN Tool Integration MUST reject the invocation
- AND MUST return an authorization error.

#### Scenario: Agent identity cannot be authenticated

- WHEN Tool Integration cannot authenticate the requesting agent
- THEN the invocation MUST be rejected
- AND no tool execution MUST occur.

#### Scenario: Authorization cannot be established

- WHEN current authorization cannot be established because required permission information is unavailable, expired or invalidated
- THEN Tool Integration MUST fail closed
- AND MUST NOT execute the tool.

### Requirement: Registry Metadata Caching

Tool Integration MUST cache agent permission references, MCP tool definitions, input schemas and MCP server metadata using a configurable cache TTL.

The initial V1 cache TTL MUST be 10 minutes.

Tool Integration MUST immediately invalidate the affected agent permission cache when it receives a permission-change notification from Agent Registry.

The cache TTL MUST provide a fallback when permission invalidation notifications are missed.

Tool Integration MUST NOT use invalidated or expired authorization information to authorize an invocation.

#### Scenario: Registry information is cached

- WHEN Tool Integration retrieves permission information or tool metadata from a registry
- THEN it MUST cache the retrieved information according to the configured TTL.

#### Scenario: Agent permissions change

- WHEN Agent Registry reports a change to an agent's permitted tools
- THEN Tool Integration MUST immediately invalidate the affected permission cache entry.

#### Scenario: Permission invalidation notification is missed

- WHEN a permission invalidation notification is not received
- THEN the cached permission information MUST expire according to the configured TTL
- AND Tool Integration MUST retrieve updated permission information before authorizing subsequent invocations.

### Requirement: MCP Tool Discovery

Tool Integration MUST retrieve tool definitions, input schemas, operation classifications and MCP server connection metadata from MCP Registry.

Tool Integration MUST use registered tool definitions rather than hardcoding tool-specific implementations into specialist agents.

The system MUST support adding or updating registered tools without requiring changes to specialist-agent implementations.

#### Scenario: Discover a permitted tool

- WHEN an agent requests a tool
- THEN Tool Integration MUST retrieve the corresponding tool definition and connection metadata from MCP Registry or a valid cache entry.

#### Scenario: Tool metadata is unavailable

- WHEN the requested tool cannot be found in MCP Registry or valid cached metadata
- THEN Tool Integration MUST reject the invocation
- AND return an appropriate tool-unavailable error.

### Requirement: Tool Input Validation and Invocation Contract

Tool Integration MUST validate tool arguments against the input schema obtained from MCP Registry before executing the tool.

Tool Integration MUST maintain a common invocation contract across registered MCP tools.

Each invocation MUST contain the relevant incident ID, task ID, interaction ID, invocation ID, tool name and tool arguments.

The authenticated agent identity MUST be associated with the invocation context.

#### Scenario: Valid tool arguments

- WHEN an invocation contains arguments that satisfy the registered input schema
- THEN Tool Integration MUST allow the request to proceed.

#### Scenario: Invalid tool arguments

- WHEN an invocation contains missing, invalid or incorrectly typed arguments
- THEN Tool Integration MUST reject the invocation
- AND return a schema validation error without executing the tool.

#### Scenario: Invocation context is created

- WHEN Tool Integration accepts a tool invocation
- THEN it MUST establish an independent invocation context containing the required identifiers and execution information.

### Requirement: MCP Communication and Connection Management

Tool Integration MUST communicate with independently deployed MCP servers using Streamable HTTP.

Tool Integration MUST establish connections on demand and reuse available connections for subsequent tool invocations.

Tool Integration MUST maintain an independent connection pool within each Tool Integration replica.

Connection limits and idle connection timeouts MUST be configurable per MCP server.

Connection management MUST NOT depend on an incident's lifecycle.

#### Scenario: First invocation requires an MCP connection

- WHEN a tool invocation requires a connection to an MCP server and no reusable connection is available
- THEN Tool Integration MUST establish the required connection on demand.

#### Scenario: Reusable connection is available

- WHEN a valid reusable connection to the required MCP server exists
- THEN Tool Integration MUST reuse it rather than unnecessarily establishing another connection.

#### Scenario: Connection becomes idle

- WHEN an MCP connection remains idle beyond its configured timeout
- THEN Tool Integration MUST release or close the idle connection according to the connection-management policy.

#### Scenario: One Tool Integration replica restarts

- WHEN a Tool Integration replica restarts
- THEN its local connection pool MAY be recreated independently
- AND other replicas MUST NOT depend on that replica's connection-pool state.

### Requirement: Independent Tool Invocation Execution

Every tool invocation MUST have an independent execution context.

The execution context MUST include incident ID, task ID, interaction ID, authenticated agent ID, invocation ID, execution status, timeout information and cancellation state.

The result, error, timeout or cancellation of one invocation MUST NOT corrupt or terminate unrelated invocations.

Tool Integration MUST correlate each response with its originating invocation.

#### Scenario: Multiple incidents execute tools concurrently

- WHEN multiple incidents initiate tool invocations simultaneously
- THEN each invocation MUST maintain its own execution context
- AND each result MUST be returned to its originating requesting agent.

#### Scenario: Responses arrive out of order

- WHEN concurrent tool invocations complete in a different order from their submission
- THEN Tool Integration MUST correlate each response using its invocation context
- AND return each result to the correct requester.

#### Scenario: One invocation times out or is cancelled

- WHEN an individual invocation reaches its timeout or is cancelled
- THEN only that invocation MUST be terminated
- AND unrelated invocations MUST continue independently.

### Requirement: Concurrency Control and Overload Protection

Tool Integration MUST support configurable concurrent execution limits per MCP server.

Tool Integration MUST support a configurable global concurrency ceiling per Tool Integration replica.

Tool Integration MUST use bounded request queues to manage requests that cannot immediately execute within the configured limits.

Tool Integration MUST reject requests when applicable queue or capacity limits are exceeded.

#### Scenario: Per-server concurrency limit is reached

- WHEN concurrent requests reach the configured limit for an MCP server
- THEN additional requests MUST wait in the bounded queue until execution capacity becomes available.

#### Scenario: Queue capacity is exhausted

- WHEN the configured queue capacity is exceeded
- THEN Tool Integration MUST reject the excess request with an overload error.

#### Scenario: Global concurrency limit is reached

- WHEN a Tool Integration replica reaches its global concurrency ceiling
- THEN additional requests MUST be constrained by the configured capacity policy.

#### Scenario: One MCP server is overloaded

- WHEN one MCP server reaches its configured concurrency limit
- THEN requests to other MCP servers MUST remain independently eligible for execution, subject to global capacity.

### Requirement: Tool Execution Timeout and Retry Handling

Tool Integration MUST enforce configurable tool execution timeouts and retry policies.

The initial V1 policy MUST allow a maximum of four total attempts, including the initial attempt.

The initial V1 per-attempt timeout MUST be 20 seconds.

The initial V1 overall invocation deadline MUST be 60 seconds.

Retries MUST use exponential backoff.

Only retryable transient failures MUST trigger automatic retries.

Authorization and input validation failures MUST NOT be retried.

#### Scenario: Retryable failure occurs

- WHEN a tool invocation encounters a retryable transient failure
- THEN Tool Integration MUST retry according to the configured retry policy
- AND MUST retain the original invocation context.

#### Scenario: Maximum attempts are exhausted

- WHEN all four attempts are exhausted
- THEN Tool Integration MUST stop retrying
- AND return an execution failure to the requesting agent.

#### Scenario: Overall invocation deadline expires

- WHEN the overall execution deadline is reached
- THEN Tool Integration MUST stop further attempts
- AND return a timeout error.

#### Scenario: Non-retryable failure occurs

- WHEN an authorization or input validation failure occurs
- THEN Tool Integration MUST return the error without retrying.

### Requirement: MCP Server Circuit Breaker

Tool Integration MUST support circuit breakers independently for each MCP server.

The circuit breaker MUST prevent repeated requests to an MCP server when its configured failure threshold is reached.

The circuit breaker MUST support recovery testing before normal execution resumes.

A circuit breaker for one MCP server MUST NOT automatically prevent invocations against unrelated MCP servers.

#### Scenario: MCP server repeatedly fails

- WHEN an MCP server reaches its configured circuit-breaker failure threshold
- THEN Tool Integration MUST open the circuit for that server
- AND reject or fail fast subsequent requests according to the circuit-breaker policy.

#### Scenario: MCP server recovery is tested

- WHEN the configured recovery period expires
- THEN Tool Integration MUST permit limited recovery testing.

#### Scenario: MCP server recovers

- WHEN recovery testing succeeds
- THEN Tool Integration MUST return the circuit to its normal operating state.

### Requirement: V1 Read-Only Execution Enforcement

Tool Integration MUST enforce the V1 read-only execution boundary.

MCP Registry tool definitions MUST identify whether an operation is READ_ONLY or STATE_CHANGING.

Tool Integration MUST reject STATE_CHANGING operations during V1 regardless of the requesting agent's registered tool permissions.

Applicable Guardrails policies MUST be enforced before tool execution.

#### Scenario: V1 agent requests a read-only tool

- WHEN an authenticated and authorized agent requests a READ_ONLY operation
- THEN Tool Integration MUST allow the operation to proceed through normal validation and execution.

#### Scenario: V1 agent requests a state-changing tool

- WHEN an agent requests a STATE_CHANGING operation during V1
- THEN Tool Integration MUST reject the invocation
- AND MUST NOT execute the operation, even if the agent definition includes the tool.

### Requirement: Tool Invocation Audit

Tool Integration MUST retain non-sensitive invocation metadata, execution status and relevant evidence references.

Audit records MUST include the invocation ID, incident ID, task ID, interaction ID, authenticated agent ID, tool name, MCP server, timestamps, execution status, retry information and relevant error category.

Tool Integration MUST NOT unnecessarily retain complete tool request and response payloads.

Credentials, access tokens, passwords and sensitive personal information MUST NOT be persisted in invocation audit records.

#### Scenario: Successful tool invocation is recorded

- WHEN a tool invocation completes successfully
- THEN Tool Integration MUST record its metadata, execution status and relevant evidence references.

#### Scenario: Failed tool invocation is recorded

- WHEN a tool invocation fails, times out or is rejected
- THEN Tool Integration MUST record the outcome and relevant error information.

### Requirement: Operational Observability

Tool Integration MUST expose operational metrics, logs and traces through the platform's existing observability infrastructure.

Operational telemetry MUST support monitoring tool execution, MCP server health, connection management, concurrency, queueing, retries, circuit breakers and cache behaviour.

Tool Integration MUST support correlation of tool execution telemetry using the relevant invocation and investigation identifiers.

#### Scenario: Tool execution is monitored

- WHEN a tool invocation is processed
- THEN Tool Integration MUST emit appropriate operational telemetry.

#### Scenario: MCP server becomes unhealthy

- WHEN an MCP server experiences availability or execution failures
- THEN Tool Integration MUST expose the relevant health and failure information through operational telemetry.

#### Scenario: Invocation failure is investigated

- WHEN an operator investigates a failed tool invocation
- THEN the available telemetry MUST support tracing the invocation across Tool Integration and the MCP server.
