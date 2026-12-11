# Design: Specialist Agents

## 1. Objective

Provide a common execution framework for approved specialist agents that investigate different aspects of logistics microservice incidents, collaborate when necessary and deliver evidence-backed findings to the Supervisor.

## 2. Specialist Agent Definitions

Agent Registry is the source of truth for approved specialist-agent definitions.

Each definition describes:

- Agent identity and description.
- Responsibilities and capabilities.
- Supported task types.
- Required and optional input parameters.
- Expected output structure.
- Approved MCP tool references.
- Agent version and lifecycle status.

Observability Agent and Kubernetes Agent are the initial specialist implementations.

Their individual responsibilities are maintained in their respective approved definitions rather than hardcoded into the core Specialist Agents capability.

Additional specialists, such as Database, Network or Security agents, can be introduced through Agent Registry and use the existing execution framework.

## 3. Specialist Execution Flow

1. Supervisor determines which specialist investigations are required.
2. Supervisor selects approved specialist definitions from Agent Registry.
3. Agent Factory creates the required agent instances from approved definitions.
4. Workflow Coordinator manages task dispatch and provides task identifiers and incident context.
5. Specialists execute their assigned investigations independently.
6. Specialists interact with approved tools through Tool Integration.
7. Specialists maintain their individual execution state and checkpoints.
8. Specialists report relevant task status and findings to Supervisor.
9. Supervisor evaluates findings and determines whether further investigation is required.

## 4. State Ownership

State ownership is separated to avoid multiple components owning or modifying the same execution state.

| Component                 | Responsibility                                           |
| ------------------------- | -------------------------------------------------------- |
| Specialist Agent instance | Owns its individual task execution state and checkpoints |
| Supervisor Agent          | Owns overall investigation state                         |
| Workflow Coordinator      | Tracks and coordinates workflow execution                |

Each specialist execution instance owns its individual task execution state, identified by task ID.

The Supervisor receives relevant task status updates, including RUNNING, WAITING_FOR_HITL, COMPLETED and FAILED.

No shared agent-state store is introduced.

## 5. Persistence and Crash Recovery

Specialist execution state and checkpoints must survive application failures.

Example:

1. Kubernetes Agent investigates an incident.
2. It reaches a point requiring Human-in-the-Loop approval.
3. Its execution state and checkpoint are persisted.
4. It reports WAITING_FOR_HITL and its task identifier to Supervisor.
5. The application unexpectedly crashes.
6. The application restarts.
7. Persisted execution information is recovered.
8. The pending approval context remains available.
9. Workflow Coordinator coordinates resumption after the approval response.

The objective is to preserve investigation continuity instead of restarting the entire investigation.

## 6. Specialist-to-Specialist Communication

Specialists can communicate directly when they require information within another specialist's responsibility.

Example:

1. Observability Agent identifies abnormal request latency.
2. It determines that Kubernetes workload information is required.
3. It sends a request directly to Kubernetes Agent through Agent Communication.
4. Kubernetes Agent investigates the relevant workloads and returns findings.
5. Observability Agent uses the returned information in its investigation.
6. Relevant findings are communicated to Supervisor.

The Supervisor does not need to coordinate every specialist-to-specialist interaction.

The Agent Communication capability owns communication contracts, message delivery and communication reliability mechanisms.

## 7. Investigation Decision Authority

Specialists are responsible for investigation execution and evidence collection.

They do not own overall investigation planning or completion decisions.

- Specialists report findings and task execution status.
- Supervisor evaluates findings from all specialists.
- Supervisor determines whether additional specialists or investigation tasks are required.
- Supervisor decides when sufficient evidence has been collected.
- Supervisor consolidates the final investigation outcome.

Direct specialist communication does not transfer overall investigation authority to specialists.

## 8. Tool Integration

Specialists do not maintain independent tool catalogues.

They use approved tool references maintained in Agent Registry and obtain actual tool definitions and invocation details through Tool Integration / MCP Registry.

Tool access is restricted to the permissions approved for each agent.

## 9. Failure Handling

- A specialist failure must not automatically terminate the overall investigation.
- Execution state and available checkpoints must be preserved.
- Specialist status and failure information must be communicated to Supervisor.
- Other specialist tasks should retain their independent execution state.
- Workflow Coordinator manages execution tracking and recovery coordination.
- Supervisor decides how the investigation should proceed following a specialist failure.

## 10. Architectural Boundaries

- Agent Registry maintains approved specialist-agent definitions.
- Agent Factory instantiates agents from approved definitions.
- Specialist Agents provides the common execution framework.
- Supervisor owns overall investigation state and investigation decisions.
- Workflow Coordinator manages task dispatch, execution tracking, pause/resume and recovery.
- Each specialist instance owns its individual execution state and checkpoints.
- Agent Communication provides agent-to-agent communication mechanisms.
- Tool Integration provides MCP tool definitions and invocation capabilities.
- Specialists do not modify another specialist's execution state.
- No shared agent-state store is introduced.

## 11. V1 Scope

V1 includes:

- Common specialist execution framework.
- Execution of approved specialist-agent definitions.
- Agent Factory integration.
- Independent specialist execution.
- Approved MCP tool access.
- Direct specialist-to-specialist communication.
- Individual execution state and checkpoint ownership.
- Task status reporting to Supervisor.
- Durable execution state persistence.
- Recovery after application restart.
- Human-in-the-Loop waiting-state preservation.
- Supervisor-owned investigation decisions and completion.

Additional specialists can be introduced through approved Agent Registry definitions without changing the core execution framework.
