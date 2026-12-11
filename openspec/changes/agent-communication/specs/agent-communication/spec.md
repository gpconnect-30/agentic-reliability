# Agent Communication

## ADDED Requirements

### Requirement: Direct Agent-to-Agent Communication

The system MUST support direct point-to-point communication between specialist agents when one specialist requires information or assistance from another specialist.

The system MUST NOT require the Supervisor Agent to coordinate every specialist-to-specialist interaction.

The system MUST NOT introduce a general broadcast mechanism.

#### Scenario: Specialist requests information from another specialist

- WHEN a specialist requires information from another specialist
- THEN it MUST be able to send a direct request to the target specialist through Agent Communication
- AND the request MUST retain its incident and task context.

#### Scenario: Specialist receives a direct request

- WHEN a specialist receives an authorized request from another specialist
- THEN it MUST process the request and return its response to the requesting specialist.

### Requirement: Asynchronous Agent Messaging

The system MUST support asynchronous communication between specialist agents so that a requesting agent does not need to block its execution while waiting for another agent's response.

#### Scenario: Requesting specialist continues its work

- WHEN a specialist sends a request to another specialist
- THEN it MUST be able to continue its own investigation while awaiting the response.

#### Scenario: Response becomes available

- WHEN the receiving specialist completes the requested work
- THEN the response MUST be delivered to the requesting specialist using the associated interaction identifier.

### Requirement: Interaction Tracking

The system MUST assign a unique interaction ID to every logical agent-to-agent request.

The same interaction ID MUST be used across retries and the corresponding response.

The system MUST distinguish an interaction ID from a task ID. A task ID identifies the broader investigation task, while an interaction ID identifies a specific communication exchange within that task.

#### Scenario: New interaction is created

- WHEN a specialist initiates a new request
- THEN the system MUST assign a unique interaction ID
- AND associate it with the relevant incident ID and task ID.

#### Scenario: Interaction is retried

- WHEN the same logical request is retried
- THEN the system MUST retain the original interaction ID
- AND MUST NOT treat the retry as a new logical interaction.

### Requirement: Standardized Message Contracts

The system MUST use a standardized request and response contract for agent-to-agent communication.

A request MUST contain the interaction ID, sender agent ID, receiver agent ID, incident ID, task ID, and requested information or request payload.

A response MUST contain the interaction ID, responder agent ID, response status, findings, and supporting evidence references. Errors MUST be included when applicable.

#### Scenario: Agent sends a request

- WHEN a specialist sends a request to another specialist
- THEN the request MUST contain the required interaction and investigation identifiers
- AND the receiving specialist MUST be able to identify the sender, intended recipient, and requested information.

#### Scenario: Agent returns a response

- WHEN a specialist responds to a request
- THEN the response MUST reference the original interaction ID
- AND include its response status and relevant findings or error information.

### Requirement: Reliable Message Delivery

The system MUST support at-least-once message delivery.

The system MUST support acknowledgements, duplicate detection, and idempotent processing to prevent retries from causing duplicate execution.

The system MUST support configurable timeouts, bounded retries, and retry backoff.

A delivery acknowledgement MUST NOT be treated as confirmation that the receiving specialist has completed the requested work.

When delivery retries are exhausted, the system MUST notify the requesting specialist and the Supervisor Agent.

#### Scenario: Message delivery is acknowledged

- WHEN a receiving specialist acknowledges a message
- THEN the system MUST record the delivery acknowledgement
- AND MUST distinguish delivery acknowledgement from completion of the requested work.

#### Scenario: Message delivery fails

- WHEN a message cannot be delivered
- THEN the system MUST retry delivery according to the configured retry policy
- AND MUST retain the same interaction ID across retries.

#### Scenario: Delivery retries are exhausted

- WHEN the configured delivery retries are exhausted
- THEN the system MUST notify the requesting specialist and the Supervisor Agent
- AND the requesting specialist MUST be able to determine how to proceed.

#### Scenario: Duplicate message is received

- WHEN a previously processed message is received again because of at-least-once delivery
- THEN the system MUST detect the duplicate
- AND MUST prevent duplicate execution of the same logical request.

### Requirement: Agent Authentication and Authorization

The system MUST authenticate every agent participating in an interaction.

The system MUST NOT treat an agent ID, agent name, or endpoint as proof of identity or authorization.

The system MUST authorize each communication request using the authenticated sender identity, target agent, task and incident context, and applicable security policy.

