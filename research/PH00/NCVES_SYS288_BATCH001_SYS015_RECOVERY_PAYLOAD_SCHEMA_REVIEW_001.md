# NCVES PH-00 / FND-008 Batch001 — SYS-015 Recovery-Payload Schema Proposal and Coverage Review 001

**Artifact:** NCVES_SYS288_BATCH001_SYS015_RECOVERY_PAYLOAD_SCHEMA_REVIEW_001  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE DESIGN PROPOSAL / NOT APPROVED / NOT EXECUTED  
**Formal test ID:** NONE ASSIGNED  
**Related draft case:** FND-014 (referenced, not modified)  
**Normative effect:** NONE  
**Scope:** NCVES-SYS-015 only.

## 1. Objective and exact requirement

System Contract Rev0.3.0 (blob `e6a0bf2f11ac32467db93595202566b9e96cc575`) states:

“Fail visibly. A failed, interrupted, partially completed, or unavailable operation MUST produce an explicit state and recovery information.”

Existing verification text: “fault-injection tests.”

Decision Evidence Request Map 002 explicitly permits a recovery-information schema proposal without Owner decisions. Owner approval is still required for session lifecycle and interruption/resumption/cancellation/reopening semantics. This proposal does not claim that recovery is always possible.

## 2. Source and authority boundaries

1. Lifecycle and State Machine Rev0.1.0 DRAFT, blob `a1320ec57cd117e58fafd9edb472f6f5f704d9c3`, provides independent status dimensions, append-only transition-event concepts, transition guards and projection watermarks. It is not an implemented event store or an approved recovery state machine.
2. Work-Package and Roadmap Model Rev0.1.0 DRAFT, blob `761c9d3389165778124f9a4cd3436fdc8b1f636a`, calls for bounded retry, idempotency, interruption retention, dependency awareness and recovery paths. These remain draft model statements.
3. ConOps Rev0.1.0 DRAFT, blob `b9f8d1af4ebedae43ffd2abfbba468bf8fafcc0f`, distinguishes normal/degraded workflows and session pause, cancellation, reopening and completion. It does not specify a production runtime.
4. FND-014 covers lifecycle start, pause/resume, completion, cancellation, archive, interruption, scope change and exclusions. Its status is RETURN_FOR_REVISION / NOT_EXECUTED; it is partial coverage, not a complete SYS-015 recovery-payload test.
5. Direct Gap Semantic Coverage 001 identifies four distinct clause-defined failure conditions: failed, interrupted, partially completed and unavailable. It records that the recovery payload, state vocabulary and recovery guarantee are undefined.
6. Proposal 004 SYS-015 row keeps the existing rationale/verification disposition and proposes only missing evidence fields. Candidate approval remains NOT_APPROVED.
7. Decision Evidence Request Map 002 lists ODR-PH00-003 and ODR-PH00-014 as dependencies. Owner must approve session lifecycle and interruption/resumption/cancellation/reopening semantics. Reliability/security reviewer and Independent Auditor roles remain separate.

## 3. Proposed recovery payload

The companion CSV defines 18 candidate fields. It is a reviewable design proposal, not a normative schema. The fields are grouped by purpose:

- Identity and execution context: operation_id, run_id, attempt_id.
- Observed state and progress: operation_state, state_observed_at, stage_id.
- Impact and durability: affected_object_refs, last_durable_checkpoint_ref, completed_side_effects, incomplete_or_pending_steps.
- Dependency and retry safety: dependency_failure_refs, retry_safety, retry_identity_and_deduplication.
- Recovery instruction: recovery_action, recovery_preconditions.
- Evidence and communication: diagnostic_evidence_ref, state_transition_history_ref, operator_message.

Every field may be UNKNOWN or explicitly absent where the evidence does not establish a value. A missing field must never silently become “no effect”, “safe to retry” or “recovered”.

## 4. Four required outcome classes

| Clause condition | Candidate explicit state | Minimum additional information | Safety rule |
|---|---|---|---|
| Operation failed | FAILED | failure stage, affected objects, completed side effects, diagnostics, justified recovery action | Failure does not imply rollback. |
| Operation interrupted | INTERRUPTED | interruption observation, last durable checkpoint, unfinished steps, actor/system cause if known | Resume only from a verified checkpoint with compatible state. |
| Operation partially completed | PARTIAL | completed effects, pending steps, per-effect durability, reconciliation status | Never present partial output as complete. |
| Operation unavailable | UNAVAILABLE | unavailable dependency/service/capability, observation time, affected operations, retry condition if known | Do not claim the operation started or failed if it was never invoked. |

The labels are proposed vocabulary only. Owner approval is required before they become normative lifecycle states. UNKNOWN remains necessary where even the outcome class cannot be established.

