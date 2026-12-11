# Change: Correlation Engine

## Why

The platform needs a dedicated capability to identify potentially related alerts and incidents across the logistics microservices environment. Incident Management owns alert intake, normalization, deduplication, and incident lifecycle operations. Correlation is a distinct analytical responsibility. Keeping it independent allows correlation strategies to evolve without changing incident lifecycle management.

## What Changes

- Introduce Correlation Engine as an independently owned capability.
- Consume normalized alert and incident references published by Incident Management.
- Analyze candidate relationships using available service dependency and observability evidence.
- Return candidate relationships with supporting evidence references, rationale, and uncertainty to Supervisor.
- Persist correlation result metadata and provenance in the existing AI platform PostgreSQL, without duplicating full telemetry.
- Define contracts with Incident Management, Supervisor, observability integrations, and platform persistence.

## In Scope

- Identify candidate relationships across alerts and incidents that may share an underlying service degradation or failure pattern.
- Use available service dependencies, affected services, metrics, traces, logs, and temporal context.
- Return explainable, traceable candidates with confidence/strength or explicit uncertainty.
- Handle incomplete, conflicting, duplicate, and late-arriving evidence.
- Evolve correlation strategies independently from Incident Management.

## Out of Scope

- Alert reception, validation, normalization, deduplication, or retry handling.
- Creating, updating, resolving, or closing OneUptime incidents.
- Owning incident status or lifecycle history.
- Declaring root cause, deciding investigation strategy, or deciding investigation completion.
- Dispatching specialists, managing workflows, or executing remediation.
- Replacing observability systems or storing duplicate full telemetry.
- Introducing a separate database in V1.

## Expected Outcome

Incident Management remains focused on alert and incident operations. Correlation Engine independently identifies evidence-backed candidate relationships. Supervisor evaluates those candidates and makes investigation decisions.
