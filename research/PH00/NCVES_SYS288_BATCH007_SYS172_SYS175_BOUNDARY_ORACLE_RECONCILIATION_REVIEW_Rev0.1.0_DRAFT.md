# NCVES PH-00 / Layer 00 — Boundary-to-Oracle Reconciliation Review

**Session:** 062  
**Scope:** FND-008 / Batch007 / SYS-172–SYS-175; reconcile the 165 boundary-dimension candidates, the current 99-row negative-oracle decomposition, and F-B007-ARC-001…010.  
**Status:** DRAFT / NON-NORMATIVE / NOT ACCEPTED. Read-only source review and candidate refinement only.

## 1. Executive result

The 165-row boundary matrix is structurally complete: 33 operations × 5 dimensions = 165 unique operation_id + dimension pairs, with no duplicate pair and no missing pair.

The current negative-oracle matrix Rev0.2.0 contains 99 unique assertion IDs. It is not 99 independent negative scenarios: it is 33 base negative cases, each decomposed into three assertion layers (DISPOSITION, AUTHORITATIVE_STATE_INTEGRITY, LINEAGE_EVIDENCE_AND_RECOVERY). Each operation has exactly one base negative case and exactly three layers. The repeated adversarial condition across A/B/C is intentional decomposition, not a duplicate assertion. There are no duplicate assertion IDs, no duplicate (operation_id, assertion_layer) pairs, and no exact duplicate expected-result strings.

The 99-row matrix has no dimension field or explicit reference to the 165-row matrix. The only common key is operation_id; therefore operation-level association alone cannot establish that an assertion covers each of the five boundary dimensions. The new 165-row alignment crosswalk makes that limitation explicit.

## 2. Alignment: 165 boundary rows versus 99 assertions

| Boundary dimension | Boundary rows | Direct base-case matches in the 99 assertions | Related guard only | No dimension-specific base case |
|---|---:|---:|---:|---:|
| Authorization / grants | 33 | 10 | 0 | 23 |
| Idempotency / replay | 33 | 2 | 0 | 31 |
| Transaction atomicity | 33 | 3 | 0 | 30 |
| Ordering / concurrency | 33 | 6 | 0 | 27 |
| Failure / recovery | 33 | 1 | 1 | 31 |

A direct match means the existing base negative condition explicitly touches the dimension. It does not mean the assertion has an accepted Oracle or fully specified expected result. The one recovery direct match is OP-026: evidence write/read-back failure with a source-defined partial-state/recovery-reference disposition. OP-031 is only a projection/watermark reconciliation guard, not a recovery protocol. Failure dispositions are not recovery protocols. The 33 C-layer assertions are primarily lineage/evidence assertions; they explicitly leave event, ordering, recovery and diagnostic semantics UNKNOWN where unspecified. The 165 matrix remains the wider adversarial challenge candidate set. The 99 assertions do not cover the majority of those dimension-specific cases.

## 3. Source-coverage classification retained from the 165-row matrix

| Dimension | Direct but incomplete draft support | General draft rule/context only | No operation-specific rule / recovery protocol |
|---|---:|---:|---:|
| Authorization / grants | 12 | 21 | 0 |
| Idempotency / replay | 8 | 13 | 12 |
| Transaction atomicity | 6 | 0 | 27 |
| Ordering / concurrency | 25 | 3 | 5 |
| Failure / recovery | 29 | 0 | 4 |

These categories describe source text coverage, not implementation or verification. All source specifications used here remain draft material. No operation-specific grant schema, key namespace/lifetime, transaction boundary, conflict policy or full recovery algorithm is accepted.

### Adjacent recovery requirement

System Contract Rev0.3.0 §14.1 also contains SYS-179, a high-level requirement for bounded execution, cancellation, retry, checkpoint and recovery. SYS-179 is outside this package's target requirement range (SYS-172–175) and the System Contract remains DRAFT / OWNER REVIEW REQUIRED. It is relevant context, but it does not define per-operation checkpoint, resume, compensation, restore or recovery-completion semantics. It does not convert the 99 C-layer assertions into recovery tests.

