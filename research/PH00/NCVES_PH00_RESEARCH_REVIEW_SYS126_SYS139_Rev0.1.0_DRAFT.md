# NCVES PH-00 — Preliminary Research Review SYS-126…SYS-139

**Document ID:** NCVES-PH00-REVIEW-SYS126-SYS139-20261230
**Revision:** Rev0.1.0 DRAFT
**Date:** 2026-12-30
**Status:** PRELIMINARY ROW-LEVEL REVIEW / NOT ACCEPTED / NOT AUDITED / NOT TESTED
**Normative effect:** NONE
**Scope:** FND-008 Group 06 first source slice SYS-126…SYS-139 only (14 requirements).
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Authority, scope and boundaries

This review examines only SYS-126…SYS-139 from Batch 11. Batch 11 spans SYS-120…SYS-139; SYS-120…SYS-125 were reviewed separately as the final Group 05 slice. No SYS-140+ requirement is reviewed here.

Authority:
- Engineering Mandate Rev0.7.1: APPROVED / ACTIVE.
- Continuous Execution Directive Rev0.1.0: APPROVED / ACTIVE / NON-NORMATIVE.
- System Contract Rev0.3.0: DRAFT working source; no normative promotion.
- Requirements Register Rev0.1.0: DRAFT / candidate records only.
- Roadmap Rev1.2.0: DRAFT / OWNER REVIEW REQUIRED / non-normative.
- B11 report/matrix/session log: Rev0.1.0 DRAFT / non-normative.

Original B11 artifacts remain immutable. Supplemental provenance sources do not prove original researcher attribution.

## 2. Source lineage and baseline

B11 report, evidence matrix and session log were fetched from original NCVES and Documents B11 source branches and current working branches. All six copies matched:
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

- Exact declaration equality: 14/14 between Contract Rev0.3.0 §§11.1–12.1 and Requirements Register Rev0.1.0.
- IDs are unique and contiguous: SYS-126…SYS-139.
- SYS-126…SYS-136: eight candidate WIs resolve exactly (PH-08 WI-002…WI-007, PH-12 WI-006, PH-14 WI-006); three candidate gates resolve exactly (GATE-07, GATE-08, GATE-10).
- SYS-137…SYS-139: six candidate WIs resolve exactly (PH-06 WI-001…WI-006); candidate Gate-05 resolves exactly.
- The register repeats each corresponding mapping set across its applicable row range. Exact membership is verified; semantic relevance and sufficiency remain candidate-only. No mapping is promoted.

## 4. Source verification and provenance

### NASA and ISO testing references

NASA Systems Engineering Handbook NASA/SP-2016-6105 Rev2 §§5.3/5.4 supports baselined verification and validation planning, criteria and intended-environment validation. The exact B11 SWE-066 URL is a legacy NASA Software Engineering Handbook page last updated 2017-10-16; it directly states test-to-requirement traceability and describes independent testing/witnessing as best practice. It is not represented as the current Version D page.

ISO/IEC/IEEE 29119-2/3/4:2021 official public scope summaries cover test processes, documentation and test-design techniques. The full standards text was not inspected; no detailed normative clause is claimed.

### NIST SP 800-115 and Oracle research

NIST SP 800-115 (2008) provides information-security testing and assessment guidance. Barr et al. (2015) survey test-oracle problems; Segura et al. (2016) survey metamorphic testing. These sources inform Oracle and test-design choices but do not prescribe NCVES's authority, independence or acceptance rubric.

### Missing B11 provenance bibliography records

B11 SYS-138 cites W3C PROV-DM/PROV-O, but B11 §9 lists only S-01…S-08 and contains no PROV-DM or PROV-O record. B11 SYS-139 cites PREMIS/W3C provenance patterns, but §9 has no PREMIS or W3C provenance source record. This review adds:
- W3C PROV-DM Recommendation (2013-04-30);
- W3C PROV-O Recommendation (2013-04-30);
- Library of Congress PREMIS Data Dictionary v3.0 (updated 2015-11).

