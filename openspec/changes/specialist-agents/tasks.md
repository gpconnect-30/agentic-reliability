# Tasks: Specialist Agents

## 1. Specialist Execution Foundation

- [ ] 1.1 Define the common specialist-agent execution interface.
- [ ] 1.2 Define specialist task request and response contracts.
- [ ] 1.3 Define incident context and task identifier handling.
- [ ] 1.4 Implement specialist task execution through Workflow Coordinator.
- [ ] 1.5 Support execution using approved Agent Registry definitions.

## 2. Agent Factory Integration

- [ ] 2.1 Integrate Agent Factory with Agent Registry.
- [ ] 2.2 Implement specialist instance creation from approved definitions.
- [ ] 2.3 Ensure instantiated agents inherit approved capabilities, instructions and tool permissions.
- [ ] 2.4 Support execution of additional approved specialists without modifying the core execution framework.

## 3. Specialist Tool Integration

- [ ] 3.1 Integrate specialists with Tool Integration / MCP Registry.
- [ ] 3.2 Resolve approved tool references from agent definitions.
- [ ] 3.3 Enforce approved tool permissions during invocation.
- [ ] 3.4 Handle tool invocation failures and unavailable data sources.

## 4. Specialist Execution State Management

- [ ] 4.1 Define specialist execution state and lifecycle.
- [ ] 4.2 Maintain independent execution state for each specialist task.
- [ ] 4.3 Track task identifiers and execution statuses.
- [ ] 4.4 Implement checkpoint creation and persistence.
- [ ] 4.5 Implement durable execution-state storage.
- [ ] 4.6 Support WAITING_FOR_HITL status and pending approval references.

## 5. Supervisor Status and Findings Integration

- [ ] 5.1 Define specialist status update contracts.
- [ ] 5.2 Report agent ID, task ID and execution status to Supervisor.
- [ ] 5.3 Report pending Human-in-the-Loop approval requirements.
- [ ] 5.4 Define structured specialist findings and evidence references.
- [ ] 5.5 Report investigation results to Supervisor.
- [ ] 5.6 Preserve Supervisor ownership of overall investigation decisions.

## 6. Specialist-to-Specialist Collaboration

- [ ] 6.1 Integrate specialists with Agent Communication.
- [ ] 6.2 Support direct specialist-to-specialist information requests.
- [ ] 6.3 Support structured responses and findings from other specialists.
- [ ] 6.4 Preserve specialist responsibilities and execution-state ownership during collaboration.

## 7. Recovery and Failure Handling

- [ ] 7.1 Implement specialist execution-state recovery after application restart.
- [ ] 7.2 Restore interrupted specialist tasks from persisted checkpoints.
- [ ] 7.3 Restore tasks waiting for Human-in-the-Loop approval.
- [ ] 7.4 Ensure recovery does not restart completed investigation work unnecessarily.
- [ ] 7.5 Preserve other specialist tasks when one specialist fails.
- [ ] 7.6 Report specialist failures and recovery information to Supervisor.

## 8. Validation and Testing

- [ ] 8.1 Test specialist instantiation using approved agent definitions.
- [ ] 8.2 Test execution of multiple specialist types through the common framework.
- [ ] 8.3 Test approved and unapproved tool access.
- [ ] 8.4 Test independent task execution state and status reporting.
- [ ] 8.5 Test checkpoint persistence and application restart recovery.
- [ ] 8.6 Test WAITING_FOR_HITL recovery and approval resumption.
- [ ] 8.7 Test direct specialist-to-specialist communication.
- [ ] 8.8 Test structured findings delivery to Supervisor.
- [ ] 8.9 Test specialist failure without terminating other investigations.
- [ ] 8.10 Validate end-to-end specialist integration with Supervisor and Workflow Coordinator.