## 4. Assertion quality and corrections

The 99-row structure itself has no duplicate IDs or missing base cases. However, the expected-result content needed scope correction.

### 4.1 Disposition layer (33 A assertions)

21 A-layer expected results were narrowed or corrected; 12 were retained with source limitations. Principal corrections:

- NEG-018 / OP-018: unknown isolation alone must not reject activation. Work-Package Model §5 requires sequential fallback when isolation is unknown. Unsatisfied hard dependencies or absent required budget approval remain blockers; parallelism requires isolation and conflict controls.
- NEG-027 / OP-027: material dependency change requires append-only invalidation, old evidence retained as historical/stale, and new evaluation linked to the prior attempt. This is a required corrective transition, not a rejected request.
- NEG-004: denial is source-backed; quarantine semantics are not established.
- NEG-005 / NEG-008 / NEG-026: invalid, incomplete or partial records may be retained; the source does not justify a blanket no-record/all-or-nothing assertion.
- NEG-021: Owner/registry approval and required function contract are supported; a separate universal verification-status prerequisite for ENABLED is not established by the cited Extension clauses.
- NEG-029: role overlap is not an absolute prohibition on recording a review. Conflicts and independence limitations must be disclosed; do not classify as independent without the required assessment.
- NEG-031 / NEG-033: stale or incomplete snapshots/packages may be retained with accurate status; they must not be represented as current/complete/reproducible.

### 4.2 Authoritative-state layer (33 B assertions)

All 33 B assertions were revised. The former repeated wording (“no new authoritative object/identity/relation/... may be committed”) was too broad. It could incorrectly prohibit source-permitted invalid, incomplete, blocked, disputed, stale, denial, partial-evidence or corrective invalidation records.

The revised B assertions require independent authoritative pre/post comparison and verify only the disposition in the paired A assertion. They do not assume zero writes, global rollback, universal transaction atomicity or exactly-once semantics. Unspecified partial-commit and compensation behavior remains UNKNOWN.

NEG-027-B was polarity-corrected: the expected result is an append-only invalidation transition, not an unchanged state.

### 4.3 Lineage/evidence/recovery layer (33 C assertions)

All 33 C assertions were scope-reviewed. Specific corrections:
- NEG-003-C: impact analysis follows an actual scope change under CDM §5; it is not required for a rejected scope-change request.
- NEG-020-C: Lifecycle §5 requires projections to derive from the event ledger and identify watermark/version data; it does not specify immediate recomputation after every rejected request.
- NEG-027-C: the required invalidation event and reevaluation lineage must be recorded; the prior “rejected request/no success event” framing contradicted Provenance §5.
- NEG-028-C: “immutable” bundle wording was removed; Provenance §6 defines bundle contents but does not establish WORM or immutable storage.
- NEG-029-C: a Review may be recorded with disclosed independence limits; it must not be misclassified as independent.
- NEG-031-C / NEG-033-C: stale snapshots and incomplete export packages may be retained with limitations, but cannot be represented as current/complete.

The C layer still does not establish recovery protocols. It must not be counted as recovery coverage merely because its label includes “RECOVERY”.

## 5. Existing ARC finding reconciliation

No duplicate finding and no new finding ID is justified by this bounded review.

| Existing finding | Session062 result | Disposition |
|---|---|---|
| F-B007-ARC-001 | Operation boundaries and oracle assertions do not supply complete SYS-173 module descriptors. | OPEN |
| F-B007-ARC-002 | Operation-level assertions are not generic versioned module-to-module contracts or an edge inventory. | OPEN |
| F-B007-ARC-003 | Correction to Session059 wording: the 99 assertions do not directly test private-state access or undeclared dependency edges. Projection-only common-mode warnings are not hidden-coupling negative tests. | OPEN |
| F-B007-ARC-004 | Three narrow state/atomicity matches do not establish module/field authority, transaction boundaries or conflict semantics. | OPEN |
| F-B007-ARC-005 | No new measured topology evidence or architecture decision. | OPEN |
| F-B007-ARC-006 | No module IDs, owners, WIs or Gates assigned. | OPEN |
| F-B007-ARC-007 | Ten authorization-related cases do not establish a complete grants model or authorize Owner decisions. | OPEN |
| F-B007-ARC-008 | No evidence classifies the 18-responsibility / 13-module population. | OPEN |
| F-B007-ARC-009 | No evidence resolves the wording/count ambiguity. | OPEN |
| F-B007-ARC-010 | Prior Rev0.4.0 successor remediation remains unchanged; not reopened. | REMEDIATED IN REV0.4.0 SUCCESSOR |

