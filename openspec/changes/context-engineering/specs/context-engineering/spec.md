# Context Engineering Specification

## ADDED Requirements

### Requirement: Centralized Context Capabilities

The system SHALL provide centralized and reusable context-management capabilities and common policies for all LLM-driven agents.

Agents SHALL use these shared capabilities instead of implementing independent context retrieval, selection, assembly and token-management mechanisms.

#### Scenario: Specialist requests context

- GIVEN a specialist agent has an investigation objective
- WHEN it requests context
- THEN Context Engineering SHALL provide the shared context-management capabilities required to process that request.

#### Scenario: Consistent context policies

- GIVEN multiple agents request context
- WHEN Context Engineering processes their requests
- THEN common context policies SHALL be applied consistently while preserving agent-specific context ownership.

### Requirement: Distributed Context Ownership

The system SHALL preserve distributed ownership of working context.

The Supervisor SHALL own overall investigation context, and each specialist agent SHALL own its task-specific working context.

Context Engineering SHALL provide shared management capabilities without taking ownership of agent execution state or workflow checkpoints.

#### Scenario: Supervisor investigation context

- GIVEN an investigation is active
- WHEN the Supervisor updates investigation findings and hypotheses
- THEN the overall investigation context SHALL remain owned by the Supervisor.

#### Scenario: Specialist working context

- GIVEN a specialist is executing an investigation task
- WHEN it updates its findings and working context
- THEN that task-specific context SHALL remain owned by the specialist.

### Requirement: Objective-Driven Context Retrieval

The system SHALL retrieve evidence based on the requesting agent's investigation objective and context requirements.

Supported evidence sources SHALL include metrics, traces, application logs, Kubernetes information, documents and incident history.

#### Scenario: Retrieve relevant evidence

- GIVEN an agent requests evidence for a specific investigation objective
- WHEN Context Engineering processes the request
- THEN it SHALL retrieve information relevant to that objective from approved evidence sources.

#### Scenario: Time-window-based retrieval

- GIVEN an investigation has an identified incident time window
- WHEN evidence is retrieved
- THEN the retrieval process SHALL consider the relevant time window and historical comparison requirements.

#### Scenario: Incremental retrieval

- GIVEN an agent identifies an additional investigation question
- WHEN further evidence is required
- THEN Context Engineering SHALL support retrieving additional evidence without rebuilding the entire context from scratch.

#### Scenario: Preserve evidence references

- GIVEN evidence is retrieved from an external source
- WHEN the result is returned
- THEN its source and reference information SHALL be preserved for traceability.

### Requirement: Hybrid Context Selection

The system SHALL use a combination of deterministic filtering, rule-based prioritization and semantic relevance where appropriate to select evidence for LLM context.

Selection SHALL consider diagnostic relevance rather than relying on severity alone.

#### Scenario: Filter irrelevant evidence

- GIVEN retrieval returns evidence unrelated to the investigation objective
- WHEN Context Engineering selects evidence
- THEN irrelevant evidence SHALL be excluded from the assembled context.

#### Scenario: Prioritize diagnostic evidence

- GIVEN multiple relevant evidence items are available
- WHEN Context Engineering prioritizes them
- THEN selection SHALL consider their diagnostic relevance and importance to the investigation.

#### Scenario: Deduplicate evidence

- GIVEN retrieval returns repeated or equivalent evidence
- WHEN Context Engineering selects evidence
- THEN unnecessary duplicate evidence SHALL be removed.

#### Scenario: Preserve evidence diversity

- GIVEN relevant evidence exists across multiple telemetry sources
- WHEN Context Engineering selects evidence
- THEN it SHALL preserve relevant evidence from different sources rather than relying exclusively on one source.

#### Scenario: Preserve contradictory evidence

- GIVEN selected evidence contains conflicting observations
- WHEN Context Engineering prepares the context
- THEN the conflicting evidence SHALL be retained or explicitly represented rather than silently discarded.

#### Scenario: Avoid unnecessary LLM selection

- GIVEN deterministic filtering and rule-based selection can identify relevant evidence
- WHEN Context Engineering performs selection
- THEN it SHALL NOT require an LLM evaluation of every individual retrieved record.

### Requirement: Context Correlation

The system SHALL correlate relevant evidence across telemetry sources using deterministic correlation mechanisms first.

Correlation SHALL support timestamps, trace identifiers, service dependencies and other available correlation identifiers.

LLM reasoning MAY be used to evaluate ambiguous relationships when deterministic correlation is insufficient.

#### Scenario: Correlate distributed traces

- GIVEN telemetry contains related trace identifiers and parent-child relationships
- WHEN Context Engineering correlates evidence
- THEN it SHALL identify the associated service interactions.

#### Scenario: Correlate evidence across sources

