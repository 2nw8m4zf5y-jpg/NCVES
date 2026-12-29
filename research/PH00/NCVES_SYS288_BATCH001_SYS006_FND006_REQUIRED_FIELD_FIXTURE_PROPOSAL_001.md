# NCVES PH-00 / FND-008 Batch001 — SYS-006 FND-006 Required-Field Fixture Proposal 001

**Artifact:** NCVES_SYS288_BATCH001_SYS006_FND006_REQUIRED_FIELD_FIXTURE_PROPOSAL_001  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE FIXTURE PROPOSAL / NOT APPROVED / NOT EXECUTED  
**Existing test mapping:** FND-006 (existing; no new test ID)  
**Normative effect:** NONE  
**Scope:** SYS-006 seven clause dimensions as a bounded field-presence subfixture for FND-006.

## 1. Objective and exact clause

System Contract Rev0.3.0 (blob e6a0bf2f11ac32467db93595202566b9e96cc575; DRAFT / PROPOSED ONLY / NOT EFFECTIVE UNTIL OWNER APPROVAL) declares SYS-006:

“Every research task MUST have an objective, scope, entry conditions, dependencies, completion criteria, evidence requirements, and a stopping rule.”

Test Reconciliation 001 maps SYS-006 to FND-006 / PARTIAL_EXISTING_TEST. FND-006 reviews measurable success and stopping rules, but does not explicitly test all seven required task fields. The authorized next action is to expand the existing test fixture to check each required field; do not invent a new task schema.

## 2. Source-bound field mapping

This fixture uses only the seven dimensions named by SYS-006 and the corresponding references in the existing DRAFT Work-Package and Roadmap Model Rev0.1.0:

| SYS-006 dimension | Existing draft-model reference used for presence inspection |
|---|---|
| Objective | WorkItem.objective |
| Scope | WorkItem.bounded_scope |
| Entry conditions | WorkItem.entry_criteria and required_inputs |
| Dependencies | prerequisites and dependency_edges |
| Completion criteria | deliverable_definition, acceptance_criteria and verification_method |
| Evidence requirements | evidence_required_for_closure |
| Stopping rule | stopping_rule |

The model is DRAFT / OWNER REVIEW REQUIRED / NORMATIVE EFFECT NONE. These names are inspected draft references, not an approved production schema.

## 3. Fixture design

The companion CSV contains nine synthetic task cases:
1. Complete candidate WorkItem with one declared dependency.
2. Missing objective.
3. Missing bounded scope.
4. Missing entry conditions.
5. Missing dependency declaration.
6. Missing completion criteria.
7. Missing evidence requirements.
8. Missing stopping rule.
9. Explicitly declared empty dependency set.

The ninth case distinguishes “no dependencies” from “dependency field absent”. An explicitly declared empty set is a present dependency declaration; absence of the declaration is a missing required dimension. This is a fixture distinction only, not a production schema decision.

## 4. Candidate fixture oracle

- If all seven clause dimensions are represented, the candidate result is ELIGIBLE_FOR_FND006_REVIEW_ONLY.
- If any one of the seven dimensions is absent, the candidate result is BLOCKED_REQUIRED_DIMENSION_MISSING.
- A dependency declaration may be PRESENT_WITH_EDGE or PRESENT_EMPTY. ABSENT is missing.
- The complete candidate outcome is eligibility for review only, not test PASS, task activation, task completion or acceptance.

The fixture checks field presence only. It does not evaluate whether objective/scope content is adequate, entry criteria are satisfiable, dependency endpoints exist, dependency cycles are absent, completion criteria are measurable, evidence is sufficient, or a stopping rule is finite/effective.

## 5. Explicit boundaries and non-goals

This proposal does not:
- create a new formal test ID or replace FND-006;
- define a new WorkItem schema or production field names;
- promote the three additional analyst-derived fields from the SYS-006 analysis into new SYS-006 requirements;
- define objective/scope grammar, dependency semantics or graph-validation behavior;
- define numeric retry, time, budget, freshness or stopping thresholds;
- appoint an accountable person or assign authority;
- validate metric numerator/denominator definitions or prove all FND-006 pass criteria;
- execute FND-006, approve the draft Work-Package Model, change an ODR, gate, roadmap or contract.

The Work-Package Model's additional fields (such as accountable role, permitted executor, risk/priority rationale, retry limit and escalation path) remain outside this seven-dimension field-presence subfixture unless separately authorized by an applicable source.

## 6. Required review before test registration or execution

1. Owner must approve any production WorkItem schema and field semantics.
2. The Independent Auditor must review the seven-field mapping and whether the fixture preserves the absent-versus-explicitly-empty dependency distinction.
3. Any behavioral validator, activation/closure rule or numeric stop/retry policy requires separately authorized expected results and evidence.
4. FND-006 remains DRAFT / NOT_EXECUTED until its full test procedure, oracle authority and evidence requirements are approved.

**Result:** A bounded candidate fixture decomposition for the seven SYS-006 clause dimensions under existing FND-006; no new test ID, schema approval, test execution or acceptance claimed.

**End of SYS-006 FND-006 Required-Field Fixture Proposal 001.**
