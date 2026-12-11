# Context Engineering — Technical Design

## 1. Purpose

Context Engineering provides reusable context-management capabilities to the Supervisor and specialist agents.

Its responsibility is to ensure that LLM-driven components receive relevant, structured, correlated and traceable information within their available context budgets.

## 2. Architecture and ownership

### Component responsibilities

| Component            | Responsibility                                               |
| -------------------- | ------------------------------------------------------------ |
| Supervisor           | Owns overall investigation context                           |
| Specialist Agents    | Own their task-specific working context                      |
| Context Engineering  | Provides shared context-management capabilities and policies |
| Workflow Coordinator | Manages workflow execution, checkpoints and recovery         |
| Agent Communication  | Owns agent-to-agent message delivery                         |
| Tool Integration     | Provides controlled access to approved tools                 |
| Evidence Sources     | Own original telemetry and operational records               |

Context Engineering SHALL NOT own overall investigation state or specialist execution state.

## 3. High-level architecture

```mermaid
flowchart TB
    subgraph AGENTS["LLM-Driven Agents"]
        SUP["Supervisor Agent<br/>Investigation Context"]
        OBS["Observability Agent<br/>Task Context"]
        K8S["Kubernetes Agent<br/>Task Context"]
    end

    CE["Centralized Context Engineering"]

    subgraph CAP["Shared Context Capabilities"]
        RET["Context Retrieval"]
        SEL["Context Selection"]
        COR["Context Correlation"]
        ASM["Context Assembly"]
        TOK["Token Budget Management"]
        PER["Context Persistence"]
        LIFE["Context Lifecycle"]
        ISO["Context Isolation"]
        TRACE["Context Traceability"]
    end

    subgraph SOURCES["Evidence Sources"]
        PROM["Prometheus"]
        JAEGER["Jaeger"]
        LOGS["Application Logs"]
        KUBE["Kubernetes"]
        HIST["Incident History"]
    end

    COMM["Agent Communication"]
    WC["Workflow Coordinator"]

    SUP <--> CE
    OBS <--> CE
    K8S <--> CE

    CE --> CAP
    RET --> SOURCES
    SEL --> COR
    COR --> ASM
    ASM --> TOK
    PER --> LIFE
    ISO --> TRACE

    OBS <--> COMM
    K8S <--> COMM
    SUP <--> COMM

    WC -.->|"Execution coordination only"| AGENTS
```

The diagram represents logical responsibilities, not mandatory deployment boundaries. The capability may be implemented as internal modules within the AI platform application.

## 4. Context ownership model

Context ownership is distributed while context-management capabilities are centralized.

### Centralized responsibilities

Context Engineering owns shared:

- Retrieval mechanisms.
- Selection policies.
- Correlation mechanisms.
- Context assembly.
- Token-budget policies.
- Persistence and freshness mechanisms.
- Isolation and traceability controls.

### Distributed responsibilities

| Owner               | Context responsibility                          |
| ------------------- | ----------------------------------------------- |
| Supervisor          | Overall investigation context                   |
| Observability Agent | Its task-specific working context               |
| Kubernetes Agent    | Its task-specific working context               |
| Other specialists   | Their respective task-specific working contexts |

Context Engineering provides the common mechanisms but does not become the owner of every agent's working context.

## 5. Context retrieval

Agents submit context requests based on their assigned investigation objectives.

### Context request

The logical request should support:

- Incident ID.
- Task ID.
- Requesting agent ID.
- Investigation objective.
- Affected service or component.
- Relevant time window.
- Required evidence categories.
- Additional retrieval requirements.

### Retrieval sources

| Source           | Example information                                           |
| ---------------- | ------------------------------------------------------------- |
| Prometheus       | RED metrics, resource metrics and historical baselines        |
| Jaeger           | Distributed traces and service interactions                   |
| Application logs | Errors, exceptions and diagnostic events                      |
| Kubernetes       | Pod health, resource usage, events and deployment information |
| Incident History | Previous incidents, findings and known patterns               |
| Documents        | Relevant operational and technical documentation              |

### Retrieval strategy

1. Receive the agent's context request.
2. Identify relevant evidence sources.
3. Retrieve evidence using approved retrieval interfaces.
4. Preserve source references and timestamps.
5. Return evidence for selection and further processing.
6. Support incremental retrieval when new investigation questions arise.

Retrieval SHALL be objective-driven rather than attempting to retrieve all available telemetry at investigation startup.

## 6. Context selection

Context Selection reduces irrelevant information before LLM assembly.

### Selection mechanisms

- Deterministic filtering.
- Rule-based prioritization.
- Semantic relevance where appropriate.
- Deduplication.
- Temporal relevance.
- Evidence diversity.
- Contradiction preservation.

### Selection principles

Severity SHALL NOT be the sole prioritization factor.

Evidence with low severity may still have high diagnostic value.

Conflicting evidence must be preserved where relevant so that the LLM does not receive a misleading one-sided view.

LLM evaluation of every individual retrieved record is not required.

## 7. Context correlation

Context Correlation identifies relationships between evidence items from different sources.

### Correlation mechanisms

| Mechanism                      | Purpose                                                |
| ------------------------------ | ------------------------------------------------------ |
| Timestamp correlation          | Identify events occurring within related time windows  |
| Trace ID correlation           | Connect distributed request execution                  |
| Service dependency correlation | Understand upstream/downstream relationships           |
| Metric-log correlation         | Relate metric anomalies to relevant application events |
| Cross-source correlation       | Combine related evidence across telemetry sources      |

### Correlation strategy

1. Apply deterministic correlation using available identifiers and relationships.
2. Identify temporal and dependency relationships.
3. Preserve supporting evidence references.
4. Identify ambiguous or conflicting relationships.
5. Provide correlated evidence for subsequent agent reasoning.

