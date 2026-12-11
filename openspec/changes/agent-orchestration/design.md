# Agent Orchestration — Technical Design

## 1. Objective

Design the orchestration capability responsible for coordinating incident investigations across the Supervisor Agent, Workflow Coordinator and specialist agents.

## 2. Architecture Components

### 2.1 Supervisor Agent

An intelligent, LLM-driven orchestrator.

Responsibilities:

- Receive investigation requests.
- Analyze incident context.
- Plan investigation activities.
- Select appropriate specialist agents.
- Delegate investigation tasks.
- Evaluate specialist findings.
- Request additional investigation when necessary.
- Maintain overall investigation state.
- Consolidate findings and determine investigation completion.

### 2.2 Workflow Coordinator

A deterministic Python backend component within the AI platform application.

It is not an LLM agent or a separate microservice.

Responsibilities:

- Receive investigation requests from Incident Management.
- Forward investigation requests to the Supervisor.
- Dispatch tasks assigned by the Supervisor.
- Track specialist assignments and execution status.
- Collect specialist execution results.
- Route findings back to the Supervisor.
- Support pause, resume, checkpoints and recovery.
- Route human approval responses when approval workflows are introduced.

The Workflow Coordinator manages execution mechanics. It does not make intelligent investigation decisions.

### 2.3 Specialist Agents

Specialist agents perform technical investigations within their respective domains.

Initial specialists:

- Observability Agent — investigates metrics, traces and logs.
- Kubernetes Agent — investigates cluster resources, workloads and Kubernetes events.

Each specialist owns its individual execution state and investigation findings.

## 3. Investigation Workflow

1. Incident Management identifies an incident requiring investigation.
2. Incident Management sends the investigation request to the Workflow Coordinator.
3. Workflow Coordinator forwards the request to the Supervisor Agent.
4. Supervisor analyzes the incident and creates an investigation plan.
5. Supervisor selects the appropriate specialist agent or agents.
6. Supervisor submits investigation tasks to the Workflow Coordinator.
7. Workflow Coordinator dispatches tasks and tracks execution.
8. Specialist agents perform their investigations.
9. Specialists return findings through the Workflow Coordinator.
10. Supervisor evaluates the findings and decides whether further investigation is necessary.
11. If more investigation is required, the cycle repeats.
12. Once sufficient evidence is available, Supervisor consolidates findings and completes the investigation.

## 4. State Ownership

| Component            | State responsibility                                                  |
| -------------------- | --------------------------------------------------------------------- |
| Supervisor Agent     | Overall investigation state, plan and investigation decisions         |
| Workflow Coordinator | Task assignments, execution status, workflow progress and checkpoints |
| Specialist Agents    | Individual execution state and findings                               |

Each component has a clearly defined ownership boundary.

## 5. Failure Handling

- Specialist failures must not automatically terminate the entire investigation.
- Workflow Coordinator must preserve task execution information.
- Bounded retries and timeouts must be supported.
- Available partial findings must be preserved.
- Supervisor determines whether to retry, delegate alternative work or complete the investigation with partial findings.
- Workflow execution must support recovery from checkpoints.

## 6. Architectural Boundaries

- Supervisor is the intelligent orchestrator.
- Workflow Coordinator is a deterministic backend component.
- Agent Registry remains a separate capability consumed by orchestration.
- Specialist agents own their individual execution state.
- Incident Management owns incident records and incident lifecycle responsibilities.
- Agent communication and tool integration remain separate capabilities.

## 7. V1 and Future Scope

### V1

- Incident investigation and specialist delegation.
- Read-only investigation tools.
- Execution tracking and recovery.
- Evidence evaluation and investigation completion.

### V2

- Controlled remediation workflows.
- Human approval routing.
- Post-remediation verification.
- Auditable remediation execution.