All three are supplemental review-only sources. Original B11 researcher attribution remains UNKNOWN. FND-017 and FND-019 record the gaps.

## 5. Row-level findings

### SYS-126 — Oracle binding must fail closed

A null, missing, disabled, stale or unexecuted Oracle binding must be reported as absent or blocked, never PASS. The requirement is clear, but state precedence, stale detection, execution identity, revision match and dashboard aggregation are not defined.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Each null/missing/disabled/stale/unexecuted condition, stale version, failed execution and valid executed Oracle; no absent state may become PASS.

### SYS-127 — Independent Oracle evidence separate from SUT output

The separation requirement is clear. Open gaps: artifact/object schemas, raw output identity, actor/custodian, digest, provenance, independent storage/custody and comparison-event linkage. Separate fields in one mutable record are not sufficient proof of independent provenance.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** SUT output copied into Oracle field, shared log, colliding IDs, altered output and separate custody; preserve distinct identities and link only through comparison.

### SYS-128 — Expert rubric or human review when no objective Oracle exists

Human review is legitimate but not self-validating. Open gaps: reviewer qualifications, domain expertise, rubric version, conflict disclosure, independence, evidence access, inter-rater disagreement, adjudication, uncertainty and limitations.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Anonymous/unqualified reviewer, no rubric, conflicting reviewers, conflict of interest, missing evidence and unresolved disagreement.

### SYS-129 — Support diverse evaluation methods where applicable

The method list is broad. Applicability must be claim-specific: differential testing detects disagreement but not truth; metamorphic testing checks relations; statistical methods require sampling assumptions; simulation depends on model validity; human review depends on expertise/rubric.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Method applied outside assumptions, invalid metamorphic relation, differential majority treated as truth, statistical claim without sampling basis, simulation treated as real-world proof.

### SYS-130 — Risk-proportionate edge, negative, ambiguous, malformed, missing and adversarial cases

The case classes are explicit, but the risk scale, minimum coverage, threat model, fixture identity, expected-result authority and coverage oracle are absent.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Each case class mapped to risk and expected result; inject malformed/missing/adversarial inputs and verify declared behavior rather than silent defaults.

### SYS-131 — Version suites and review coverage/leakage/scoring changes

Suite versioning and change review are explicit. Open gaps: immutable suite identity, old/new diff schema, case deletion rationale, coverage-loss metric, contamination review, scoring changes, approval authority and rollback.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Remove difficult cases, alter expected results, relax thresholds, add duplicates, change scoring and inject leakage; require a reviewable diff and approval.

### SYS-132 — Preserve failed and invalid evaluations

The prohibition is clear. Open gaps: immutable run identity, invalidity taxonomy, correction/supersession events, retention/recovery, inclusion/exclusion rules and aggregate disclosure. Invalid does not mean irrelevant.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Failed/invalid run deletion, rerun overwrite, exclusion from aggregate and correction; original run remains retrievable with reason and linked successor.

### SYS-133 — Define V&V plans before execution

NASA and ISO public scope support planning and defined criteria. Open gaps: plan schema, approval authority, exact requirement baseline, scope, methods, environment, responsibilities, criteria, records, deviation handling and change control.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Execute without approved plan, create plan after run, change criterion after observation, omit environment or responsible actor; official execution must be blocked.

### SYS-134 — Validate critical user workflows with representative users or justified surrogate

NASA validation guidance supports intended-purpose and intended-environment validation. Open gaps: user-role/context sampling, representative criteria, sample adequacy, accessibility, consent/privacy, surrogate equivalence rationale, measures and limitations.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Convenience sample, developer-only walkthrough, unsuitable surrogate, unrealistic environment and missing user-context coverage.

### SYS-135 — Acceptance includes operational end-to-end scenarios

Unit tests alone cannot establish cross-module workflow acceptance. Open gaps: critical workflow inventory, production-equivalent environment, real permission/persistence boundaries, external dependencies, recovery paths, scenario coverage and acceptance authority.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** All unit tests pass while end-to-end persistence, permissions, source intake, evidence, status or recovery fails; acceptance must remain open.

