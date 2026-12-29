# NCVES PH-00 / FND-008 Batch001 — SYS-012 Expanded Reproducibility Coverage Review 002

**Artifact:** NCVES_SYS288_BATCH001_SYS012_EXPANDED_REPRODUCIBILITY_REVIEW_002  
**Date:** 2026-12-29  
**Session:** NCVES-SESSION-20261229-CONTINUATION-04  
**Status:** EXPANDED NON-NORMATIVE REPRODUCIBILITY REVIEW / STRUCTURALLY VERIFIED WITH LIMITATIONS / NOT APPROVED / NOT EXECUTED  
**Existing test mapping:** FND-018 / COMBINED_EXISTING_TEST  
**Normative effect:** NONE

## 1. Scope and authority

System Contract Rev0.3.0 (blob e6a0bf2f11ac32467db93595202566b9e96cc575; DRAFT / PROPOSED ONLY) states:

“The system SHOULD preserve enough information to reproduce material research steps, subject to lawful access, privacy, confidentiality, and retention constraints.”

Test Reconciliation 001 maps SYS-012 to FND-018 / COMBINED_EXISTING_TEST. FND-018 combines traceability, reproducibility limits and append-only history. Replay/reconstruction remains a distinct dimension within FND-018; no new test ID is created. FND-018 is currently BLOCKED_EVIDENCE_STORE / NOT_EXECUTED.

SYS-012 is SHOULD-level and explicitly constrained by lawful access, privacy, confidentiality and retention. This review does not impose unconditional deterministic replay or retention.

## 2. Pinned sources

- Reproducibility Coverage Matrix 001: 2ca7b2f09bdab9d53c4f35ba2a0e8d31f316c9bb.
- Reproducibility Coverage Review 001: 8c798cc807eee0b00385e23489e15416d80c7c47.
- Source and Evidence Provenance Specification Rev0.1.0 DRAFT: 8e0da9aeab21d5ce79d9ccff7d8c1c2b5f6326da.
- ConOps Rev0.1.0 DRAFT: b9f8d1af4ebedae43ffd2abfbba468bf8fafcc0f.
- Work-Package Model Rev0.1.0 DRAFT: 761c9d3389165778124f9a4cd3436fdc8b1f636a.
- Oracle and Evaluation Model Rev0.1.0 DRAFT: 660ddea24f1a24ac551c3e00d968ad0772b15788.
- FND-018 protocol: 9fa27f7bc195454c697bb77c35f79d6491cf551e.
- Claim-Support Reassessment 004: 597b111afd69ac0ef26912effa7a8058cd981e85.

Reproducible Builds and SLSA provide build-specific reproducibility/provenance context, not a universal research replay guarantee. NIST Privacy Framework is voluntary context, not law. None of these sources authorizes retention of restricted source material.

## 3. Baseline 14-dimension re-performance

The existing matrix contains 14 unique dimensions, all NOT_APPROVED / NOT_EXECUTED:
1. Source and revision pinning.
2. Method/tool/model versions.
3. Instructions/prompts/templates.
4. Configuration/environment/dependencies.
5. Run/execution record.
6. Inputs/outputs/raw observations/digests.
7. Deterministic replay.
8. Model nondeterminism.
9. Method/decision reconstruction.
10. Source retention/access limits.
11. Privacy/confidentiality constraints.
12. Invalidation on dependency change.
13. FND-018 clean-environment replay.
14. Owner/qualified authority dependencies.

## 4. Reproducibility distinctions preserved

The review preserves three analytical situations without promoting them into approved assurance levels:

1. **Exact deterministic replay:** only where the method is deterministic and inputs, instructions, versions, configuration, environment and dependencies are sufficiently pinned. Bit-identical output is a narrower build-specific case.
2. **Method/decision reconstruction:** for nondeterministic models, human judgment or external services, preserve inputs, procedure, versions, observations, rationale and decision path without guaranteeing identical output.
3. **Documented reproduction limitation:** where lawful access, privacy, confidentiality, retention or provider availability prevents replay, record the authority/restriction, permitted reference, missing inputs and limitation. Do not claim full reproducibility.

A digest is not proof of authenticity, authorship, authority, lawful access, custody or truth. Hidden provider state and unavailable model versions remain UNKNOWN; they are not fabricated.

## 5. Expanded adversarial review surface

This package adds:
- 98 dimension-specific probes: seven for each of the 14 baseline dimensions.
- 21 selected high-risk cross-dimension interactions.
- 14 existing baseline dimension records.
- **Total: 133 review units (14 + 98 + 21).**

The probes challenge source/revision pinning, method/tool/model versions, prompts/templates, environment/dependencies, execution records, raw observations, deterministic replay, model nondeterminism, method reconstruction, lawful retention, privacy/confidentiality, invalidation, clean-environment replay and Owner/qualified-authority dependencies.

The selected interactions include source revision versus method version, prompts versus model nondeterminism, environment versus run identity, raw observations versus lawful retention, deterministic replay versus model nondeterminism, privacy versus execution logs, provider changes versus invalidation, and replay versus FND-018 evidence-store blockage. This is a selected high-risk set, not exhaustive pairwise coverage across all 14 dimensions.

## 6. Independent structural re-performance

- Baseline matrix: 14 unique dimensions; all NOT_APPROVED / NOT_EXECUTED.
- Expanded probes: 98 unique keys; 14/14 dimensions represented; seven probes per dimension.
- Pairwise interactions: 21 unique scenario keys; all dimension references resolve to R01–R14.
- All 119 added probes remain NON_NORMATIVE_NOT_ORACLED.
- Total review units: 133.

No replay threshold, retention period, deterministic guarantee, assurance score or positive acceptance oracle is assigned.

## 7. Critical limitations and authority boundaries

- No reproducibility assurance-level taxonomy is approved.
- No universal deterministic replay or bitwise output guarantee is claimed.
- Raw source is not retained where prohibited; a lawful limitation is recorded instead.
- No legal applicability or retention exception is decided by this analysis.
- No universal freshness, retention or replay threshold is selected.
- Evidence store remains unimplemented; FND-018 is BLOCKED_EVIDENCE_STORE / NOT_EXECUTED.
- ODR-PH00-011 concerns product success measures/targets, not reproducibility assurance level.
- No clean-environment replay was executed and no reproducibility acceptance is claimed.

**Result:** SYS-012 has a 133-unit non-normative reproducibility review. The 14 baseline dimensions are represented in draft; the 119 added probes are unique and un-oracled. Exact replay, method/decision reconstruction and documented limitation remain distinct. FND-018 remains BLOCKED_EVIDENCE_STORE / NOT_EXECUTED.

- SYS-012: INCOMPLETE_DRAFT.
- FND-018: DRAFT / NOT_EXECUTED / BLOCKED_EVIDENCE_STORE.
- Batch001: PARTIAL / OPEN.
- FND-008: DRAFT / NOT_EXECUTED.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN.
- PH-01: NOT AUTHORIZED.
- Independent Audit: NOT STARTED.
- Owner acceptance: NOT RECORDED.

**End of SYS-012 Expanded Reproducibility Coverage Review 002.**
