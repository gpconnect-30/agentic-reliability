# Proposal: Agent Orchestration

## Why

The Agentic AI Reliability Platform needs an intelligent orchestration capability to investigate incidents affecting logistics microservices. The platform must be able to analyze incoming incidents, select appropriate specialist agents, coordinate their investigations, evaluate findings, and determine when an investigation is complete.

A clear separation between intelligent decision-making and deterministic workflow execution is required to ensure reliable and controlled investigations.

## What Changes

- Introduce a Supervisor Agent as the intelligent orchestrator responsible for investigation planning, specialist selection, delegation, findings evaluation, and investigation completion.
- Introduce a Workflow Coordinator as a deterministic backend component responsible for task dispatch, execution tracking, workflow progress, pause/resume, approval-response routing, checkpoints, and recovery.
- Integrate Incident Management with the Workflow Coordinator to initiate incident investigations.
- Enable the Supervisor Agent to delegate investigation tasks to one or more specialist agents through the Workflow Coordinator.
- Ensure the Supervisor Agent owns the overall investigation state, while each specialist agent owns its execution state.
- Enable investigation findings to flow back through the Workflow Coordinator to the Supervisor Agent for evaluation and further decisions.

## Capabilities

### New Capabilities

- `agent-orchestration`: Coordinate incident investigations through an intelligent Supervisor Agent and a deterministic Workflow Coordinator.

### Modified Capabilities

- None.

## Impact

- AI platform application and orchestration components.
- Supervisor Agent and Workflow Coordinator.
- Integration with Incident Management.
- Integration with the Specialist Agents capability.
- Agent communication and execution interfaces.
