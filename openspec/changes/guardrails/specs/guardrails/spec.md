# Specification: Guardrails

## ADDED Requirements

### Requirement: Centralized policy evaluation

The system SHALL evaluate applicable security policies through a centralized Policy Engine.
The system SHALL return `ALLOW`, `DENY`, or `REQUIRE_APPROVAL` with reason, policy reference, risk classification, and correlation ID.
Consuming capabilities SHALL NOT reinterpret a denial or treat an approval requirement as permission to execute.

#### Scenario: Policy allows an operation

- **WHEN** a request satisfies all applicable policies
- **THEN** Guardrails returns `ALLOW` with decision metadata
- **AND** the consumer may proceed subject to the required execution boundary.

#### Scenario: Policy denies an operation

- **WHEN** a request violates an applicable policy
- **THEN** Guardrails returns `DENY` with policy reference and reason
- **AND** the consumer does not execute the operation.

#### Scenario: Approval is required

- **WHEN** an applicable policy requires human approval
- **THEN** Guardrails returns `REQUIRE_APPROVAL`
- **AND** execution remains blocked until valid approval and required revalidation are complete.

### Requirement: Agent, tool, action, and resource authorization

The system SHALL enforce authorization at agent, tool/action, and data/resource levels.
The system SHALL evaluate permissions against approved agent capabilities, tool references, requested actions, and resource/environment scope.
The system SHALL NOT rely on an agent's own assertion that it is authorized.

#### Scenario: Unauthorized tool

- **WHEN** an agent requests a tool outside its approved permissions
- **THEN** Guardrails returns `DENY`
- **AND** the tool is not invoked.

#### Scenario: Out-of-scope resource

- **WHEN** an agent requests a service, namespace, environment, or data resource outside its authorized scope
- **THEN** Guardrails returns `DENY`
- **AND** the resource is not accessed.

### Requirement: Environment-aware risk classification

The system SHALL classify actions using centralized risk policies rather than agent-defined risk levels.
The system SHALL apply environment-specific policies for Development and Production.
Development autonomy SHALL remain subject to authorization.
Under current policy, destructive or modifying Production actions SHALL require explicit human approval.
An agent or LLM SHALL NOT independently remove or bypass a Production approval requirement.

#### Scenario: Production destructive action

- **WHEN** an agent requests a destructive or modifying action against a Production resource
- **THEN** Guardrails returns `REQUIRE_APPROVAL`
- **AND** the action remains blocked until explicit human approval.

#### Scenario: Development action

- **WHEN** an agent requests an action against a Development resource
- **THEN** Guardrails evaluates Development policy and applicable permissions
- **AND** permits autonomous execution only when those controls allow it.

### Requirement: Human approval enforcement

The system SHALL enforce human approval when policy returns `REQUIRE_APPROVAL`.
The system SHALL keep an action blocked when approval is rejected, expired, invalid, or unavailable.
The system SHALL integrate with Workflow Coordinator for pause/resume mechanics without owning workflow execution state.
The system SHALL perform required authorization/policy revalidation before execution after approval.

#### Scenario: Approval rejected

- **WHEN** a human rejects a pending restricted action
- **THEN** Guardrails keeps the action blocked
- **AND** records the approval outcome.

#### Scenario: Approval unavailable

- **WHEN** required approval cannot be obtained
- **THEN** the restricted action remains blocked
- **AND** Guardrails does not fall back to autonomous execution.

### Requirement: Structured prompt security and injection protection

The system SHALL enforce prompt-input trust boundaries for trusted system instructions, controlled platform context, validated agent/task input, and untrusted external evidence.
The system SHALL treat alerts, logs, telemetry, Kubernetes events/resource descriptions, documents, and agent-supplied evidence as data rather than instructions.
The system SHALL handle prompt-injection attempts according to configured policy.
Untrusted content SHALL NOT override trusted instructions or authorize tool use.

#### Scenario: Malicious instruction in log

- **WHEN** a log contains instructions attempting to override trusted instructions or request unauthorized actions
- **THEN** Guardrails treats the log as untrusted evidence
- **AND** the content cannot change instruction hierarchy or authorization.

#### Scenario: External evidence enters prompt

- **WHEN** untrusted evidence is included in an LLM prompt
- **THEN** it remains within the untrusted-data boundary
- **AND** is not promoted to trusted instructions.

### Requirement: Input and output validation

The system SHALL validate applicable agent inputs, outputs, structured payloads, and inter-agent handoffs against defined contracts.
The system SHALL reject or quarantine invalid payloads according to policy before acceptance or onward transfer.
Validation SHALL occur at relevant boundaries rather than requiring every internal operation to repeat every check.

