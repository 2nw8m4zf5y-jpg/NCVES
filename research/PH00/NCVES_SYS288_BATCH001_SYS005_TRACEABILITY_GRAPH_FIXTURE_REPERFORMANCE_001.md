# NCVES PH-00 / FND-008 Batch001 — SYS-005 Traceability Graph Fixture Re-performance 001

**Date:** 2026-12-29  
**Status:** ENGINEERING STATIC GRAPH RE-PERFORMANCE / VERIFIED WITH LIMITATIONS / NOT APPROVED / NOT EXECUTED  
**Normative effect:** NONE  
**Scope:** Existing SYS-005 synthetic traceability graph fixtures 001 and corrected 002 only.

## 1. Pinned sources

- System Contract Rev0.3.0: e6a0bf2f11ac32467db93595202566b9e96cc575 (DRAFT / PROPOSED ONLY / NOT EFFECTIVE UNTIL OWNER APPROVAL).
- Fixture Proposal 001: 2b382a056fd4b8ffa4c789a45945bb6b96f3cd23.
- Corrected Fixture Proposal 002: be4b1d7fb6a4d7b475bebe01bfba1d7b532e86cc.
- Fixture 001 JSON: 29e6a2085a1c4c1944a181653822a1f8ee55847e.
- Corrected Fixture 002 JSON: 9df2a5dd311aef7fd9ea7655d0eb5fb63d570552.
- Test Reconciliation 001: 31988da8a4169ec551fbe0fa7e62324bd9e389c7.

Fixture 002 supersedes Proposal 001 only for the corrected fixture-oracle definition. Fixture 001 and Proposal 001 remain immutable historical evidence.

## 2. Existing test mapping and authority

Test Reconciliation 001 maps SYS-005 to FND-018 / COMBINED_EXISTING_TEST. FND-018 combines traceability, reproducibility limits and append-only history. Endpoint-specific checks remain subcases under FND-018; no separate test ID is authorized without a source-backed decomposition decision. Materiality and relation semantics remain undefined.

This report is a static graph-fixture re-performance only. It does not execute FND-018, register a test, approve a production graph schema or establish acceptance.

## 3. Re-performance method

The two JSON fixtures were parsed independently. The checker:
1. compared all ten cases between Fixture 001 and Fixture 002;
2. verified that cases 1–7, 9 and 10 are byte-semantically unchanged as parsed JSON objects;
3. checked per-case node-ID uniqueness;
4. verified every edge source exists and classified dangling targets;
5. checked target node types against fixture edge types;
6. independently recomputed reverse-query output sets from forward edges;
7. checked the corrected CASE-08 expected reverse result against the simulated faulty result;
8. checked authority placeholders remain non-real and UNKNOWN authority remains blocking.

## 4. Results

- Cases: 10 in Fixture 001 and 10 in Fixture 002.
- All cases except CASE-08 are unchanged between revisions: 9/9 exact parsed-object matches.
- Fixture 002 contains 59 nodes and 53 edges across ten cases, including 11 material-output nodes.
- No duplicate node IDs within any case.
- Every edge source resolves to a declared node.
- The only dangling edge targets are the two intentional negative fixtures: ACT-03-MISSING and EVID-07-MISSING.
- No existing edge targets a node of the wrong declared type.
- Reverse-query expected output sets recomputed from forward edges: 11/11 match.
- CASE-09 reverse lookup returns both outputs sharing SRC-09.
- CASE-10 remains BLOCKED_AUTHORITY_UNKNOWN despite structural completeness.
- All metadata remains NON_NORMATIVE_FIXTURE / formal_test_id=null / NOT_APPROVED / NOT_EXECUTED.

### CASE-08 correction

Fixture 001 contained a self-contradictory reverse oracle: OUT-08 -> SRC-08 existed, but expected reverse output was empty. Proposal 002 corrected the expected result to [OUT-08] and preserved the empty array only as the simulated faulty result. The corrected expected set matches the forward graph; the simulated faulty result differs as intended.

This is static verification of the fixture's designed contrast. It does not claim an application or test runner actually produced the faulty result.

## 5. Adversarial limitations

These are candidate fixture limitations, not formal defects or failures of an approved test.

### OBS-SYS005-FX-01 — Materiality is predeclared only for synthetic cases

The metadata marks every fixture case material for the fixture only. No real-world materiality rule, threshold or applicability decision is defined.

### OBS-SYS005-FX-02 — Authority references are not authority proof

Placeholder nodes and an UNKNOWN status correctly prevent acceptance claims. The graph does not establish that a real person or role has decision rights, nor does it test revocation, delegation or authority provenance.

### OBS-SYS005-FX-03 — Relation vocabulary and graph schema are fixture-only

The edge names and node types are synthetic vocabulary. No production graph schema, cardinality, identity namespace, relation constraints or completeness threshold is approved.

### OBS-SYS005-FX-04 — Reverse-query coverage is selective

Reverse queries are supplied for complete, forward-only, shared-source and complete-but-unknown-authority cases. They do not systematically exercise every relation type and every negative case in both directions. The 11/11 result is limited to the queries actually present.

### OBS-SYS005-FX-05 — Broader graph pathologies are not covered

No cases test cycles, duplicate semantic edges, conflicting edge types, multiple method versions for one output, graph merges, node supersession or stale/deleted referenced nodes. These remain outside the current fixture proposal.

### OBS-SYS005-FX-06 — Structural eligibility is not semantic validity

ELIGIBLE_FOR_TRACEABILITY_REVIEW_ONLY means only that the fixture's structural dimensions are present. It does not establish source truth, research quality, method suitability, evidence sufficiency, decision legitimacy or Owner acceptance.

## 6. Disposition and authority boundary

- Fixture 002 corrects the CASE-08 reverse-oracle contradiction without rewriting Fixture 001.
- The nine unaffected cases remain unchanged.
- The ten-case graph fixture passes the bounded static structural/reverse-query re-performance described above.
- FND-018 remains DRAFT / NOT_EXECUTED; no new formal test ID is created.
- No production graph schema, completeness threshold, materiality rule, authority model or relation vocabulary is approved.
- No Owner decision, Independent Audit, acceptance or normative status change is claimed.

**Result:** SYS-005 fixture consistency is VERIFIED WITH LIMITATIONS. This is not a formal FND-018 test PASS and does not establish SYS-005 acceptance.

**End of SYS-005 Traceability Graph Fixture Re-performance 001.**
