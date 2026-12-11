# Tasks: Guardrails

## 1. Contracts and foundation

- [ ] 1.1 Define standardized enforcement request contract.
- [ ] 1.2 Define `ALLOW`, `DENY`, and `REQUIRE_APPROVAL` response contract.
- [ ] 1.3 Define policy IDs, versions, applicability, and environment scope.
- [ ] 1.4 Define correlation and audit identifiers.
- [ ] 1.5 Define fail-closed behavior and mandatory-audit persistence semantics.
- [ ] 1.6 Confirm boundaries with Supervisor, Specialist Agents, Agent Registry, MCP Registry, Tool Integration, Agent Communication, Workflow Coordinator, Model Provider Router, and Incident Management.

## 2. Policy Engine and Authorization Manager

- [ ] 2.1 Implement centralized policy evaluation.
- [ ] 2.2 Implement agent-level authorization.
- [ ] 2.3 Implement tool/action authorization.
- [ ] 2.4 Implement data/resource authorization for services, namespaces, and environments.
- [ ] 2.5 Integrate with Agent Registry and MCP Registry metadata.
- [ ] 2.6 Implement policy versioning and controlled updates.
- [ ] 2.7 Test deny-by-default behavior when policy evaluation is unavailable or incomplete.

## 3. Risk Assessment and HITL Enforcement

- [ ] 3.1 Define centralized action risk classifications.
- [ ] 3.2 Implement Development/Production risk policy.
- [ ] 3.3 Enforce current Production HITL requirements for destructive/modifying actions.
- [ ] 3.4 Implement `REQUIRE_APPROVAL` and approval-reference contract.
- [ ] 3.5 Integrate with Workflow Coordinator pause/resume.
- [ ] 3.6 Ensure rejection, expiry, invalidity, or approval unavailability blocks execution.
- [ ] 3.7 Revalidate policy/authorization as required after approval.
- [ ] 3.8 Test that agents/LLMs cannot bypass or self-approve restricted actions.

## 4. Prompt Security Engine

- [ ] 4.1 Define trust labels for trusted instructions, platform context, validated task input, and untrusted evidence.
- [ ] 4.2 Implement structured prompt-input security contract.
- [ ] 4.3 Define injection handling for alerts, logs, Kubernetes events, telemetry, documents, and agent content.
- [ ] 4.4 Ensure untrusted evidence cannot override trusted instructions.
- [ ] 4.5 Test direct and indirect prompt-injection attempts.

## 5. Input/Output Validator

- [ ] 5.1 Define agent input/output contracts.
- [ ] 5.2 Validate structured payload schemas and required fields.
- [ ] 5.3 Validate inter-agent handoffs at relevant boundaries.
- [ ] 5.4 Define reject/quarantine behavior for invalid payloads.
- [ ] 5.5 Test malformed, incomplete, and unexpected outputs.

## 6. Data Protection Engine

- [ ] 6.1 Define sensitive-data categories and handling policies.
- [ ] 6.2 Detect credentials, secrets, and configured sensitive production data before external LLM transmission.
- [ ] 6.3 Implement configured block, redact, or mask behavior.
- [ ] 6.4 Prevent secrets in prompts, errors, and audit records.
- [ ] 6.5 Test sensitive-data detection and handling.

## 7. Audit & Compliance Manager

- [ ] 7.1 Define audit event schema and correlation metadata.
- [ ] 7.2 Persist compact successful-decision records.
- [ ] 7.3 Persist detailed denial, violation, and HITL records.
- [ ] 7.4 Link approval outcomes to originating enforcement requests.
- [ ] 7.5 Add Guardrails-owned tables to existing PostgreSQL.
- [ ] 7.6 Reference existing evidence/telemetry instead of duplicating payloads.
- [ ] 7.7 Define retention, archival, and query requirements.
- [ ] 7.8 Test behavior when mandatory audit persistence is unavailable.

## 8. Integration and reliability

- [ ] 8.1 Integrate enforcement interfaces with consuming capabilities.
- [ ] 8.2 Ensure Tool Integration executes only after `ALLOW` or valid approval plus revalidation.
- [ ] 8.3 Integrate data protection before external model-provider transmission.
- [ ] 8.4 Verify risk-based checks at appropriate boundaries.
- [ ] 8.5 Implement bounded caching only where versioning/revocation remain safe.
- [ ] 8.6 Test fail-closed behavior for Guardrails, policy, approval, and required audit failures.
- [ ] 8.7 Add unit, integration, and security tests for all components.
- [ ] 8.8 Verify standardized decision contract across consumers.

## 9. V2 and future policy evolution

- [ ] 9.1 Integrate Guardrails with controlled remediation.
- [ ] 9.2 Verify current Production destructive/modifying actions require HITL.
- [ ] 9.3 Define explicit policy review and approval before reducing Production HITL.
- [ ] 9.4 Verify no agent/LLM can independently change policy or bypass approval.
