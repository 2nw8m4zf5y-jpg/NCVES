# NCVES PH-00 — Preliminary Research Review SYS-120…SYS-125

**Document ID:** NCVES-PH00-REVIEW-SYS120-SYS125-20261230
**Revision:** Rev0.1.0 DRAFT
**Date:** 2026-12-30
**Status:** PRELIMINARY ROW-LEVEL REVIEW / NOT ACCEPTED / NOT AUDITED / NOT TESTED
**Normative effect:** NONE
**Scope:** FND-008 Group 05 final source slice SYS-120…SYS-125 only (6 requirements).
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Authority, scope and boundaries

This review examines only SYS-120…SYS-125 from Batch 11. Batch 11 spans SYS-120…SYS-139; SYS-120…SYS-125 complete the Group 05 range SYS-101…SYS-125. No SYS-126+ requirement is reviewed here.

Authority:
- Engineering Mandate Rev0.7.1: APPROVED / ACTIVE.
- Continuous Execution Directive Rev0.1.0: APPROVED / ACTIVE / NON-NORMATIVE.
- System Contract Rev0.3.0: DRAFT working source; no normative promotion.
- Requirements Register Rev0.1.0: DRAFT / candidate records only.
- Roadmap Rev1.2.0: DRAFT / OWNER REVIEW REQUIRED / non-normative.
- B11 report/matrix/session log: Rev0.1.0 DRAFT / non-normative.

Original B11 artifacts remain immutable. The review does not choose an Oracle implementation or authorize acceptance tests.

## 2. Source lineage and baseline

B11 report, evidence matrix and session log were fetched from the original NCVES and Documents B11 source branches and from both current working branches. All six copies matched:
- Report: 6e2a7d09e75424e3d7af675806b4e74f52ff3938.
- Matrix: 2366de001fee6a508861ebd82b7dfdad74f724cb.
- Session log: aae14d217575d117c0b05794caa40b14a99c81bb.

Pinned internal inputs:
- Contract Rev0.3.0: e6a0bf2f11ac32467db93595202566b9e96cc575.
- Requirements Register Rev0.1.0: 48ba9c818ce27ba001fef303e790782f726b39fe.
- Roadmap Rev1.2.0: dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7.
- Historical B11 Roadmap Rev1.0.0 baseline: e908783993bedc1ef781f1721a6b0d036ea9d4ab.

Historical baseline is preserved; candidate membership is separately checked against Rev1.2.0.

## 3. Declaration and candidate mapping checks

- Exact declaration equality: 6/6 between Contract Rev0.3.0 §11.1 and Requirements Register Rev0.1.0.
- IDs are unique and contiguous: SYS-120…SYS-125.
- All eight candidate WI IDs resolve exactly in Roadmap Rev1.2.0: RM-NCVES-PH-08-WI-002…WI-007, RM-NCVES-PH-12-WI-006 and RM-NCVES-PH-14-WI-006.
- All three candidate gate IDs resolve exactly: NCVES-GATE-07, NCVES-GATE-08 and NCVES-GATE-10.
- All six register rows repeat the same eight candidate WIs and three candidate gates. Exact membership is verified; row-specific semantic relevance is not. No candidate mapping is promoted.

## 4. Source verification and limitations

### NASA Systems Engineering Handbook

NASA/SP-2016-6105 Rev2 §§5.3 Product Verification and 5.4 Product Validation distinguish verification against baselined requirements/acceptance criteria from validation of intended purpose in intended environments. NASA guidance supports a baselined verification plan and acceptance criteria; it does not define NCVES criticality thresholds or Oracle authority.

### NASA SWE-066 — Perform Testing

The exact B11 URL resolves to the legacy NASA Software Engineering Handbook page last updated 2017-10-16. It states tests should be traceable to requirements and requirements verified by one or more methods; it also describes independent testing/witnessing as best practice for higher-criticality classes. This is the exact cited page, not a claim that it is the current Version D page. The locator and page update date are recorded in the source register.

### ISO/IEC/IEEE 29119

Official public scope summaries for:
- 29119-2:2021 — generic software testing processes;
- 29119-3:2021 — test documentation templates/examples;
- 29119-4:2021 — test-design techniques.

The full standards text was not inspected. No detailed normative clause or mandatory process is attributed to these standards beyond their public scope descriptions.

### NIST SP 800-115

The 2008 NIST guide provides technical information-security testing and assessment guidance, including planning, conducting tests, analyzing findings and mitigation. It is security-testing guidance, not a universal NCVES Oracle specification.

### Oracle and metamorphic-testing research

Barr et al. (2015) survey the test-oracle problem: determining expected results is a distinct challenge, and automated/human Oracle forms have limitations. Segura et al. (2016) survey metamorphic testing as an approach where relations between executions can help when a single expected output is difficult to specify. These are research references, not normative NCVES policy.

## 5. Row-level findings

### SYS-120 — Critical requirement to verification procedure and acceptance criterion

**Declaration:** Every critical system requirement MUST map to at least one verification procedure and acceptance criterion.

NASA guidance supports baselined verification planning and requirement-linked acceptance criteria; SWE-066 explicitly supports traceability in its legacy page. ISO 29119 scope summaries support testing processes/documentation/techniques.

Open gaps: approved criticality taxonomy, coverage threshold, bidirectional mapping, procedure/criterion/test IDs, exact revision binding, orphan detection, criticality-change impact and evidence sufficiency.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Critical requirement with no procedure/criterion, orphan procedure, broad test mapped to unrelated requirements, changed criticality and stale acceptance criterion.

