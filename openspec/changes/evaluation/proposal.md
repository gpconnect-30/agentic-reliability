# Change: Evaluation Engine

## Why

The Agentic AI Microservices Reliability Platform needs repeatable, evidence-based measurement of investigation quality. Changes to agents, prompts, models, tools, and software must be evaluated for regressions before release and monitored during real investigations.

## What Changes

- Add asynchronous offline and online evaluation.
- Separate deterministic checks from qualitative LLM-as-Judge assessment.
- Maintain an immutable, versioned Golden Evaluation Dataset.
- Calculate 20 metrics, three dimension scores, and an overall 0–100 score.
- Apply configurable quality thresholds, critical-failure overrides, and regression policies.
- Persist immutable results in the existing AI platform PostgreSQL database.
- Route LLM evaluation through configurable, provider-agnostic model selection.
- Publish quality, reliability, latency, and cost reporting to Grafana.
- Use targeted human review to measure evaluator reliability.

## Scope

### V1

Evaluation Orchestrator (deterministic Python component), asynchronous offline/online jobs, Deterministic Evaluator, LLM-as-Judge, Golden Dataset Manager, Model Provider Router, Scoring Engine, Quality Gate, PostgreSQL repository, Grafana reporting, regression comparison, and selected human review without requiring a dedicated review UI.

Initial thresholds: 80/100 for further testing and 85/100 production target. These are initial targets to validate against the Golden Dataset. Critical violations such as fabricated/unsupported evidence and unauthorized tool invocation fail the gate regardless of average score.

### V2

Synchronous critical safety checks before state-changing remediation actions. Full investigation evaluation remains asynchronous.

### Out of scope

Evaluation does not orchestrate investigations or agents, decide incident root cause or lifecycle, or perform remediation. No new database. No assumption that an LLM Judge is inherently correct or independent.

## Expected Outcome

Investigation quality can be measured consistently, regressions detected before release, results reproduced from versioned inputs, and quality/cost trends observed without delaying investigation completion.
