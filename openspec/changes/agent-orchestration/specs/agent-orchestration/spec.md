# Spec Delta

## Purpose

Agent Orchestration coordinates incident investigations through an intelligent Supervisor Agent and a deterministic Workflow Coordinator. It ensures incidents are investigated by appropriate specialist agents, findings are evaluated, and investigation progress is reliably managed.

## ADDED Requirements

### Requirement: Incident Investigation Initiation

The system SHALL initiate an investigation by routing an incident from Incident Management through the Workflow Coordinator to the Supervisor Agent.

#### Scenario: New incident received

- **WHEN** Incident Management initiates an investigation for a new incident
- **THEN** the Workflow Coordinator SHALL forward the investigation request to the Supervisor Agent.

### Requirement: Supervisor Investigation Planning

The Supervisor Agent SHALL analyze the incident and determine the investigation activities required.

#### Scenario: Investigation planning

- **WHEN** the Supervisor Agent receives an investigation request
- **THEN** it SHALL analyze the available incident information and establish an investigation plan.

### Requirement: Specialist Selection

The Supervisor Agent SHALL select one or more appropriate specialist agents based on the investigation requirements.

#### Scenario: Single specialist required

- **WHEN** an investigation requires expertise from one specialist
- **THEN** the Supervisor Agent SHALL select the appropriate specialist.

#### Scenario: Multiple specialists required

- **WHEN** an investigation requires expertise from multiple specialists
- **THEN** the Supervisor Agent SHALL select all relevant specialists.

### Requirement: Investigation Task Delegation

The Supervisor Agent SHALL delegate investigation tasks through the Workflow Coordinator.

#### Scenario: Specialist task delegation

- **WHEN** the Supervisor Agent has determined the required investigation tasks
- **THEN** the Workflow Coordinator SHALL dispatch those tasks to the selected specialist agents.

### Requirement: Workflow Execution Tracking

The Workflow Coordinator SHALL track specialist task assignments, execution status, progress and results throughout the investigation.

#### Scenario: Multiple specialist execution

- **WHEN** multiple specialist agents are assigned to an investigation
- **THEN** the Workflow Coordinator SHALL independently track each specialist's task execution.

### Requirement: Investigation State Ownership

The Supervisor Agent SHALL maintain the overall investigation state, while each specialist agent SHALL maintain its own execution state.

#### Scenario: Investigation state update

- **WHEN** a specialist completes an assigned investigation task
- **THEN** its findings and execution status SHALL be made available to the Supervisor through the Workflow Coordinator.

### Requirement: Findings Evaluation

The Supervisor Agent SHALL evaluate specialist findings and determine whether additional investigation is required.

#### Scenario: Additional investigation required

- **WHEN** the available findings are insufficient to reach an investigation conclusion
- **THEN** the Supervisor Agent SHALL determine the additional investigation activities required.

### Requirement: Investigation Completion

The Supervisor Agent SHALL determine when the investigation is complete based on the available findings and investigation objectives.

#### Scenario: Investigation completed

- **WHEN** the Supervisor Agent determines that sufficient investigation has been completed
- **THEN** it SHALL consolidate the findings and complete the investigation.

### Requirement: Specialist Failure Handling

The system SHALL preserve investigation progress when an individual specialist agent fails.

#### Scenario: Specialist execution failure

- **WHEN** a specialist agent fails during an investigation
- **THEN** the Workflow Coordinator SHALL record the failure and preserve available execution information so the Supervisor can determine the next action.
