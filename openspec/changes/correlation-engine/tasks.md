# Tasks: Correlation Engine

## 1. Capability Foundation and Contracts

- [ ] 1.1 Establish the Correlation Engine module and public interface.
- [ ] 1.2 Define normalized alert/incident input contract from Incident Management.
- [ ] 1.3 Define result contract: candidate references, evidence references, rationale, uncertainty, strategy/version, timestamps.
- [ ] 1.4 Define stable request/input identities and idempotent processing semantics.
- [ ] 1.5 Define error and incomplete-evidence result semantics.

## 2. Correlation Processing

- [ ] 2.1 Implement processing for normalized alert and incident references.
- [ ] 2.2 Integrate available service identity and dependency information.
- [ ] 2.3 Integrate approved access to metrics, traces, and logs through existing interfaces.
- [ ] 2.4 Implement candidate relationship generation using available evidence.
- [ ] 2.5 Ensure temporal proximity alone cannot establish a shared failure.
- [ ] 2.6 Represent no-candidate, incomplete-evidence, and conflicting-evidence outcomes explicitly.
- [ ] 2.7 Attach concise rationale and supporting evidence references to candidates.

## 3. Supervisor Integration

- [ ] 3.1 Define how correlation results are made available to Supervisor.
- [ ] 3.2 Ensure Supervisor evaluates candidates and decides whether investigation is required.
- [ ] 3.3 Ensure correlation does not assert final root cause or investigation completion.
- [ ] 3.4 Preserve correlation/request identifiers across Incident Management → Correlation Engine → Supervisor.

## 4. Persistence and Traceability

- [ ] 4.1 Define correlation result persistence using existing AI platform PostgreSQL.
- [ ] 4.2 Persist input/candidate references, evidence references, rationale metadata, and strategy/version.
- [ ] 4.3 Store telemetry references rather than duplicate full metrics, logs, or traces.
- [ ] 4.4 Add traceability for requests, outcomes, and failures.

## 5. Security and Reliability

- [ ] 5.1 Integrate approved data-access interfaces and applicable Guardrails policies.
- [ ] 5.2 Handle duplicate input delivery idempotently.
- [ ] 5.3 Handle unavailable/delayed evidence without fabricating evidence.
- [ ] 5.4 Ensure failures do not alter OneUptime status or corrupt Incident Management records.
- [ ] 5.5 Add bounded retry/recovery where appropriate for transient evidence-source failures.

## 6. Evaluation and Testing

- [ ] 6.1 Add tests for input validation, identity, and idempotency.
- [ ] 6.2 Test related alerts supported by dependency and telemetry evidence.
- [ ] 6.3 Test that time proximity alone is insufficient.
- [ ] 6.4 Test no-candidate, incomplete, conflicting, and unavailable evidence.
- [ ] 6.5 Add contract tests for Incident Management input and Supervisor output.
- [ ] 6.6 Verify Correlation Engine cannot update OneUptime incident lifecycle state.
- [ ] 6.7 Add evaluation scenarios for correlation quality and evidence traceability.
- [ ] 6.8 Validate alert → Incident Management → Correlation Engine → Supervisor end-to-end flow.

## 7. Operational Readiness

- [ ] 7.1 Add structured logs and metrics for volume, latency, outcomes, and failures.
- [ ] 7.2 Expose correlation strategy/version in results and operational telemetry.
- [ ] 7.3 Document configuration and recovery procedures.
- [ ] 7.4 Validate duplicate delivery, delayed evidence, and transient dependency failures.
