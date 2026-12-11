# Design: Guardrails

## 1. Principles

1. Guardrails is a logically independent shared Python module in the AI platform application for V1.
2. Policies and enforcement contracts are centralized.
3. Guardrails decides whether an operation is allowed, denied, or requires approval; it does not execute the operation.
4. Checks run at appropriate boundaries and are risk-based; not every check runs on every operation.
5. Performance optimization must never bypass mandatory security enforcement.
6. Policies are environment-aware.
7. Protected operations fail closed when required controls cannot be evaluated.
8. Every enforcement decision is auditable, with detail proportional to the event.
9. Agents/LLMs cannot override policy or approve their own restricted actions.

## 2. Deployment and persistence

Guardrails is a shared Python module, not a separate microservice, in V1. It has separate interfaces, policy contracts, centralized policy definitions, independent tests, and audit ownership. Extraction into a microservice may be reconsidered only if scale, isolation, or independent deployment justifies it.

Use the existing AI platform PostgreSQL database for policy metadata, approval references, and audit records. Do not add a database.

## 3. Internal components

### Policy Engine

Evaluates applicable centralized policies and produces an enforcement decision. It does not resolve permission data, execute tools, or manage HITL workflow mechanics.

### Authorization Manager

Resolves whether an agent may use a capability, tool, action, data set, or resource. Covers agent-level permissions, tool/action permissions, and data/resource scope (services, namespaces, environments). Agent Registry remains source of agent definitions/capabilities; MCP Registry remains source of tool definitions. Guardrails evaluates whether the requested use is permitted.

### Risk Assessment Engine

Classifies requested actions using centralized risk policy and context such as action type and environment. Agents cannot assign or override their own risk classifications.

### HITL Enforcement Manager

Enforces approval requirements when policy returns `REQUIRE_APPROVAL`; execution remains blocked until valid approval. Workflow Coordinator retains ownership of pause/resume mechanics.

### Prompt Security Engine

Protects against prompt injection and malicious instructions in alerts, logs, Kubernetes events/resource descriptions, telemetry, retrieved documents, and agent-supplied content. Enforces structured prompt boundaries distinguishing trusted system instructions, controlled platform context, validated agent/task input, and untrusted external evidence. Untrusted evidence is data, never instructions. This does not replace Context Engineering.

### Input/Output Validator

Validates applicable agent inputs, outputs, structured contracts, schemas, and inter-agent handoffs before acceptance or onward transfer. Applies at relevant boundaries, not indiscriminately to every internal operation.

### Data Protection Engine

Detects and protects credentials, secrets, and configured sensitive production data before external LLM transmission. Applies configured handling such as blocking, redaction, or masking. Secrets must not appear in prompts or ordinary audit logs.

### Audit & Compliance Manager

Records every enforcement decision. Successful allows receive compact records; denials, policy violations, and HITL events receive richer records. Records include appropriate timestamp, requesting component/agent, action/resource references, policy reference/version, decision, reason, risk classification, correlation ID, and approval reference where applicable. Do not store full prompts, logs, telemetry payloads, or secrets; reference existing records where possible. Define retention/archival during implementation.

## 4. Standard enforcement contract

Every consuming capability receives `ALLOW`, `DENY`, or `REQUIRE_APPROVAL`, with reason, policy reference/version, risk classification, correlation ID, and approval metadata where applicable. Consumers must not reinterpret a denial or treat `REQUIRE_APPROVAL` as permission to execute. After approval, required authorization/policy checks are revalidated before execution.

## 5. Environment and action policy

Development actions may be autonomous only when centralized policy and agent/tool/resource authorization allow them; Development is not unrestricted. Under current V1/V2 policy, destructive or modifying Production actions require explicit HITL. Examples include deleting pods and modifying/deleting deployments or ReplicaSets; exact classification is policy-controlled. Future autonomous Production actions require explicit safety review and authorized policy change. An LLM cannot remove the requirement.

## 6. Logical enforcement flow

1. A consuming capability submits an operation or content at an applicable boundary.
2. Input/Output Validator checks applicable structure, schema, and handoff requirements.
3. Prompt Security Engine evaluates untrusted-instruction risk when prompt content is involved.
4. Data Protection Engine checks sensitive data before external provider transmission or another applicable boundary.
5. Policy Engine evaluates centralized policies.
6. Authorization Manager resolves agent, tool/action, data, and resource permissions.
7. Risk Assessment Engine classifies risk and environment controls.
8. HITL Enforcement Manager enforces approval when required.
9. Guardrails returns the standardized decision and metadata.
10. Audit & Compliance Manager records the decision.
11. Only after `ALLOW`, or valid approval followed by required revalidation, may the consuming capability proceed to its execution component.

This is a logical flow, not a requirement that every component run for every request. Applicable checks depend on operation, content, trust boundary, and risk.

## 7. Failure handling

- Guardrails unavailable: protected operations fail closed.
- Policy cannot be evaluated: do not authorize by default.
- Required approval unavailable, expired, rejected, or invalid: restricted action remains blocked.
- Required durable audit cannot be persisted: protected operation remains blocked where mandatory audit applies.
- Invalid/malicious content is rejected, quarantined, or handled according to policy; it cannot silently bypass validation.
- Never expose secrets in errors, prompts, or audit records.

## 8. Performance

Use risk-based checks at appropriate boundaries. Bounded caching is permitted only where policy-version and revocation semantics remain safe. Sensitive/high-impact operations require current applicable checks. No optimization may bypass mandatory authorization, approval, data protection, or policy enforcement.

## 9. Capability boundaries

- Supervisor owns investigation orchestration.
- Specialist Agents own specialist task execution.
- Agent Registry owns agent definitions and capabilities.
- MCP Registry owns tool definitions and schemas.
- Tool Integration owns tool invocation.
- Agent Communication owns communication delivery/contracts.
- Workflow Coordinator owns execution tracking and pause/resume.
- Model Provider Router owns model/provider invocation; Guardrails enforces data-protection policy before external transmission.
- Incident Management owns incident integration/lifecycle.
- Evaluation measures investigation quality and does not replace security enforcement.
  Guardrails may enforce explicit security policies across these capabilities but does not absorb their primary responsibilities. Tool-call budgets, execution time, model budgets, and agent-loop control remain with their relevant execution/orchestration/communication owners unless explicitly defined as security policies.

## 10. Audit data minimization

Record every enforcement decision. Allow records are compact; denials/violations and HITL records are detailed. Avoid duplicating telemetry, prompts, logs, or evidence payloads. Use references and define retention/archival controls during implementation.