### SYS-136 — Scope a passing test to exact build/commit/configuration/dataset/environment

The identity dimensions are named but the run manifest is incomplete. Add artifact digest, dependencies/tool versions, runner, feature flags, container/runtime, dataset/suite revision, environment identity, timestamp and immutable binding.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Branch name without commit, rebuilt artifact, changed dataset, altered flag or environment; no pass transfers to an untested identity.

### SYS-137 — Distinguish evidence from commentary

Evidence is the artifact/observation; commentary is explanation. Open gaps: typed evidence object, commentary relation, author/time, source locator, integrity, access restrictions, raw versus normalized form and claim linkage.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Summary replaces raw log, screenshot description presented as evidence, interpretation mistaken for observation and broken evidence link.

### SYS-138 — Link evidence to exact claim and scope

Evidence can support one claim and challenge another, and may apply only to a version, environment, jurisdiction or test scope. Open gaps: typed claim-evidence relation, support/challenge polarity, scope, validity interval, exact source revision/locator, transformation and provenance.

B11 cites PROV-DM/PROV-O without bibliography records; supplemental records are review-only.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Reuse evidence outside scope, omit contrary evidence, link one source to an entire requirement without locator, and apply an old-build result to a new commit.

### SYS-139 — Preserve raw observations separately from normalized interpretations where feasible and lawful

The lawful-retention qualification matters. Open gaps: raw/derived object model, transformation metadata, hashes, access/retention policy, redaction, lawful deletion exceptions, substitute evidence and link from interpretation to raw observation.

B11 cites PREMIS/W3C provenance patterns without bibliography records; supplemental records are review-only.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Verification:** Normalize over raw, redact without policy, delete raw data without recorded lawful basis, or fail to reconstruct the interpretation; preserve raw and derived identities where lawful.

## 6. Cross-row risks and interactions

1. SYS-126/127/128/129: Oracle absence, independence, human fallback and diverse methods must produce distinct typed outcomes.
2. SYS-130/131/132: risk-based cases, suite version changes and failed-run retention form one continuous evaluation history.
3. SYS-133/134/135/136: plans, representative-user validation, end-to-end acceptance and exact run identity must be bound to the same approved baseline.
4. SYS-137/138/139: evidence/commentary separation, claim/scope links and raw/derived preservation require coherent provenance identities.
5. SYS-132 and SYS-139: lawful retention constraints must not silently erase failed-run history or raw observations; any exception needs explicit authority and substitute evidence.

## 7. Finding-register impact

- FND-003 extended to SYS-126…SYS-139 for historical Roadmap Rev1.0.0 versus current candidate alignment.
- FND-014 extended to B11 source metadata.
- FND-017 extended to B11 SYS-138: PROV-O citation missing from B11 §9.
- FND-019 created: B11 SYS-138/139 cite PROV-DM/PREMIS provenance sources without corresponding B11 source-register entries.
- No original B11 citation is retroactively attributed to supplemental sources.

## 8. Verification and limitations

- Exact declarations: 14/14.
- Candidate WI membership: 8/8 for SYS-126…SYS-136 and 6/6 for SYS-137…SYS-139.
- Candidate gate membership: 3/3 for SYS-126…SYS-136 and 1/1 for SYS-137…SYS-139.
- Source register includes original B11 sources and separately marked review-only provenance sources.
- No Oracle execution, test execution, V&V execution, implementation, Independent Audit or Owner acceptance is claimed.

## 9. Decision

**Review verdict:** 14 rows CONDITIONAL / UNDERSPECIFIED.
**Package status:** PRELIMINARY ROW-LEVEL REVIEW COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.
**Group 06 status:** IN PROGRESS; SYS-126…SYS-139 have preliminary row-level coverage (14/25); SYS-140…SYS-150 remain.
**FND-008 status:** DRAFT / NOT EXECUTED.
**PH-00 status:** ENGINEERING IN PROGRESS / NOT ACCEPTED. GATE-00 OPEN. PH-01 NOT AUTHORIZED.

**End of Research Review SYS-126…SYS-139 Rev0.1.0 DRAFT.**
