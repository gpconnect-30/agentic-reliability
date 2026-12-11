# Proposal: Agent Registry

## Why

The Agent Orchestration capability needs a reliable catalogue of approved specialist-agent definitions. Without a centralized registry, the Supervisor would have no consistent way to discover agent capabilities, understand supported tasks, or determine which tools an agent is permitted to use.

## What Changes

Introduce an Agent Registry capability that maintains approved specialist-agent definitions, including their identity, descriptions, capabilities, task definitions, input/output contracts, approved tool references, versions, and lifecycle status.

The Supervisor will use the registry to discover and select suitable agents for investigation tasks.

## Scope

- Maintain approved specialist-agent definitions.
- Support multiple capabilities per agent.
- Define supported task types and expected parameters.
- Reference approved tools from the Tool Integration capability.
- Support agent versioning and lifecycle management.
- Allow the Supervisor to select active and deprecated agents.
- Prevent disabled agents from receiving new assignments.

## Out of Scope

- Actual MCP tool implementation and invocation.
- Investigation task execution and state tracking.
- Runtime creation of entirely new agent definitions or code.
- Agent reasoning and investigation planning.
