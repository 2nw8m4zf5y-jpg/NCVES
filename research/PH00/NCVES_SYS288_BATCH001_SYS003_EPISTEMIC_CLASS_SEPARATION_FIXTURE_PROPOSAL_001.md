# NCVES PH-00 / FND-008 Batch001 — SYS-003 Epistemic-Class Separation Fixture Proposal 001

**Artifact:** NCVES_SYS288_BATCH001_SYS003_EPISTEMIC_CLASS_SEPARATION_FIXTURE_PROPOSAL_001  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE FIXTURE PROPOSAL / NOT APPROVED / NOT EXECUTED  
**Formal test ID:** NONE ASSIGNED  
**Normative effect:** NONE  
**Scope:** NCVES-SYS-003 only.

## 1. Objective and exact clause

The current working input, System Contract Rev0.3.0 (blob `e6a0bf2f11ac32467db93595202566b9e96cc575`), declares SYS-003:

“Facts, direct observations, reported claims, inferences, assumptions, hypotheses, unknowns, and value judgments MUST be represented distinctly.”

Existing verification text: schema inspection and classification conformance tests.

The fixture set uses only the eight epistemic labels explicitly listed in the clause. It tests that the labels can remain distinct in synthetic examples and that ambiguous/co-occurring content is not silently collapsed.

## 2. Source-support limitation

Proposal 004 marks B01:E-04 (PROV-DM/PROV-O) and B01:E-06 (NIST AI-risk/uncertainty context) as related context only. Claim-Support Reassessment 002 confirms that neither source defines the NCVES epistemic taxonomy, category semantics, co-occurrence behavior or classification oracle.

Accordingly:
- The eight labels come from the SYS-003 clause itself.
- The example statements are synthetic fixture data, not authoritative definitions.
- No hierarchy, precedence, mutual-exclusivity rule or confidence threshold is defined.
- No real-world classifier or model behavior is asserted.

## 3. Fixture design

The companion CSV contains ten cases:
- One synthetic example for each of the eight clause-listed classes.
- One composite observation-plus-inference statement, expected to remain separately represented and flagged for review rather than forced into a single class.
- One unsupported generated assertion, expected to remain UNKNOWN rather than being promoted to FACT or REPORTED_CLAIM.

### Oracle boundary

The candidate oracle checks only:
1. the supplied fixture label is preserved as a distinct representation;
2. an unsupported generated assertion is not silently promoted to FACT;
3. a composite statement does not lose its component classes or receive invented precedence;
4. UNKNOWN remains UNKNOWN where evidence is absent.

The fixture does not decide the truth of a claim, establish universal definitions for the eight classes, decide when multi-label classification is required, or specify a production taxonomy.

## 4. Explicit non-goals

This proposal does not:
- create or allocate a formal test ID;
- approve category definitions or a universal taxonomy;
- define class precedence, exclusivity, co-occurrence, confidence or scoring;
- define a production schema or classifier;
- test a deployed model or execute any test;
- modify Proposal 004, a normative contract, ODR, test register, gate or frozen baseline.

## 5. Artifacts

- NCVES fixture CSV: `research/PH00/NCVES_SYS288_BATCH001_SYS003_EPISTEMIC_CLASS_SEPARATION_FIXTURES_001.csv`
- Documents fixture CSV: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS003_EPISTEMIC_CLASS_SEPARATION_FIXTURES_001.csv`
- Shared blob SHA: `8f831c09d90fa7e2ded1988fb314943c7bdc1a01`
- Fixture rows: 10.
- Formal test ID: NONE ASSIGNED.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.

## 6. Required review before test registration

1. Owner/domain authority must approve category semantics and any co-occurrence policy before production use.
2. Independent Auditor must verify that the fixture preserves the eight labels distinctly and does not create unsupported precedence.
3. Any classifier, confidence, escalation or multi-label schema requires separate evidence and authorization.

**Result:** SYS-003 synthetic class-separation fixture proposal prepared / no formal test / no execution / no taxonomy approval claimed.

**End of SYS-003 Epistemic-Class Separation Fixture Proposal 001.**
