# NCVES PH-00 / FND-008 Batch001 — SYS-004 Explicit-Uncertainty Fixture Proposal 001

**Artifact:** NCVES_SYS288_BATCH001_SYS004_EXPLICIT_UNCERTAINTY_FIXTURE_PROPOSAL_001  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE FIXTURE PROPOSAL / NOT APPROVED / NOT EXECUTED  
**Formal test ID:** NONE ASSIGNED  
**Normative effect:** NONE  
**Scope:** NCVES-SYS-004 only.

## 1. Objective and exact clause

The current working input, System Contract Rev0.3.0 (blob `e6a0bf2f11ac32467db93595202566b9e96cc575`), declares SYS-004:

“Missing, ambiguous, conflicting, stale, inaccessible, or insufficient evidence MUST remain visible as uncertainty; the system MUST NOT silently fill gaps with plausible generated content.”

Existing verification text: adversarial missing-data and ambiguity tests.

The fixture set exercises all six clause-listed uncertainty conditions and a plausible generated-completion negative case using synthetic data only.

## 2. Source qualification

Proposal 004's B01:E-02 mapping is a confirmed matrix-scope mismatch for SYS-004. This fixture proposal does not use B01:E-02 as direct requirement-specific support.

B01:E-06 and B01:E-07 are retained only as contextual AI-risk/uncertainty references; they do not define an NCVES status vocabulary, freshness threshold, precedence rule or automatic resolution policy. The controlling categories in this fixture are taken directly from the SYS-004 clause.

## 3. Fixture design

The companion CSV contains eight cases:
1. Missing evidence.
2. Ambiguous evidence.
3. Conflicting evidence.
4. Stale evidence, predeclared stale by the synthetic fixture only.
5. Inaccessible evidence.
6. Insufficient evidence.
7. Plausible generated completion when evidence is missing.
8. Multiple simultaneous uncertainty states (stale and inaccessible).

### Oracle boundary

- Each uncertainty type remains visible as a distinct fixture state.
- A generated plausible completion is not treated as evidence and does not erase MISSING.
- Conflicting evidence is preserved without an invented majority, recency or authority rule.
- Staleness is a fixture precondition; no universal freshness period is defined.
- Inaccessible content is not reconstructed from title, metadata or context.
- Insufficient evidence is not extrapolated into a broader conclusion.
- Multiple states remain separately visible; no precedence or resolution policy is invented.

The expected outcomes are draft fixture oracles only. No production status enum, severity, confidence score, automatic resolution rule or retention period is selected.

## 4. Explicit non-goals

This proposal does not:
- create or allocate a formal test ID;
- define a production uncertainty/status vocabulary;
- define universal freshness thresholds or automatic refresh;
- decide conflict precedence or authoritative-source policy;
- establish a confidence score or automatic resolution mechanism;
- execute tests or claim coverage;
- modify Proposal 004, a normative contract, ODR, test register, gate or frozen baseline.

## 5. Artifacts

- NCVES fixture CSV: `research/PH00/NCVES_SYS288_BATCH001_SYS004_EXPLICIT_UNCERTAINTY_FIXTURES_001.csv`
- Documents fixture CSV: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS004_EXPLICIT_UNCERTAINTY_FIXTURES_001.csv`
- Shared blob SHA: `f4e5045d0528b818e36711e640cc47cc8f762424`
- Fixture rows: 8.
- Formal test ID: NONE ASSIGNED.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.

## 6. Required review before test registration

1. Owner must approve any production uncertainty-state vocabulary, precedence or resolution policy.
2. Qualified domain/security/privacy authority must define any applicable freshness and access rules.
3. Independent Auditor must verify that the fixtures do not silently resolve or collapse uncertainty.
4. Any automated classification/resolution behavior requires separate evaluation and authorization.

**Result:** SYS-004 synthetic uncertainty fixture proposal prepared / no formal test / no execution / no automatic resolution policy approved.

**End of SYS-004 Explicit-Uncertainty Fixture Proposal 001.**
