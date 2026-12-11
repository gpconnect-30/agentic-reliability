# Proposal: Specialist Agents

## Why

The Agent Orchestration capability requires specialized agents to investigate different aspects of logistics microservice incidents. Each specialist needs defined responsibilities, independent execution state, approved tool access and reliable communication with other agents and the Supervisor.

The platform must support introducing additional approved specialists without modifying its core execution framework.

## What Changes

Introduce a Specialist Agents capability that supports execution of approved specialist-agent definitions maintained in Agent Registry.

Specialists will independently investigate assigned tasks, communicate directly with other specialists when additional information is required, maintain their own execution state and checkpoints, and report findings and task status to the Supervisor.

The capability will support durable execution-state persistence and recovery after application failures.

## Scope

- Execute specialist agents using approved Agent Registry definitions.
- Support specialist capabilities and task responsibilities defined in agent registrations.
- Receive investigation tasks and incident context through Workflow Coordinator.
- Integrate with approved MCP tools.
- Support direct specialist-to-specialist communication through Agent Communication.
- Maintain independent specialist execution state and checkpoints.
- Report task status and findings to Supervisor.
- Support durable persistence and crash recovery.
- Preserve independent specialist execution when another specialist fails.
- Allow additional approved specialists to use the existing execution framework.

## Out of Scope

- Overall investigation planning and completion decisions.
- Agent definition management and lifecycle.
- MCP tool catalogue and invocation implementation.
- A2A communication infrastructure and messaging contracts.
- Automatic creation of new specialist-agent definitions.
- Agent-specific implementation details belonging to individual specialist definitions.