### Findings-ledger field semantics observation

In the current ARCHITECTURE_FINDINGS_LEDGER_Rev0.2.0 CSV, the column named required_discriminating_evidence_or_correction contains status tokens such as OPEN, while the column named status contains owner-control prose; owner_controlled_effect is blank for the inspected rows. The separate prior reconciliation CSV carries the explicit OPEN; NO STATUS CHANGE / REMEDIATED disposition. This is an artifact field-semantics/data-quality observation, not a new ARC finding. No ledger fields or Owner-controlled status were changed.

## 6. Source provenance

All source files were read from the exact NCVES working branch and their Git blob SHAs checked:

- System Contract Rev0.3.0: e6a0bf2f11ac32467db93595202566b9e96cc575
- ConOps Rev0.1.0: b9f8d1af4ebedae43ffd2abfbba468bf8fafcc0f
- Conceptual Data Model Rev0.1.0: c1d5bc0baaae3d0bb7562f208e8922754dc82f45
- Identity and Traceability Standard Rev0.1.0: 5ca3a95ba7580137b4f82b253d20e55d916691f0
- Lifecycle and State Machine Rev0.1.0: a1320ec57cd117e58fafd9edb472f6f5f704d9c3
- Source and Evidence Provenance Rev0.1.0: 8e0da9aeab21d5ce79d9ccff7d8c1c2b5f6326da
- Work-Package Model Rev0.1.0: 761c9d3389165778124f9a4cd3436fdc8b1f636a
- Extension and Capability Model Rev0.1.0: 69d087a794022f71c00cebe48aa2a1fea478ce9f
- Oracle and Evaluation Model Rev0.1.0: 660ddea24f1a24ac551c3e00d968ad0772b15788

The original 165-row matrix is 201746f8065576c576ee13930cc95e83dc757eee; the current 99-row Rev0.2.0 matrix is 9068d19af78850fd75d90908bff7ab256ebf369b; the 33-case negative candidate register is a25ee1d611d6be7804edb7d30c59426338636696; the ARC ledger Rev0.2.0 is 0f450475ec650808a2bbb030c12986237c53794d; the prior findings reconciliation is 3f327cbc46441cb868aa1511235032fe3a324f04.

Source clauses are draft-only and do not establish accepted Oracle authority. The revised 99-row successor preserves all 99 existing assertion IDs; no new assertion IDs were created.

## 7. Verification status and constraints

- 165 boundary rows: structurally reconciled; NOT EXECUTED.
- 99 revised assertions: DESIGN CANDIDATES only; NOT EXECUTED.
- Independent Oracle authority: NOT ESTABLISHED.
- Independent Audit: NOT STARTED.
- Acceptance: NOT ACCEPTED.
- No implementation, build, CI, runtime test, fault injection, replay test, concurrency test, recovery test or independent verification was performed.
- No module IDs, owners, provider/consumer edges, WIs, Gates, ODR decisions or normative changes were created.
- main, protected branches, approved mandate, System Contract, Roadmap, ODR and application code were not changed; no merge was performed.

## 8. Bounded next step

The next package should deepen only the uncovered dimension-specific cases for which a source clause supplies a testable expected result, prioritizing idempotency/replay, transaction atomicity and recovery. For each missing case, retain UNKNOWN when no source-defined outcome exists. Do not invent transaction or recovery guarantees, do not promote these draft assertions to valid Oracles, and do not execute against an unimplemented SUT.
