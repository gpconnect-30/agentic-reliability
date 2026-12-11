# Specialist Agents

## Purpose

Specialist Agents perform focused investigations into logistics microservice incidents according to their approved definitions, capabilities and task responsibilities maintained in Agent Registry. They maintain independent execution state, collaborate with other specialists and provide findings to the Supervisor.

## ADDED Requirements

### Requirement: Approved Specialist Agent Execution

The system SHALL support execution of specialist agents using approved definitions retrieved from Agent Registry.

#### Scenario: Discover available specialists

- WHEN the system needs a specialist for an investigation
- THEN it SHALL retrieve eligible specialist-agent definitions from Agent Registry.

#### Scenario: Execute an approved specialist

- WHEN the Supervisor selects an approved specialist definition
- THEN the system SHALL support its instantiation and task execution.

#### Scenario: Introduce a new specialist

- WHEN a new specialist definition is approved and registered
- THEN the system SHALL support its execution without requiring changes to the core Specialist Agents capability.

### Requirement: Specialist Investigation Execution

Specialists SHALL receive investigation tasks and associated incident context through the Workflow Coordinator.

#### Scenario: Receive investigation task

- WHEN the Workflow Coordinator delegates a task
- THEN the specialist SHALL receive its task identifier and required incident context.

### Requirement: Specialist Responsibilities

Each specialist SHALL perform investigations according to the responsibilities, capabilities and task definitions provided by its approved Agent Registry definition.

#### Scenario: Execute assigned responsibility

- WHEN a specialist receives a task matching its approved capabilities
- THEN it SHALL perform the investigation according to its registered responsibilities.

#### Scenario: Handle unsupported task

- WHEN a specialist receives a task outside its approved capabilities
- THEN it SHALL reject the task or report that it cannot perform the requested investigation.

#### Scenario: Introduce a new approved specialist

- WHEN a new specialist with different capabilities is approved and registered
- THEN the system SHALL support its investigation responsibilities through the existing specialist execution framework without hardcoding agent-specific behaviour into the core capability.

### Requirement: Approved Tool Access

Specialists SHALL interact with external tools and data sources only through their approved tool references and permissions.

#### Scenario: Access approved tool

- WHEN a specialist requires external information
- THEN it SHALL use an approved tool through the Tool Integration capability.

#### Scenario: Attempt unapproved tool access

- WHEN a specialist attempts to invoke an unapproved tool
- THEN the system SHALL reject the invocation.

### Requirement: Independent Specialist Execution State

Each specialist execution instance SHALL maintain its own task execution state, identified by task ID, including execution status and checkpoint information.

#### Scenario: Track task execution

- WHEN a specialist executes an investigation task
- THEN it SHALL maintain the corresponding execution state.

#### Scenario: Task waiting for human approval

- WHEN a specialist requires Human-in-the-Loop approval
- THEN its task status SHALL be recorded as WAITING_FOR_HITL.

### Requirement: Specialist Status Reporting

Specialists SHALL communicate relevant task status updates to the Supervisor, including agent ID, task ID and execution status.

#### Scenario: Report task status

- WHEN a specialist task starts, changes status, completes or fails
- THEN the Supervisor SHALL receive the corresponding task status update.

#### Scenario: Report pending approval

- WHEN a specialist requires Human-in-the-Loop approval
- THEN it SHALL report its agent ID, task ID, WAITING_FOR_HITL status and relevant approval reference to the Supervisor.

### Requirement: Specialist Execution State Persistence

Specialist execution state and checkpoint information SHALL be persisted to durable storage to support recovery after application failures.

#### Scenario: Persist execution checkpoint

- WHEN a specialist reaches a recoverable execution checkpoint
- THEN its execution state and checkpoint information SHALL be persisted.

#### Scenario: Recover after application restart

- WHEN the application restarts after an unexpected failure
- THEN the system SHALL recover persisted specialist execution information and resume eligible interrupted tasks.

#### Scenario: Recover a task waiting for approval

- WHEN the application restarts while a specialist task is WAITING_FOR_HITL
- THEN the system SHALL retain the task status and pending approval context without restarting the investigation from scratch.

### Requirement: Direct Specialist Communication

Specialists SHALL be able to communicate directly with other specialists when additional investigation information is required, using the Agent Communication capability.

#### Scenario: Request information from another specialist

- WHEN a specialist requires information within another specialist's responsibility
- THEN it SHALL be able to request that information directly without requiring the Supervisor to coordinate the request.

#### Scenario: Receive specialist response

- WHEN a specialist receives a valid request from another specialist
- THEN it SHALL provide the relevant findings or response within its approved responsibilities.

### Requirement: Specialist Findings

Each specialist SHALL produce structured findings associated with its task identifier and report them to the Supervisor.

#### Scenario: Complete investigation task

- WHEN a specialist completes its assigned investigation
- THEN it SHALL provide its findings and execution result to the Supervisor.

### Requirement: Supervisor Investigation Authority

Specialists SHALL provide findings and task execution information without owning overall investigation decisions.

#### Scenario: Additional investigation required

- WHEN specialist findings are submitted to the Supervisor
- THEN the Supervisor SHALL evaluate the findings and decide whether additional investigation is required.

#### Scenario: Investigation completion

- WHEN specialist investigation tasks are completed
- THEN the Supervisor SHALL determine whether the overall investigation is complete and consolidate the investigation outcome.

### Requirement: Independent Specialist Failure Handling

The failure of one specialist SHALL NOT automatically terminate other specialist tasks or the overall investigation.

#### Scenario: Specialist failure

- WHEN one specialist fails during an investigation
- THEN its failure information SHALL be reported while other specialist tasks retain their execution state.