## 5. Retry and recovery safety rules

1. **No automatic retry from status alone.** First establish whether side effects occurred.
2. **SAFE** may be proposed only when idempotency or absence of side effects is supported by operation-specific evidence.
3. **UNSAFE** means a retry could duplicate or corrupt effects, or the operation is known non-repeatable.
4. **CONDITIONAL** must list exact preconditions, such as deduplication identity, reconciliation, dependency readiness or checkpoint compatibility.
5. **UNKNOWN** is mandatory when effect visibility or retry semantics are not established.
6. A retry attempt must remain linked to the logical operation and prior attempt. Same idempotency key with a different payload must not be silently deduplicated.
7. A compensation action is not a rollback unless the compensation's effects and completeness are independently verified.
8. A checkpoint reference is valid only when durable storage and integrity are verified. In-memory progress, a log line or a generated file is not proof of durable checkpointing.
9. Dependency correlation is not proof of causation; record the observed dependency state and causal confidence separately.
10. Diagnostics must use protected references and redaction/access controls. Never expose credentials or restricted data in a user-facing error message.

## 6. Failure-injection coverage proposal

These are candidate scenario dimensions for later refinement under existing FND-014; no new test ID is assigned.

| Scenario | Injected condition | Expected observable result | Required oracle evidence |
|---|---|---|---|
| SYS015-T01 | Failure before any durable effect | FAILED or UNKNOWN, with no side effect claimed unless independently observed | Invocation/run identity, stage, side-effect observation |
| SYS015-T02 | Interruption after a verified checkpoint | INTERRUPTED, checkpoint reference and pending-step list | Durable checkpoint read-back and state compatibility |
| SYS015-T03 | Failure after one or more side effects | PARTIAL or FAILED with per-effect outcomes and reconciliation requirement | Independent effect inventory; no false rollback claim |
| SYS015-T04 | Required dependency unavailable before invocation | UNAVAILABLE, dependency reference, no fictitious run | Dependency observation and invocation evidence |
| SYS015-T05 | Retry with same key and same payload | Result consistent with explicitly configured idempotency semantics | Operation-specific idempotency oracle |
| SYS015-T06 | Retry with same key and different payload | Reject or block; never silently merge effects | Payload identity comparison and raw rejection evidence |
| SYS015-T07 | Checkpoint is missing, corrupt or incompatible | BLOCKED/UNKNOWN; no resume claim | Checkpoint verification failure |
| SYS015-T08 | Diagnostics contain secret-like material | User-visible message redacted; protected diagnostics remain access-controlled | Redaction test plus access-policy evidence |

The T01–T08 labels are local proposal row labels, not formal test IDs. Existing FND-014 remains the controlled test identifier unless the Owner-approved test register is later revised.

## 7. Traceability and coverage limits

The four explicit SYS-015 conditions are directly represented. FND-014 remains partial because its lifecycle pass condition does not define the complete recovery payload, retry-safety proof or durable checkpoint contract.

The matrix separates 18 payload fields and this review adds eight adversarial scenario dimensions. No claim is made that these dimensions constitute a complete fault model or exhaustive test suite.

## 8. Unresolved decisions and non-goals

- ODR-PH00-003 and ODR-PH00-014 remain PENDING_OWNER_DECISION / NOT_RECORDED.
- State vocabulary, transition graph, session lifecycle and reopen/cancel semantics are not approved.
- No retry count, timeout, backoff, retention period or recovery-time objective is invented.
- No durable store, event ledger, checkpoint implementation, idempotency service or compensation engine is claimed.
- No universal recovery guarantee is made.
- No new test ID, defect ID, requirement ID or acceptance criterion is created.
- FND-014 remains NOT_EXECUTED; FND-008 remains DRAFT / NOT_EXECUTED.
- No contract, test protocol, ODR, gate or normative baseline is modified.
- No Independent Audit or Owner acceptance is claimed.

## 9. Artifacts

- NCVES matrix: `research/PH00/NCVES_SYS288_BATCH001_SYS015_RECOVERY_PAYLOAD_FIELD_MATRIX_001.csv`
- Documents matrix: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS015_RECOVERY_PAYLOAD_FIELD_MATRIX_001.csv`
- Shared Git blob SHA: `5ba10774bb2b2c0b91e134327f250676975f0ae1`
- Matrix rows: 18 data fields / 7 columns.
- Formal test ID: NONE ASSIGNED.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.

**Result:** SYS-015 now has a bounded, reviewable recovery-payload proposal and fault-injection coverage outline. Runtime guarantees and lifecycle semantics remain unapproved and unimplemented.

**End of SYS-015 Recovery-Payload Schema Proposal and Coverage Review 001.**