- GIVEN metrics, logs and traces describe related events
- WHEN their timestamps and correlation identifiers support a relationship
- THEN Context Engineering SHALL represent the relationship in the resulting context.

#### Scenario: Temporal correlation

- GIVEN two services experience abnormal behaviour within similar time windows
- WHEN Context Engineering correlates their evidence
- THEN it SHALL represent the temporal relationship without treating it as proof of causation.

#### Scenario: Ambiguous correlation

- GIVEN deterministic correlation cannot establish a clear relationship
- WHEN additional reasoning is required
- THEN the system MAY use LLM reasoning to evaluate the available evidence and possible relationships.

#### Scenario: Preserve correlation evidence

- GIVEN a relationship has been identified between evidence items
- WHEN the correlated context is assembled
- THEN the supporting identifiers and evidence references SHALL be preserved.

### Requirement: Standardized Context Assembly

The system SHALL assemble LLM-ready context using a standard structure across agents.

The standard structure SHALL support agent-specific sections where necessary.

Context SHALL preserve the investigation objective, relevant findings, hypotheses, unresolved questions, evidence references and timestamps.

#### Scenario: Assemble agent context

- GIVEN relevant evidence has been retrieved, selected and correlated
- WHEN Context Engineering assembles context
- THEN the resulting context SHALL follow the standard structure.

#### Scenario: Agent-specific context

- GIVEN a specialist requires additional domain-specific context fields
- WHEN its context is assembled
- THEN the standard structure SHALL support those agent-specific sections without requiring an entirely different context format.

#### Scenario: Preserve investigation uncertainty

- GIVEN the available evidence supports multiple hypotheses or unresolved questions
- WHEN context is assembled
- THEN those hypotheses and uncertainties SHALL be explicitly represented.

### Requirement: Token Budget Management

The system SHALL enforce shared token-budget policies for LLM context assembly.

Token allocation SHALL account for system instructions, agent instructions, investigation context and selected evidence.

#### Scenario: Allocate token budget

- GIVEN an agent requests LLM-ready context
- WHEN Context Engineering assembles the context
- THEN it SHALL respect the configured token budget for the request.

#### Scenario: Prioritize evidence within budget

- GIVEN selected evidence exceeds the available context budget
- WHEN Context Engineering prepares the context
- THEN evidence SHALL be prioritized according to diagnostic relevance.

#### Scenario: Preserve critical evidence references

- GIVEN the available token budget cannot accommodate all selected evidence
- WHEN context is assembled
- THEN important evidence references SHALL be retained for further retrieval rather than silently truncating critical evidence.

#### Scenario: Shared token policies

- GIVEN multiple agents use Context Engineering
- WHEN token budgets are applied
- THEN common token-management policies SHALL be used consistently.

### Requirement: Context Persistence and Incremental Updates

The system SHALL support persistence of structured findings, relevant hypotheses and evidence references across investigation steps.

Context SHALL be updated incrementally when new evidence or findings become available.

#### Scenario: Persist investigation findings

- GIVEN an agent produces structured investigation findings
- WHEN the findings are accepted for context persistence
- THEN the relevant findings and evidence references SHALL be retained for subsequent investigation steps.

#### Scenario: Reuse existing context

- GIVEN an investigation continues after a previous context update
- WHEN the agent requests context again
- THEN the system SHALL support reusing existing context rather than rebuilding it entirely from scratch.

#### Scenario: Incremental context update

- GIVEN new evidence becomes available
- WHEN context is updated
- THEN the new information SHALL be incorporated without unnecessarily discarding existing relevant findings.

#### Scenario: Separate execution state

- GIVEN an agent persists its working context
- WHEN its execution status or checkpoint is updated
- THEN context persistence SHALL remain separate from the execution-state and checkpoint ownership mechanisms.

### Requirement: Context Lifecycle and Freshness

The system SHALL track evidence timestamps and freshness information.

It SHALL support identifying stale evidence, refreshing information when required and preserving historical observations.

#### Scenario: Identify stale evidence

- GIVEN previously retrieved evidence is no longer current
- WHEN Context Engineering evaluates its freshness
- THEN the evidence SHALL be identified as stale rather than silently treated as current.

#### Scenario: Refresh evidence

- GIVEN an investigation step requires current information
- WHEN the available evidence is stale
- THEN Context Engineering SHALL support retrieving refreshed evidence.

#### Scenario: Preserve historical evidence

- GIVEN earlier evidence is relevant for comparison with current observations
- WHEN context is refreshed
- THEN historical evidence SHALL remain available for comparison.

### Requirement: Context Isolation

The system SHALL isolate investigation context using incident identifiers and specialist working context using task identifiers.

Context sharing SHALL occur only through authorized context handoffs.

#### Scenario: Isolate concurrent incidents

- GIVEN multiple incidents are being investigated concurrently
- WHEN agents retrieve or