### SYS-121 — Critical claim support and falsification evidence

**Declaration:** Every critical research claim MUST identify what evidence could support and falsify it.

The Oracle literature and metamorphic testing support discriminating expected behavior and alternative evidence relations. They do not define NCVES claim taxonomy or a sufficient falsification plan.

Open gaps: criticality threshold, support/falsification criteria schema, expected-result authority, claim/evidence scope relation, search boundary, alternative hypotheses, closure condition and unresolved status.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Support-only claim, generic “more evidence” falsifier, non-discriminating test, alternative hypothesis and genuine counterexample.

### SYS-122 — Separate execution, observation, Oracle, verdict, review and Owner records

**Declaration:** Test execution, observed output, Oracle execution, semantic verdict, independent review, and owner acceptance MUST be separate records.

ISO 29119-2/3 public scopes and NASA objective-evidence guidance support process/document separation. The contract names distinct records, but the schema and authority boundaries are not complete.

Open gaps: record schemas, lifecycle/state transitions, actor/time, immutable links, exact SUT/test/Oracle revisions, reviewer authority and Owner decision identity.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Runner emits PASS directly, SUT output used as Oracle, reviewer note treated as Owner acceptance, missing record/link and event-order mutation.

### SYS-123 — No expected-result authority, no definitive correctness verdict

**Declaration:** A test without an identified expected-result authority MUST NOT be treated as a definitive correctness verdict.

Barr et al. support the Oracle problem; NASA verification requires acceptance criteria against a specified baseline. Execution success alone is not correctness.

Open gaps: expected-result authority taxonomy/hierarchy, acceptable human authority, source/criterion revision pinning, Oracle-absent status vocabulary, exploratory-result handling and prohibition of SUT self-certification.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Missing/stale/contradictory authority, SUT self-check, post-hoc invented expected result and valid exploratory run without definitive verdict.

### SYS-124 — Oracle declaration fields

**Declaration:** An Oracle MUST declare its basis, implementation, author/custodian, inputs, independence limitations, version, and failure modes.

Barr et al. describe multiple Oracle forms and limitations. The declared fields are a strong minimum but do not yet define registry lifecycle or validation.

Open gaps: typed schema, exact basis/source/criterion, implementation artifact digest, author/custodian identity, input snapshot, version immutability, validation history, scope/applicability, stale/disabled/failed state and change-impact handling.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Oracle missing one required field, changed implementation under same version, stale input, unknown custodian, hidden failure mode and Oracle without validation history.

### SYS-125 — Challenge Oracle independence across shared dependencies

**Declaration:** Oracle logic MUST be challenged for shared code, fixtures, source data, authorship, credentials, and trust-domain overlap with the system under test.

NASA SWE-066 describes independent testing/witnessing as best practice for higher-criticality projects; Barr et al. explain why Oracle forms can fail. These sources do not define an NCVES independence scoring/decision rubric.

Open gaps: overlap taxonomy, evidence for each dimension, shared specification/common-mode analysis, threshold for unacceptable overlap, compensating safeguards, reviewer qualification, residual-risk authority and re-assessment triggers.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Shared code, fixture, source data, author, credential and trust domain separately and in combination; prove overlap is disclosed and residual risk disposition is explicit.

## 6. Cross-row risks and interactions

1. SYS-120 requires a requirement-verification map; SYS-121 requires claim-specific support/falsification criteria.
2. SYS-122 record separation is a prerequisite for SYS-123 definitive verdict and SYS-124 Oracle validation.
3. SYS-123 prevents PASS when expected-result authority is absent; SYS-124 makes Oracle basis/inputs/version inspectable.
4. SYS-125 challenges common-mode defects across the SUT and Oracle; independent repository or credential labels alone are insufficient.
5. Owner acceptance remains separate from test verdict and independent review under SYS-122.

## 7. Finding-register impact

- FND-003 extended to SYS-120…SYS-125 because B11's historical baseline is Roadmap Rev1.0.0; current candidate membership is checked against Rev1.2.0.
- FND-014 extended to B11 because its original bibliography lacks per-source access dates and exact claim-level locators; this review source register supplements it without changing B11.
- No new source-identity or missing-citation finding was identified in this six-row slice.

## 8. Verification and limitations

- Exact declarations: 6/6.
- Candidate WI membership: 8/8 exact IDs resolve in Roadmap Rev1.2.0.
- Candidate gate membership: 3/3 exact IDs resolve in Roadmap Rev1.2.0.
- Source register includes exact access dates and locators, and explicitly records that ISO full text was not inspected.
- No test execution, Oracle execution, independent review, Owner acceptance, implementation or FND-008 acceptance test was performed.
- No Independent Audit is claimed.

## 9. Decision

**Review verdict:** 6 rows CONDITIONAL / UNDERSPECIFIED.
**Package status:** PRELIMINARY ROW-LEVEL REVIEW COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.
**Group 05 status:** IN PROGRESS; SYS-101…SYS-125 have preliminary row-level coverage 25/25.
**FND-008 status:** DRAFT / NOT EXECUTED.
**PH-00 status:** ENGINEERING IN PROGRESS / NOT ACCEPTED. GATE-00 OPEN. PH-01 NOT AUTHORIZED.

**End of Research Review SYS-120…SYS-125 Rev0.1.0 DRAFT.**