LLM reasoning MAY assist when deterministic relationships are insufficient.

Correlation does not establish causation by itself. The Supervisor retains ownership of the overall root-cause assessment.

## 8. Standard context assembly

All agents use a common logical context structure, with agent-specific extensions where required.

### Proposed logical context structure

| Section              | Contents                                          |
| -------------------- | ------------------------------------------------- |
| Investigation        | Incident ID, task ID and objective                |
| Instructions         | Agent-specific investigation requirements         |
| Scope                | Affected services and relevant time window        |
| Findings             | Existing structured findings                      |
| Evidence             | Selected and correlated evidence                  |
| Hypotheses           | Current possible explanations                     |
| Unresolved Questions | Missing evidence and open investigation questions |
| History              | Relevant previous investigation context           |
| Provenance           | Source references and timestamps                  |
| Budget Metadata      | Token allocation and usage information            |

This is a logical contract, not a finalized serialization format.

### Assembly principles

- Maintain a consistent structure across agents.
- Preserve evidence provenance.
- Represent facts separately from hypotheses.
- Include relevant historical findings.
- Avoid unnecessary duplication.
- Respect token-budget limits.

## 9. Token budget management

Context Engineering provides a common token-budget policy for all LLM-driven agents.

### Budget allocation

The available context window must account for:

- System instructions.
- Agent instructions.
- Investigation context.
- Selected evidence.
- Expected model output.

Exact token allocations are configurable based on the selected model and agent requirements.

### Budget handling

When the selected evidence exceeds the available budget:

1. Prioritize evidence by diagnostic relevance.
2. Preserve important findings and contradictory observations.
3. Include concise evidence summaries where appropriate.
4. Retain references for additional retrieval.
5. Never silently truncate critical evidence.

Token usage and allocation information should be observable.

## 10. Context persistence

Context Engineering supports persistence and reuse of structured context information.

### Persisted information

- Structured investigation findings.
- Relevant hypotheses.
- Unresolved questions.
- Evidence references.
- Provenance and timestamps.
- Relevant context metadata.

Original telemetry SHALL remain in its source system. Context Engineering should retain references and useful structured information rather than duplicating large raw telemetry datasets unnecessarily.

### Incremental updates

New findings should update existing context without rebuilding the entire investigation context.

Context persistence is separate from specialist execution-state and checkpoint ownership.

The physical persistence technology and retention policy remain implementation decisions.

## 11. Context lifecycle

Evidence freshness must be maintained throughout an investigation.

### Lifecycle behaviour

- Track original event timestamps and retrieval timestamps.
- Identify stale evidence.
- Refresh evidence when current information is required.
- Preserve historical evidence for comparison.
- Maintain provenance when evidence is updated.

Historical observations must not be overwritten merely because newer observations become available.

## 12. Context isolation

Context isolation protects concurrent investigations and independent agent tasks.

### Isolation boundaries

- Incident ID identifies the overall investigation context.
- Task ID identifies specialist-specific working context.
- Agent identity identifies the owner of task-specific context.
- Authorized handoffs control cross-agent information sharing.

Context retrieval and persistence operations must enforce the applicable incident and task boundaries.

## 13. Context handoff

Context handoff uses the existing Agent Communication capability.

Context Engineering is responsible for preparing structured findings for transfer. Agent Communication is responsible for message delivery, acknowledgement, retries and communication reliability.

### Handoff payload

A logical handoff should contain:

- Incident ID.
- Source task ID.
- Originating agent ID.
- Relevant findings.
- Supporting evidence references.
- Event and retrieval timestamps.
- Confidence information.
- Unresolved questions.
- Relevant hypotheses.

Complete agent conversation histories should not be transferred by default.

## 14. Context traceability

Important findings must be traceable to their supporting evidence.

### Provenance information

- Original source system.
- Evidence reference or query information.
- Original event timestamp.
- Retrieval timestamp.
- Incident and task identifiers.
- Relevant filtering, correlation and summarization transformations.

Derived findings should retain links to their supporting evidence.

## 15. Failure handling

| Failure                     | Expected behaviour                                                 |
| --------------------------- | ------------------------------------------------------------------ |
| Evidence source unavailable | Report incomplete retrieval and preserve available evidence        |
| Partial retrieval           | Return available evidence with source and completeness information |
| Invalid evidence            | Exclude or explicitly flag invalid information                     |
| Token budget exceeded       | Reprioritize evidence and retain references for further retrieval  |
| Persistence failure         | Report persistence failure without claiming the update succeeded   |
| Stale evidence              | Mark stale and request refresh when required                       |
| Context isolation violation | Reject the operation                                               |
| Handoff failure             | Use Agent Communication's delivery and recovery mechanisms         |

Missing evidence must not be silently represented as evidence of absence.

## 16. Observability

Reuse the platform's existing Prometheus, Grafana, structured logging and distributed tracing infrastructure.

Monitor:

- Context retrieval volume and latency.
- Retrieval failures and partial results.
- Selection and filtering outcomes.
- Evidence correlation activity.
- Context assembly latency.
- Token budget allocation and consumption.
- Context persistence success and failure.
- Evidence freshness.
- Context handoff preparation.
- Context isolation violations.

## 17. Implementation boundaries

V1 SHALL focus on the agreed reusable context-management capabilities.

It SHALL NOT introduce:

- A separate LLM agent for context management.
- A centralized owner of all agent working contexts.
- A replacement for Supervisor investigation orchestration.
- A replacement for Workflow Coordinator checkpoints.
- A replacement for Agent Communication.
- Unnecessary duplication of telemetry storage.
- Unbounded retrieval or context assembly.
- An assumption that temporal correlation proves causation.
