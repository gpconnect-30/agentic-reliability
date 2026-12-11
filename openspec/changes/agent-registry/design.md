# Design: Agent Registry

## 1. Objective

Provide a centralized catalogue of approved specialist-agent definitions consumed by the Supervisor during investigation planning and specialist selection.

## 2. Core Responsibilities

Agent Registry owns:

- Agent identity and description.
- Agent capabilities.
- Supported task definitions.
- Task input parameters.
- Expected input and output contracts.
- Approved MCP tool references.
- Agent versions.
- Agent lifecycle status.
- Optional replacement-agent references.

## 3. Agent Definition Structure

Each agent definition contains:

| Field                 | Description                                  |
| --------------------- | -------------------------------------------- |
| Agent ID              | Unique agent identifier                      |
| Name                  | Agent name                                   |
| Description           | Agent purpose and responsibilities           |
| Version               | Definition version                           |
| Capabilities          | Multiple capabilities supported by the agent |
| Tasks                 | Supported task types and descriptions        |
| Input Schema          | Required and optional task parameters        |
| Output Schema         | Expected result structure                    |
| Approved Tools        | References to permitted MCP tools            |
| Lifecycle Status      | Active, Deprecated or Disabled               |
| Replacement Reference | Optional replacement agent ID                |

## 4. Lifecycle Behaviour

### Active

- Available for new task assignments.
- May receive updates and new features.

### Deprecated

- Remains available for new task assignments.
- No further feature development is planned.
- May have a replacement agent.
- Existing investigations can continue using it.

### Disabled

- Cannot receive new task assignments.
- Definition remains stored.
- Can be explicitly deleted later when appropriate.

## 5. Supervisor Integration

1. Supervisor receives an investigation request.
2. Supervisor identifies the capabilities and tasks required.
3. Supervisor queries Agent Registry for suitable definitions.
4. Registry returns matching agent definitions and their details.
5. Supervisor evaluates suitability and selects the required agents.
6. Supervisor delegates tasks through Workflow Coordinator.

The Registry provides agent information. It does not make investigation decisions or execute tasks.

## 6. Tool Integration Boundary

Tool Integration / MCP Registry owns the complete catalogue of available MCP tools, including their schemas, endpoints and invocation details.

Agent Registry maintains references to the tools approved for each agent.

This avoids duplicating tool definitions and allows tool management independently of agent definitions.

## 7. Architectural Boundaries

- Agent Registry is independent of Agent Orchestration.
- Supervisor consumes agent definitions from Agent Registry.
- Workflow Coordinator manages task dispatch and execution tracking.
- Specialist agents execute delegated tasks.
- Tool Integration manages MCP tool definitions and invocation.
- Agent Registry does not own running agent execution state.

## 8. V1 Scope

V1 supports a controlled catalogue of approved agent definitions and selection of existing approved agents.

Dynamic creation of entirely new agent definitions or agent code at runtime is outside V1 scope.
