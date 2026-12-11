# Agentic AI Microservices Reliability Platform

An enterprise-oriented Agentic AI platform for investigating microservices incidents, identifying probable root causes, analyzing service impact and producing evidence-backed recommendations.

## Project Vision

Traditional monitoring systems detect service degradation and generate alerts. This project adds an intelligent investigation layer that can:

- Understand incoming incidents and alerts.
- Correlate related alerts and service dependencies.
- Investigate metrics, traces and logs.
- Dynamically select appropriate specialist agents.
- Identify probable root causes and affected services.
- Consolidate findings with supporting evidence.
- Produce actionable recommendations.

The objective is not simply to build an AI chatbot. It is to engineer a reliable, observable, secure and evaluable agentic system.

## Project Scope

### V1 — Read-only Investigation

- Alert and incident integration.
- Multi-agent investigation.
- Metrics, traces and log analysis.
- Root-cause and blast-radius analysis.
- Evidence-backed recommendations.
- Asynchronous quality evaluation.

No state-changing remediation in V1.

### V2 — Controlled Remediation

- Approved remediation actions.
- Human-in-the-Loop approval.
- Risk-based authorization.
- Durable execution and recovery.
- Post-remediation verification.
- Auditability.

## Repository Structure

This project uses two independent repositories.

### 1. Logistics Microservices Repository

The system under investigation.

Contains:

- Frontend API
- Rating API
- Shipment API
- Tracking API
- PostgreSQL
- Redis and Redis Streams
- Transactional outbox
- OpenTelemetry
- Prometheus
- Jaeger
- Grafana
- Load generation and failure simulation

**Status:** Microservices and observability foundation completed.

### 2. AI Reliability Platform Repository

This repository contains the agentic AI application.

**Location:** `~/Desktop/agentic-reliability`

It owns:

- Supervisor and agent orchestration.
- Agent definitions and registry.
- Specialist-agent execution.
- Agent Factory.
- Agent communication.
- MCP tool registry and tool integration.
- Incident Management integration.
- Correlation Engine.
- Guardrails.
- Evaluation.
- Workflow execution and persistence.

## High-Level Architecture

```text
                 Alert Sources
                (Prometheus /
                 Alertmanager)
                       |
                       v
              Incident Management
                 (OneUptime)
                       |
                       v
                Correlation Engine
                       |
                       v
                 Supervisor Agent
                       |
             Workflow Coordinator
                       |
             +---------+---------+
             |         |         |
             v         v         v
         Observability Kubernetes Other
            Agent       Agent    Specialists
             |           |         |
             +-----------+---------+
                         |
                  Tool Integration
                         |
                    MCP Registry
                         |
             Logistics Microservices
             Metrics / Traces / Logs
                         |
                         v
                Investigation Result
                         |
                    Evaluation
```

Guardrails enforce applicable security and authorization policies across the platform. Agent Communication provides reliable communication contracts. Agent Registry supplies approved agent definitions.

## Core Architecture Principles

### Supervisor Agent

The intelligent orchestrator. It plans investigations, selects specialists, evaluates findings and owns the overall investigation state.

### Workflow Coordinator

A deterministic Python application component. It handles task dispatch, execution tracking, pause/resume, checkpoints and recovery.

**Principle:** Supervisor decides what should happen; Workflow Coordinator ensures execution progresses reliably.

### Specialist Agents

Execute approved investigation tasks and report findings. Each specialist owns its individual task execution state.

Initial specialists:

- Observability Agent
- Kubernetes Agent

### Agent Registry and Agent Factory

The registry stores approved specialist definitions. Agent Factory creates runtime instances from those approved definitions. Runtime agents cannot invent or approve new agent definitions.

### Tool Integration and MCP Registry

MCP Registry owns tool definitions and metadata. Tool Integration handles controlled invocation. Agents access only approved tools.

### Incident Management and Correlation Engine

Incident Management integrates with OneUptime and manages incident-related operations. Correlation Engine identifies candidate relationships between alerts and incidents. The Supervisor evaluates evidence and makes investigation decisions.

### Guardrails

Centralized security and policy enforcement across the platform, including authorization, risk controls, prompt security, sensitive-data protection and HITL enforcement.

### Evaluation

Measures investigation quality through deterministic checks, LLM-as-Judge, human review, quality metrics and regression gates.

## Implementation Capabilities

The current implementation includes 10 capabilities:

1. Agent Orchestration
2. Agent Registry
3. Specialist Agents
4. Agent Communication
5. MCP Registry
6. Tool Integration
7. Incident Management
8. Correlation Engine
9. Evaluation
10. Guardrails

**Deferred:** Advanced Context Engineering is planned for Post-V2. Basic task and incident context handling remains necessary in V1.

## Technology Direction

- Python for the AI platform.
- PostgreSQL for platform persistence.
- MCP for agent-to-tool integration.
- A2A-style communication contracts for agent-to-agent interaction.
- OpenTelemetry, Prometheus, Jaeger and Grafana for observability.
- OneUptime for incident management.
- Ollama and compatible external model providers through a provider-neutral interface.
- OpenSpec for specification-driven development.
- GitHub Copilot Agent mode for implementation assistance.

## Engineering Approach

- Architecture and requirements are maintained through OpenSpec.
- Each capability has proposal, specification, design and task artifacts.
- Implementation is incremental and test-driven.
- Real telemetry and controlled failure scenarios validate investigation behaviour.
- Security, reliability, evaluation and auditability are part of the engineering design.
- The AI platform and logistics microservices remain separate repositories.

## Roadmap

See [roadmap.md](roadmap.md) for implementation phases, V1/V2 scope and delivery milestones.

## Target

**January 15, 2027 — Working V1 demonstration.**

An alert enters the platform, specialists investigate using real evidence, and the Supervisor produces an evidence-backed investigation result.