#### Scenario: Invalid agent output

- **WHEN** an agent output violates a required schema or handoff contract
- **THEN** Guardrails rejects or quarantines it according to policy
- **AND** it is not passed onward as valid data.

### Requirement: Sensitive data protection

The system SHALL inspect applicable content for credentials, secrets, and configured sensitive production data before external LLM transmission.
The system SHALL apply configured handling such as blocking, redaction, or masking.
The system SHALL NOT expose secrets in prompts, ordinary errors, or audit records.

#### Scenario: Secret before external transmission

- **WHEN** content prepared for an external LLM provider contains a detected secret
- **THEN** Guardrails applies configured block, redact, or mask policy
- **AND** the secret is not transmitted in clear text.

### Requirement: Risk-based enforcement at appropriate boundaries

The system SHALL execute checks applicable to the operation, trust boundary, and risk level.
The system SHALL support lightweight checks for routine operations and deeper checks for sensitive or high-impact operations.
Caching or other performance optimization SHALL NOT bypass mandatory authorization, approval, data protection, or policy enforcement.

#### Scenario: Routine read

- **WHEN** a routine read operation is requested
- **THEN** Guardrails executes applicable authorization and policy checks
- **AND** does not execute unrelated checks.

#### Scenario: High-impact operation

- **WHEN** a sensitive or high-impact operation is requested
- **THEN** Guardrails executes all applicable higher-assurance checks before returning an allow decision or approval requirement.

### Requirement: Standardized fail-closed enforcement

The system SHALL fail closed for protected operations when Guardrails is unavailable or required policy evaluation cannot complete.
The system SHALL keep restricted actions blocked when required approval is unavailable.
The system SHALL prevent protected operations from proceeding when mandatory durable audit persistence fails, according to configured mandatory-audit policy.
The system SHALL NOT default to authorization when a required control is unavailable.

#### Scenario: Policy evaluation unavailable

- **WHEN** Guardrails cannot evaluate a required policy
- **THEN** the protected operation is not authorized
- **AND** the failure is surfaced to the consumer.

#### Scenario: Guardrails unavailable

- **WHEN** a protected operation cannot reach Guardrails
- **THEN** the operation fails closed
- **AND** is not executed without an enforcement decision.

#### Scenario: Mandatory audit unavailable

- **WHEN** a protected operation requires durable audit and the record cannot be persisted
- **THEN** the operation remains blocked
- **AND** the persistence failure is surfaced operationally.

### Requirement: Enforcement audit and traceability

The system SHALL record every enforcement decision in the existing AI platform PostgreSQL database.
Successful allow decisions SHALL use compact audit records.
Denials, policy violations, and HITL events SHALL retain richer details.
Audit records SHALL include relevant timestamp, requesting component/agent, action/resource references, policy reference/version, decision, reason, risk classification, and correlation ID; approval references SHALL be included where applicable.
The system SHOULD reference existing records rather than store full prompts, secrets, logs, or telemetry payloads.

#### Scenario: Successful authorization

- **WHEN** Guardrails returns `ALLOW`
- **THEN** a compact audit record is persisted with decision and correlation metadata.

#### Scenario: Denied operation

- **WHEN** Guardrails returns `DENY` due to policy or authorization violation
- **THEN** a detailed audit record is persisted with reason and relevant references.

#### Scenario: HITL outcome

- **WHEN** a restricted action receives approval or rejection
- **THEN** the outcome is linked to the originating enforcement request and recorded.

### Requirement: Guardrails capability boundaries

The system SHALL implement Guardrails as a shared Python module within the AI platform application for V1.
Guardrails SHALL own policy evaluation and enforcement decisions but SHALL NOT execute tools or remediation.
Guardrails SHALL NOT take ownership of agent definitions, tool catalogues, investigation orchestration, specialist execution, communication delivery, or workflow pause/resume mechanics.
The system SHALL use existing PostgreSQL for Guardrails policy metadata and audit persistence.

#### Scenario: Authorized tool execution

- **WHEN** Guardrails returns `ALLOW` for a tool invocation
- **THEN** Tool Integration remains responsible for invoking the tool
- **AND** Guardrails remains responsible for the enforcement decision and audit record.

#### Scenario: HITL pause and resume

- **WHEN** an action requires human approval
- **THEN** Guardrails enforces the approval requirement
- **AND** Workflow Coordinator remains responsible for coordinating pause/resume.
