# NCVES PH-00 / FND-008 Batch001 — SYS-002 Source/Derivative Fixture Oracle Re-performance 001

**Date:** 2026-12-29  
**Status:** ENGINEERING STATIC RE-PERFORMANCE / VERIFIED / NOT APPROVED / NOT EXECUTED  
**Normative effect:** NONE  
**Scope:** Existing SYS-002 eight-row synthetic source/derivative provenance fixture proposal only.

## 1. Pinned sources

- System Contract Rev0.3.0: `e6a0bf2f11ac32467db93595202566b9e96cc575` (DRAFT / PROPOSED ONLY / NOT EFFECTIVE UNTIL OWNER APPROVAL).
- SYS-002 Fixture Proposal 001: `1f59db98b87a62735d413df1905091ed49f6f54d`.
- SYS-002 Fixture CSV 001: `5e5bad7edb1ff6628be239bc48e77af8337d6c04`.
- Test Reconciliation 001: `31988da8a4169ec551fbe0fa7e62324bd9e389c7`.

The clause requires the original source content, or an authorized immutable reference to it, to be preserved separately from extracted, normalized, translated, summarized or interpreted content. The fixture proposal uses synthetic examples only. No real third-party source bytes were loaded.

## 2. Existing test mapping and authority

Test Reconciliation 001 maps SYS-002 to **FND-016 / DIRECT_EXISTING_TEST / REUSE_EXISTING_TEST**. It explicitly prohibits creating a duplicate test ID. FND-016 remains DRAFT / NOT_EXECUTED.

This report is a static engineering re-performance of the existing candidate fixture data. It does not execute FND-016, register a test, approve the proposal or establish acceptance.

## 3. Independent candidate-oracle method

The CSV was parsed independently with quoted-field and escaped-quote handling. The checker verified header uniqueness, row width, unique case keys, candidate outcomes and failed-dimension lists.

The candidate decision logic was independently reconstructed from the proposal's bounded oracle:
1. Original source content must remain separately identifiable, or an immutable reference must be present with explicit authorization. An UNKNOWN authorization is not treated as authorization.
2. Source and derivative must remain separate; a derivative must not be represented as the original.
3. The source-to-derivative lineage link must be present.
4. The transformation record must be present.
5. A source digest mismatch blocks lineage review. A digest comparison is only relative to the captured digest; it does not prove authenticity, custody or lawful acquisition.
6. If the lineage dimensions are present, the result is only `ELIGIBLE_FOR_LINEAGE_REVIEW_ONLY`. Authenticity, custody, lawful use, retention and rights remain separate states and are not inferred.

No production schema, digest algorithm, custody mechanism, immutable-storage provider, rights model or retention period is selected.

## 4. Static re-performance results

- Header columns: 21; duplicate headers: 0.
- Data rows: 8; unique case keys: 8.
- Candidate expected outcomes matching independent recomputation: 8/8.
- Failed-dimension lists matching independent recomputation: 8/8.
- All rows retain `formal_test_id=NONE_ASSIGNED`.
- All rows retain `approval_status=NOT_APPROVED`.
- All rows retain `execution_status=NOT_EXECUTED`.

| Case | Recomputed candidate outcome | Result |
|---|---|---|
| CASE-01-SYNTHETIC-LINEAGE-COMPLETE | ELIGIBLE_FOR_LINEAGE_REVIEW_ONLY | MATCH |
| CASE-02-ORIGINAL-OVERWRITTEN | BLOCKED_SOURCE_NOT_PRESERVED | MATCH |
| CASE-03-LINEAGE-LINK-MISSING | BLOCKED_LINEAGE_UNRESOLVED | MATCH |
| CASE-04-SOURCE-DIGEST-MISMATCH | BLOCKED_INTEGRITY_MISMATCH | MATCH |
| CASE-05-IMMUTABLE-REFERENCE-UNAUTHORIZED | BLOCKED_REFERENCE_AUTHORITY_UNKNOWN | MATCH |
| CASE-06-TRANSFORMATION-UNRECORDED | BLOCKED_TRANSFORMATION_UNTRACEABLE | MATCH |
| CASE-07-LINEAGE-COMPLETE-AUTHENTICITY-UNKNOWN | ELIGIBLE_FOR_LINEAGE_REVIEW_ONLY | MATCH |
| CASE-08-REAL-SOURCE-NOT-LOADED | BLOCKED_REAL_SOURCE_AUTHORITY_UNKNOWN | MATCH |

## 5. Adversarial design observations

These are candidate fixture limitations, not formal defects or failures of an approved test.

### OBS-SYS002-FX-01 — Lineage endpoints are not independently identified

The fixture records `lineage_link_present=TRUE/FALSE`, but does not identify source and derivative entities or the exact edge endpoints. A boolean cannot establish that the link connects the intended source to the intended derivative, nor that both referenced entities exist. A future synthetic refinement could add distinct synthetic source/derivative IDs and deliberately mismatched or dangling links. This does not authorize a production provenance schema.

### OBS-SYS002-FX-02 — Immutable-reference presence is not an immutability proof

`immutable_reference_present` is a boolean assertion. The fixture does not test dereference/read-back, version pinning, content identity, retention controls, deletion behavior or proof that the referenced object cannot be silently replaced. The current case correctly blocks when authorization is UNKNOWN, but it does not verify immutability itself.

### OBS-SYS002-FX-03 — Transformation record completeness is not observable

`transformation_record_present` does not expose a transformation activity ID, type, version, input/output identities or parameters. It can detect an absent record flag, but cannot distinguish a complete lineage record from a placeholder record with missing material fields.

### OBS-SYS002-FX-04 — Digest evidence cannot be recomputed from status labels

The fixture contains statuses such as `MATCHES_CAPTURED_DIGEST` and `MISMATCH`, but no digest values, algorithm identifiers, canonical byte references or capture-event bindings. The static re-performance can validate the candidate status logic only; it cannot recompute an actual digest or verify custody.

### OBS-SYS002-FX-05 — Contradictory field combinations are not challenged

The eight cases do not test contradictions between `source_content_loaded`, `original_source_content_present`, `immutable_reference_present` and `source_separate_from_derivative`. Future synthetic cases could test impossible or inconsistent combinations without loading real source material.

### OBS-SYS002-FX-06 — Multi-failure precedence is underspecified

The fixtures test individual failure classes but do not combine, for example, missing source preservation with digest mismatch, or missing lineage with an absent transformation record. No universal precedence among multiple simultaneous failures is established. Do not invent one from these eight rows.

## 6. Disposition and authority boundary

- Existing eight-row fixture proposal is internally consistent with its current candidate oracle: STATIC RE-PERFORMANCE VERIFIED.
- Six observations above remain candidate refinements only.
- Original Proposal 001 and Fixture CSV 001 remain unchanged.
- SYS-002 reuses FND-016; no duplicate test ID is created.
- No real source content is loaded or retained.
- No formal FND-016 execution, Owner approval, Independent Audit, acceptance criterion or production behavior is created or claimed.
- No requirement, register, ODR, gate, roadmap, contract or phase status changed.

**Result:** 8/8 candidate outcomes and 8/8 failed-dimension lists match independent recomputation. This is not a formal test PASS and does not establish SYS-002 acceptance.

**End of SYS-002 Source/Derivative Fixture Oracle Re-performance 001.**