Authorization MUST be policy-based and evaluated dynamically rather than relying on a hardcoded agent-to-agent permission matrix.

The system MUST deny requests from unknown or unauthorized agents by default.

The Agent Registry MUST remain responsible for approved agent definitions and MUST NOT be treated as the authentication or authorization mechanism.

#### Scenario: Authenticated agent sends an authorized request

- WHEN an authenticated agent sends a request that is permitted by the applicable security policy
- THEN the system MUST allow the request to proceed.

#### Scenario: Unknown or unauthorized agent sends a request

- WHEN an agent cannot be authenticated or the request is not authorized
- THEN the system MUST reject the request
- AND MUST NOT process it.

#### Scenario: Authorization depends on request context

- WHEN an authenticated agent sends a request
- THEN the system MUST evaluate authorization using the applicable agent identities, task and incident context, and security policy
- AND MUST NOT rely solely on the agent's registered identity.

### Requirement: Agent Health Monitoring

The system MUST support specialist-agent health monitoring through heartbeat messages.

The system MUST track agent availability using heartbeat information and last-seen status.

The system MUST detect when a specialist becomes unhealthy or unavailable and notify the Supervisor Agent.

Agent Communication MUST report health status and MUST NOT independently replace or instantiate specialist agents. The Supervisor Agent decides what action to take.

#### Scenario: Specialist reports its health

- WHEN a specialist sends a heartbeat
- THEN the system MUST update its last-seen information and availability status.

#### Scenario: Specialist becomes unresponsive

- WHEN a specialist fails to send heartbeats within the configured threshold
- THEN the system MUST identify the specialist as potentially unhealthy or unavailable
- AND notify the Supervisor Agent.

#### Scenario: Supervisor responds to an unhealthy specialist

- WHEN the Supervisor Agent receives an unhealthy-agent notification
- THEN it MUST be able to decide how the investigation should proceed
- AND Agent Communication MUST NOT independently replace the specialist.

### Requirement: Interaction Audit and Persistence

The system MUST retain non-sensitive request and response information for agent interactions.

The audit record MUST include the interaction ID, sender and receiver agent IDs, timestamps, and delivery and retry status.

The system MUST support a 90-day retention period for interaction audit information.

The system MUST NOT persist credentials, access tokens, passwords, or sensitive personal information in interaction audit records.

The system MUST protect retained interaction information through appropriate access controls and encryption.

The system SHOULD retain evidence references rather than unnecessarily duplicating large telemetry payloads.

#### Scenario: Interaction is recorded

- WHEN an agent interaction is initiated and processed
- THEN the system MUST retain the relevant non-sensitive request and response information
- AND record its interaction ID, participating agents, timestamps, and delivery status.

#### Scenario: Sensitive information is present

- WHEN an interaction contains credentials, access tokens, passwords, or sensitive personal information
- THEN the system MUST NOT persist that sensitive information in the interaction audit record.

#### Scenario: Audit retention is applied

- WHEN interaction audit records reach the end of the configured 90-day retention period
- THEN the system MUST apply the configured retention policy.

### Requirement: Communication Failure Isolation

The system MUST isolate failures affecting an individual interaction so that they do not automatically terminate unrelated interactions or specialist tasks.

The system MUST make communication failures and exhausted delivery retries available to the requesting specialist and Supervisor Agent.

The requesting specialist MUST be able to decide how to proceed following a failed interaction.

#### Scenario: One interaction fails

- WHEN an interaction fails after its configured retry policy is exhausted
- THEN the system MUST report the failure
- AND MUST NOT terminate unrelated specialist tasks or interactions.

#### Scenario: Requesting specialist handles a failed interaction

- WHEN a requesting specialist receives notification that an interaction has failed
- THEN it MUST be able to determine its next action
- AND the Supervisor Agent MUST receive the failure information for overall investigation awareness.

### Requirement: Interaction History Search

The system MUST retain searchable interaction history.

The system MUST support retrieving interaction records using an interaction ID or incident ID.

#### Scenario: Retrieve an interaction by interaction ID

- WHEN an authorized user or system component requests interaction history using an interaction ID
- THEN the system MUST return the corresponding retained interaction record, subject to access controls.

#### Scenario: Retrieve interactions by incident ID

- WHEN an authorized user or system component requests interaction history using an incident ID
- THEN the system MUST return the corresponding retained interactions associated with that incident, subject to access controls.
