# NCVES PH-00 / FND-008 Batch001 — SYS-005 Traceability Graph Fixture Proposal 001

**Artifact:** NCVES_SYS288_BATCH001_SYS005_TRACEABILITY_GRAPH_FIXTURE_PROPOSAL_001  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE FIXTURE PROPOSAL / NOT APPROVED / NOT EXECUTED  
**Formal test ID:** NONE ASSIGNED  
**Normative effect:** NONE  
**Scope:** NCVES-SYS-005 only.

## 1. Objective and exact clause

The current working input, System Contract Rev0.3.0 (blob `e6a0bf2f11ac32467db93595202566b9e96cc575`), declares SYS-005:

“Every material output MUST be traceable to its source items, research work, method versions, evidence, and decision authority.”

Existing verification text: bidirectional traceability audit.

The synthetic graph fixtures exercise separate node classes and typed links for material output, source item, research activity, method version, evidence item and decision-authority reference. The graph vocabulary is fixture-only, not a proposed production schema.

## 2. Source-support limitation

Proposal 004 maps B01:E-04/E-05/E-09. Claim-Support Reassessment 003 confirms that PROV models support lineage vocabulary and attribution/derivation patterns, but do not establish NCVES authority relationships or a completeness threshold.

Therefore:
- no production graph schema or mandatory relation vocabulary is selected;
- no completeness score or minimum edge count is defined;
- a decision-authority reference is not proof that the referenced person/role is authorized;
- UNKNOWN authority remains UNKNOWN.

## 3. Fixture design

The companion JSON contains ten synthetic cases:
1. Complete graph with a non-real authority placeholder.
2. Missing source-item link.
3. Dangling research-activity reference.
4. Method node without a method-version reference.
5. Missing evidence link.
6. Authority reference with UNKNOWN status.
7. Dangling evidence reference.
8. Forward-only link where reverse lookup fails.
9. Two outputs sharing one source; reverse lookup must return both.
10. Structurally complete graph whose authority remains UNKNOWN.

### Oracle boundary

- Each material output is checked separately against the five clause dimensions.
- Dangling edges do not count as nodes or evidence.
- A method label without a version reference does not satisfy the fixture's method-version dimension.
- Bidirectional lookup is tested as required by the existing verification description.
- A shared source may legitimately link to multiple outputs; reverse lookup must return the full fixture-defined set.
- A placeholder authority node is not an Owner assignment or acceptance.
- Structural completeness yields only `ELIGIBLE_FOR_TRACEABILITY_REVIEW_ONLY`; UNKNOWN authority blocks acceptance.

No completeness threshold, graph database, identifier format, relation vocabulary, authority hierarchy or decision policy is selected.

## 4. Artifacts

- NCVES fixture JSON: `research/PH00/NCVES_SYS288_BATCH001_SYS005_TRACEABILITY_GRAPH_FIXTURE_001.json`
- Documents fixture JSON: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS005_TRACEABILITY_GRAPH_FIXTURE_001.json`
- Shared blob SHA: `29e6a2085a1c4c1944a181653822a1f8ee55847e`
- Cases: 10.
- Formal test ID: NONE ASSIGNED.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.

## 5. Required review before test registration

1. Owner must define materiality applicability and decision-authority semantics.
2. Independent Auditor must review forward/reverse traceability and ensure authority is not inferred from a graph edge.
3. Any production graph schema, completeness threshold or authority relation requires separate authorization.

**Result:** SYS-005 synthetic traceability graph proposal prepared / no formal test / no execution / no authority or completeness rule approved.

**End of SYS-005 Traceability Graph Fixture Proposal 001.**
