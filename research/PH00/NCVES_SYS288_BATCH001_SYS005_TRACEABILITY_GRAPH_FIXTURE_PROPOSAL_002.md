# NCVES PH-00 / FND-008 Batch001 — SYS-005 Traceability Graph Fixture Proposal 002

**Artifact:** NCVES_SYS288_BATCH001_SYS005_TRACEABILITY_GRAPH_FIXTURE_PROPOSAL_002  
**Supersedes:** Proposal 001 only for the corrected fixture-oracle definition; Proposal 001 remains immutable historical evidence.  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE FIXTURE PROPOSAL / NOT APPROVED / NOT EXECUTED  
**Formal test ID:** NONE ASSIGNED  
**Normative effect:** NONE  
**Scope:** NCVES-SYS-005 only.

## 1. Correction reason

Read-back review of Fixture 001 found a self-contradictory reverse-traceability oracle in CASE-08:
- A forward edge `OUT-08 -> SRC-08` was present.
- The field `expected_output_ids` for reverse lookup was empty.
- That incorrectly represented the faulty reverse result as the expected result, rather than as the injected failure.

This is corrected append-only in Fixture 002. Fixture 001 is not overwritten.

## 2. Corrected CASE-08 oracle

- Target node: `SRC-08`.
- Forward graph relation: `OUT-08 -> SRC-08`.
- Correct expected reverse result: `["OUT-08"]`.
- Injected faulty reverse result: `[]`.
- Expected candidate outcome: `DETECT_REVERSE_LOOKUP_FAILURE`.
- Execution status: `NOT_EXECUTED`.

The fixture now distinguishes the correct oracle from the simulated faulty result. It does not claim that a system or test runner actually produced the faulty result.

## 3. Preserved scope and limits

All other nine cases are carried forward unchanged. The fixture remains synthetic and non-normative:
- no production graph schema or relation vocabulary is approved;
- no completeness threshold or materiality rule is defined;
- decision-authority references do not prove decision rights;
- UNKNOWN authority remains UNKNOWN;
- no formal test ID is assigned and no test is executed.

## 4. Artifact

- NCVES: `research/PH00/NCVES_SYS288_BATCH001_SYS005_TRACEABILITY_GRAPH_FIXTURE_002.json`
- Documents: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS005_TRACEABILITY_GRAPH_FIXTURE_002.json`
- Shared Git blob SHA: `9df2a5dd311aef7fd9ea7655d0eb5fb63d570552`
- Cases: 10.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.

**Result:** CASE-08 oracle contradiction corrected in a new immutable revision; no execution or acceptance claimed.

**End of SYS-005 Traceability Graph Fixture Proposal 002.**
