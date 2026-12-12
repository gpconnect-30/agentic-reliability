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
           +-----------+-----------+
           |           |           |
           v           v           v
      Observability Kubernetes Other
         Agent       Agent    Specialists
           |           |           |
           +-----------+-----------+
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
- FastAPI for backend APIs.
- React and TypeScript for the planned frontend.
- PostgreSQL for platform persistence.
- SQLAlchemy for database interaction.
- Alembic for database migrations.
- Kubernetes for application infrastructure.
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

## Local Application Setup

The initial application foundation is a single modular FastAPI application. Capability modules will live inside this application; this foundation does not introduce separate microservices or agent/orchestration behaviour.

### Project Layout

```text
agentic-reliability/
├── k8s/                         Kubernetes manifests
├── migrations/                  Alembic environment and revisions
├── openspec/                    Specifications and changes
├── src/
│   └── agentic_reliability/
│       ├── api/                  HTTP routes, including health
│       ├── db/                   SQLAlchemy metadata and connection
│       ├── app.py                FastAPI factory and lifecycle
│       ├── config.py             Environment-based settings
│       ├── logging_config.py     Application logging
│       └── main.py               ASGI entry point
├── tests/
│   ├── unit/                     Unit tests
│   └── integration/              PostgreSQL integration tests
├── .env.example
├── alembic.ini
├── pyproject.toml
└── README.md
```

### Prerequisites

- Python 3.11 or newer.
- Docker Desktop with Kubernetes enabled.
- Kubernetes CLI (`kubectl`, using the `k` shell alias).
- PostgreSQL 16 or newer (deployed through Kubernetes for this project).

### Python Environment Setup

Create and activate a virtual environment, then install the application and development dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
cp .env.example .env
```

### PostgreSQL Deployment on Kubernetes

The AI platform uses a dedicated PostgreSQL instance in the `ai-rel` namespace, separate from the logistics microservices database.

The deployment uses PostgreSQL 16 and a 2Gi PersistentVolumeClaim with the `standard` StorageClass.

Create the namespace:

```bash
k create namespace ai-rel
```

Create the database credentials Secret:

```bash
k create secret generic postgres-credentials \
  -n ai-rel \
  --from-literal=POSTGRES_DB=agentic_reliability \
  --from-literal=POSTGRES_USER=platform \
  --from-literal=POSTGRES_PASSWORD=platform
```

The credentials above are for local development only.

Apply the PostgreSQL resources:

```bash
k apply -f k8s/postgres-pvc.yaml
k apply -f k8s/postgres-deployment.yaml
k apply -f k8s/postgres-service.yaml
```

Verify the deployment:

```bash
k get pods -n ai-rel
k get pvc -n ai-rel
k get svc -n ai-rel
```

Expected PostgreSQL Pod status: `1/1 Running`.

### Connect the Local Application to Kubernetes PostgreSQL

The Python application runs locally during development, while PostgreSQL runs inside Kubernetes.

Use port-forwarding to connect the local application to the Kubernetes Service.

```bash
k port-forward svc/postgres 5432:5432 -n ai-rel
```

Keep the port-forwarding terminal running.

Configure `.env`:

```env
APP_NAME=Agentic AI Reliability Platform
APP_ENVIRONMENT=development
APP_LOG_LEVEL=INFO
APP_DATABASE_URL=postgresql+psycopg://platform:platform@localhost:5432/agentic_reliability
```

The `.env.example` file contains the example configuration. Actual local environment settings belong in `.env`, which is excluded from Git.

### Database Migrations

Apply database migrations:

```bash
alembic upgrade head
```

Alembic manages database schema versioning and migration execution.

The initial foundation migration currently establishes a migration revision but does not create application tables. Application-specific schema changes will be introduced through subsequent migrations.

### Running the Application

Start FastAPI using Uvicorn:

```bash
uvicorn agentic_reliability.main:app --reload
```

The application exposes the following endpoints:

**Health check:**

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{
  "status": "ok",
  "database": "connected"
}
```

The endpoint returns HTTP 503 when PostgreSQL cannot be reached.

**API documentation:**

```text
http://localhost:8000/docs
```

FastAPI Swagger UI is provided for backend API exploration and testing. It is not the product frontend.

### Tests

Run the complete test suite:

```bash
python -m pytest -v
```

Unit tests use temporary SQLite databases where appropriate.

The PostgreSQL integration test requires the Kubernetes PostgreSQL instance to be reachable through port-forwarding.

Run the integration test:

```bash
export TEST_DATABASE_URL="postgresql+psycopg://platform:platform@localhost:5432/agentic_reliability"

python -m pytest tests/integration/ -v
```

The integration test is skipped when `TEST_DATABASE_URL` is not configured.
