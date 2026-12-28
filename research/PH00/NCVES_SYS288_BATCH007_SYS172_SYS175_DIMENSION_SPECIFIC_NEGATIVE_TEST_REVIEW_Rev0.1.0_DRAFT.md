# Dimension-Specific Negative Cases and Oracle Addendum — Rev0.1.0

**Status:** DRAFT / NON-NORMATIVE / NOT ACCEPTED  
**Workstream:** PH-00 / Layer 00 / Batch007 / SYS-172–SYS-175  
**Baseline branch:** `engineering/ncves-ph00-layer00-rev050-20261226`  
**Purpose:** Add only negative tests with an expected result traceable to an inspected source clause. This addendum does not amend the System Contract or any architecture specification.

## 1. Source authority caveat

The System Contract Rev0.3.0, Identity and Traceability Standard Rev0.1.0, Lifecycle and State Machine Rev0.1.0, Work-Package and Roadmap Model Rev0.1.0, and ConOps Rev0.1.0 are all draft inputs. System Contract Rev0.3.0 expressly states that it has no normative effect until Owner approval. Therefore every test below is a **draft-clause-bounded candidate**, not an effective normative acceptance criterion.

## 2. Result

- 6 new dimension-specific negative-case candidates: DIM-NEG-034…039.
- 1 atomicity/concurrency test-vector refinement attached to existing NEG-009: EXT-NEG-009-ATOMIC-01. No new negative-case identity was created for the existing collision scenario.
- 21 assertion candidates: 7 test vectors × 3 observation layers (DISPOSITION, AUTHORITATIVE_STATE_INTEGRITY, LINEAGE_EVIDENCE_AND_RECOVERY).
- Existing 99 assertion IDs and their Rev0.3.0 source matrix remain unchanged.
- No new ARC finding ID. F-B007-ARC-001…009 remain OPEN; ARC-010 remains REMEDIATED IN REV0.4.0 SUCCESSOR.

## 3. Source-backed expected-result boundary

| Test vector | Dimension | Source-backed expected result | Explicit UNKNOWN |
|---|---|---|---|
| DIM-NEG-034 | Same-key/same-payload replay | One logical effect; duplicate event is idempotent only when key and payload match; retry may reference prior logical operation. | Exact response, duplicate-attempt audit record, transport exactly-once. |
| DIM-NEG-035 | Pinned-run replay | Reject replay on mismatched required pin or run identity; preserve run identity across retry. | Exact response and audit event; subtype-specific extra pin set. |
| DIM-NEG-036 | Partial-write retry | Retry classification/cap, stable run identity, idempotent effects or explicit compensation; inspect declared write set. | Numeric cap, isolation, rollback-vs-forward recovery, compensation outcome unless specified per function. |
| EXT-NEG-009-ATOMIC-01 | Concurrent identity allocation | Atomic within authoritative registry; object+ID in durable transaction or equivalent recoverable protocol; no duplicate ID; retry creates no second logical object. | Locking/isolation, loser response, transient intermediate state, exact recovery algorithm. |
| DIM-NEG-037 | Checkpoint recovery | Reject stale/incompatible checkpoint; manifest identifies completed/pending work and source/schema/policy versions plus recovery preconditions. | Quarantine/retention and fallback route. |
| DIM-NEG-038 | Interrupted work package | Preserve completed durable evidence; mark incomplete steps; do not close without evidence or authorized NOT_APPLICABLE for each exit criterion. | Checkpoint cadence and exact status token/automatic resume policy. |
| DIM-NEG-039 | Evidence write/read-back failure | Do not publish completion; preserve partial state and recovery reference. | Record retention, quarantine, retry, compensation and byte/metadata atomicity. |

## 4. Deduplication decisions

1. **NEG-009** already covers same-key/different-payload and collision at a broad level. The concurrent-allocation atomicity vector is attached as a test refinement, not a new negative-case ID.
2. **NEG-026** already covers missing run/source binding, digest or read-back. DIM-NEG-039 is not a duplicate: it injects an actual write/read-back interruption after partial progress and tests the source-defined partial-state/recovery-reference behavior. It remains linked to NEG-026.
3. **NEG-003 / NEG-020** cover out-of-order or conflicting-payload transition conditions. DIM-NEG-034 is distinct: it tests identical key + identical payload replay and the one-logical-effect rule.
4. **NEG-025 / NEG-026** do not test SYS-276 replay rejection when a pinned run identity or source/function/configuration pin differs. DIM-NEG-035 is distinct.
5. **NEG-019 / NEG-032** do not directly test retry policy under partial-write failure, stale checkpoint rejection, or preservation of completed durable work after interruption. DIM-NEG-036…038 add those bounded cases.

## 5. Atomicity boundary

The inspected sources provide a specific atomicity obligation for **stable identity allocation** (Identity Standard §4) and require each enabled function to declare its own side effects, touched resources, transaction boundary and compensation/recovery behavior (SYS-258). They do **not** establish a universal transaction/rollback guarantee for all 33 candidate operations. Accordingly:
- the concurrent allocation vector is limited to OP-009;
- DIM-NEG-036 tests conformance to a per-function declaration, not a universal transaction model;
- DIM-NEG-039 explicitly permits partial state and does not assert zero writes;
- all other operation-specific atomicity guarantees remain UNKNOWN absent a pinned clause.

## 6. Verification design

For every vector, expected results are authored from pinned source text before execution. The three layers are deliberately separate:
- A: disposition;
- B: authoritative-state integrity, without a blanket zero-write assumption;
- C: lineage and recovery metadata.

The independent observation must not rely solely on SUT projections or SUT-generated expected results. Independent Oracle authority is not established by this design artifact.

## 7. Status

All 21 assertions: **NOT_EXECUTED / NOT_ACCEPTED**. Independent Oracle: **NOT_ESTABLISHED**. No implementation, build, CI, fault injection, replay test, concurrency test, crash/restart test, recovery drill or Independent Audit was performed.

No module IDs, owners, provider/consumer edges, WIs, Gates, ODR decisions, normative changes or acceptance decisions were created. PH-00 and Batch007 remain open.
