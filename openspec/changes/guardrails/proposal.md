# Change: Guardrails

## Why

The Agentic AI Microservices Reliability Platform needs consistent security and safety enforcement across Supervisor, specialist agents, tools, agent communication, model-provider interactions, and future remediation. Security decisions must not be left to individual agents or duplicated inconsistently.

## What Changes

- Add Guardrails as a logically independent shared Python capability within the AI platform application for V1.
- Centralize policy evaluation and enforcement.
- Enforce agent, tool/action, data, and resource authorization.
- Protect sensitive information before external LLM transmission.
- Validate inputs, outputs, and agent handoffs.
- Protect against prompt injection through structured trust boundaries and untrusted-data handling.
- Classify action risk and apply environment-specific controls.
- Enforce HITL for restricted operations.
- Record enforcement decisions and security events in existing PostgreSQL.
- Return a standardized decision contract to consuming capabilities.

## Scope

### V1

- Shared Python module; no separate Guardrails microservice.
- Eight components: Policy Engine, Authorization Manager, Risk Assessment Engine, HITL Enforcement Manager, Prompt Security Engine, Input/Output Validator, Data Protection Engine, and Audit & Compliance Manager.
- Centralized Development and Production policies.
- Standard response: `ALLOW`, `DENY`, or `REQUIRE_APPROVAL`, with reason, policy reference, risk classification, and correlation ID.
- Compact audit records for successful decisions and richer records for denials, violations, and HITL events.
- Existing PostgreSQL for policy metadata, approval references, and audit records.

### Current Production policy

Production destructive or modifying actions require explicit human approval. An LLM or agent cannot bypass this requirement. Development actions may be autonomous only when centralized policies and authorization allow them.

### V2 / Future

Apply Guardrails to controlled remediation. Future removal of HITL for selected Production actions requires explicit policy change and safety review; an LLM cannot decide to remove or bypass approval.

## Out of Scope

Guardrails does not execute tools/remediation or own agent definitions, tool catalogues, investigation orchestration, specialist execution, communication delivery, or workflow pause/resume. It does not replace Agent Registry, MCP Registry, Tool Integration, Supervisor, Agent Communication, Workflow Coordinator, or Model Provider Router. It is not a general execution-budget or agent-loop manager.

## Expected Outcome

Relevant platform capabilities use a consistent, auditable security enforcement contract. Protected operations fail safely when required policy, authorization, approval, or audit controls cannot be completed.
