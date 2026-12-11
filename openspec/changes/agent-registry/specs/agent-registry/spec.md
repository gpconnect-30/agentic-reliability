# Agent Registry

## Purpose

Agent Registry maintains a centralized catalogue of approved specialist-agent definitions. It enables the Supervisor to discover agents, understand their capabilities, and select appropriate agents for investigation tasks.

## ADDED Requirements

### Requirement: Agent Definition Management

The system SHALL maintain approved agent definitions containing a unique identity, name, description, and version.

#### Scenario: Retrieve an agent definition

- WHEN the Supervisor requests an agent definition
- THEN the registry SHALL provide the corresponding approved definition and its details.

### Requirement: Agent Capability Definition

The system SHALL support multiple capabilities for an individual agent.

#### Scenario: Retrieve agent capabilities

- WHEN the Supervisor examines an agent definition
- THEN the registry SHALL provide all capabilities associated with that agent.

### Requirement: Agent Task Definition

The system SHALL maintain supported task definitions for each agent, including task descriptions and required or optional input parameters.

#### Scenario: Identify supported tasks

- WHEN the Supervisor evaluates an agent for an investigation task
- THEN the registry SHALL provide the tasks supported by that agent and their input requirements.

### Requirement: Agent Input and Output Contracts

The system SHALL maintain the expected input and output structures for each agent definition.

#### Scenario: Retrieve agent contracts

- WHEN an agent definition is retrieved
- THEN its expected input and output contracts SHALL be available to the consuming component.

### Requirement: Approved Tool References

The system SHALL maintain references to the MCP tools approved for each agent.

#### Scenario: Retrieve approved tools

- WHEN the Supervisor examines an agent definition
- THEN the registry SHALL provide its approved tool references.

#### Scenario: Resolve tool details

- WHEN a referenced tool needs to be used
- THEN its actual definition and invocation details SHALL be obtained from the Tool Integration capability.

### Requirement: Agent Versioning

The system SHALL support versioning of agent definitions.

#### Scenario: Retrieve agent version

- WHEN an agent definition is retrieved
- THEN its version SHALL be identifiable.

### Requirement: Agent Lifecycle Management

The system SHALL support Active, Deprecated, and Disabled lifecycle statuses.

#### Scenario: Select an active agent

- WHEN the Supervisor evaluates available agents
- THEN Active agents SHALL be eligible for new task assignments.

#### Scenario: Select a deprecated agent

- WHEN the Supervisor evaluates available agents
- THEN Deprecated agents SHALL remain eligible for new task assignments.

#### Scenario: Exclude a disabled agent

- WHEN the Supervisor evaluates available agents
- THEN Disabled agents SHALL NOT be eligible for new task assignments.

#### Scenario: Retain disabled definitions

- WHEN an agent is marked Disabled
- THEN its definition SHALL remain in the registry until explicitly removed.

### Requirement: Agent Replacement Reference

The system SHALL support an optional reference to a replacement agent definition.

#### Scenario: Identify a replacement

- WHEN an agent has been replaced by another agent
- THEN its definition SHALL be able to identify the replacement agent.
