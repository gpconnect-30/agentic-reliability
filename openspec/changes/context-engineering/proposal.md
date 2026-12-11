# Context Engineering

## Summary

Introduce a centralized, reusable Context Engineering capability for the AI platform.

The capability manages how information is retrieved, selected, correlated, assembled, persisted and delivered to LLM-driven agents during incident investigations.

It ensures that agents receive relevant, structured and traceable information while respecting token budgets and maintaining context isolation.

## Motivation

The platform uses a Supervisor and multiple specialist agents to investigate microservices incidents.

These agents consume information from different sources, including Prometheus, Jaeger, application logs, Kubernetes and incident history.

Without centralized context management:

- Agents may retrieve excessive and irrelevant information.
- Token consumption may increase unnecessarily.
- Different agents may implement inconsistent retrieval and filtering logic.
- Important evidence may be lost during summarization.
- Investigation context may be rebuilt repeatedly.
- Stale or contradictory information may affect reasoning.
- Context may leak between concurrent investigations.

Context Engineering provides reusable context-management capabilities while preserving distributed ownership of agent-specific working context.

## Scope

### In scope

- Centralized context-management capabilities and policies.
- Objective-driven and incremental evidence retrieval.
- Hybrid evidence selection and prioritization.
- Deterministic evidence correlation.
- Standardized LLM context assembly.
- Shared token-budget management.
- Structured context persistence and incremental updates.
- Evidence freshness and context lifecycle management.
- Incident and task-level context isolation.
- Structured context handoff between agents.
- Evidence traceability and provenance.
- Context retrieval and processing observability.

### Out of scope

- Overall investigation strategy and root-cause decisions.
- Agent execution state and workflow checkpoints.
- Agent lifecycle and agent definition management.
- MCP server catalogue and tool invocation.
- Agent-to-agent message delivery.
- Ownership of original telemetry data.
- Automatic remediation.
- LLM model hosting and infrastructure.

## Architectural boundaries

- Supervisor owns the overall investigation context.
- Each specialist owns its task-specific working context.
- Context Engineering provides centralized reusable context capabilities and common policies.
- Workflow Coordinator owns execution coordination, not reasoning context.
- Agent Communication owns agent-to-agent message delivery.
- Context handoff uses Agent Communication rather than introducing a separate messaging mechanism.
- Original telemetry remains owned by its respective source systems.

## Expected outcome

Agents can request relevant information for their investigation objectives, receive structured and correlated evidence within token limits, maintain their working context across investigation steps, and exchange traceable findings without sharing entire conversation histories.
