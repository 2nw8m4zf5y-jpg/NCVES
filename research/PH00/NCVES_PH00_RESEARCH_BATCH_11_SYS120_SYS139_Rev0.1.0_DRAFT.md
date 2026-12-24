# NCVES PH-00 Research Batch 11 — SYS-120 through SYS-139

**Document ID:** NCVES-PH00-RESEARCH-B11-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group11-sys120-sys139-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-120 through NCVES-SYS-139 (20 requirements)

## 1. Executive conclusion

This group defines the test/evaluation and evidence chain needed to prevent the system from confusing a test run with a correctness verdict, an Oracle output with an independent review, or a successful report with owner acceptance.

The essential separation is:

1. requirement/claim and acceptance criterion;
2. verification procedure and validation plan;
3. SUT build and execution;
4. raw SUT observation;
5. Oracle definition and independent Oracle execution;
6. comparison result;
7. semantic verdict;
8. independent review;
9. owner acceptance.

These are separate records. A test can execute successfully as a process and still produce a failed, invalid, blocked or indeterminate result. An Oracle may be absent, stale, disabled or unexecuted. In those cases the system must not invent a PASS. A test without an identified expected-result authority cannot produce a definitive correctness verdict.

The Oracle itself must be inspectable: basis, implementation, author/custodian, inputs, independence limitations, version and failure modes. Independence is not established by using a different filename, account or programming language. The system must challenge common-mode risks including shared code, fixtures, source data, authorship, credentials and trust domain. Even then, independence is a matter of degree and declared limitations, not an automatic binary property.

The test-oracle literature identifies the oracle problem: observed output cannot be classified as correct without some source of expected behavior. Available approaches include specifications, reference models, contract-based checks, metamorphic relations and human/domain expertise. No one technique is universally sufficient. Where an objective Oracle is unavailable, an expert rubric or human review may be used, but its authority, qualifications, method and limitations must be recorded.

Critical requirements need traceability to verification procedures and acceptance criteria. Evaluation suites must include risk-proportionate edge, negative, ambiguous, malformed, missing-data and adversarial cases. Suite changes require review for coverage loss, leakage and scoring changes. Failed and invalid evaluations must remain in history; deleting them to improve apparent results is prohibited.

Verification and validation plans must be defined before execution and bind scope, method, environment, responsibilities, criteria and required records. Critical user workflows need representative-user validation or a justified surrogate with limitations. Acceptance must include operational end-to-end scenarios, not only unit tests. Every passing test must be scoped to its exact build, commit, configuration, dataset and environment.

Evidence is distinct from commentary. Raw observations must be preserved separately from normalized interpretations where feasible and lawful. Every evidence record must link to the exact claim and scope it supports or challenges. This is especially important for the NCVES Oracle problem: a test log, SUT output, Oracle output, reviewer note and final verdict cannot be merged into one report field.

**Requirement-level preliminary verdicts**
- SYS-120: CONDITIONAL
- SYS-121: CONDITIONAL
- SYS-122: CONDITIONAL
- SYS-123: CONDITIONAL
- SYS-124: CONDITIONAL
- SYS-125: UNDERSPECIFIED
- SYS-126: CONDITIONAL
- SYS-127: CONDITIONAL
- SYS-128: CONDITIONAL
- SYS-129: CONDITIONAL
- SYS-130: CONDITIONAL
- SYS-131: CONDITIONAL
- SYS-132: CONDITIONAL
- SYS-133: CONDITIONAL
- SYS-134: CONDITIONAL
- SYS-135: CONDITIONAL
- SYS-136: CONDITIONAL
- SYS-137: CONDITIONAL
- SYS-138: CONDITIONAL
- SYS-139: CONDITIONAL

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §11.1–§11.2 and §12.1.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-120–SYS-139.
- Research roadmap at Batch 10 intake, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, PH-06, PH-08, PH-12 and PH-14 work items.
- PH-00 research batches 01–10, retained in the source branch history.

### 2.2 Research questions

- RQ-01: How must critical requirements map to procedures and acceptance criteria?
- RQ-02: How can test execution, raw observations, Oracle execution, semantic verdict, independent review and owner acceptance remain separate?
- RQ-03: What constitutes an identified expected-result authority?
- RQ-04: What Oracle metadata and independence checks are necessary to prevent common-mode failure?
- RQ-05: What happens when no objective Oracle exists?
- RQ-06: Which evaluation methods and test-case classes are appropriate?
- RQ-07: How should test suites, plans, build/environment identity and raw evidence be versioned and preserved?

### 2.3 Research method and sources

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-06 evidence-record work items;
- PH-08 test/evaluation work items;
- PH-12 vertical-slice and independent-review work items;
- PH-14 acceptance and scale-readiness work items;
- NASA Systems Engineering Handbook product verification and validation;
- NASA Software Engineering Handbook SWE-066 testing guidance;
- ISO/IEC/IEEE 29119 software-testing process, documentation and technique descriptions;
- NIST SP 800-115 security testing guidance;
- peer-reviewed research on the test-oracle problem and metamorphic testing.

The NASA material is domain-specific guidance, not automatically binding NCVES policy. ISO/IEC/IEEE 29119 is an active standard with paid full text; this report relies only on its official public scope descriptions. The Oracle and metamorphic-testing papers are research literature, not standards.

### 2.4 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/domain review.
- UNKNOWN: not established by the available source material.

No test execution, Oracle execution, semantic verdict, independent review, owner acceptance or implementation was performed in this research batch.

## 3. Test, Oracle and evidence model

### 3.1 Separate records and lifecycle

A minimal chain should use distinct IDs and records:

- Requirement/Claim: what is being asserted or verified.
- Verification Procedure: how compliance will be checked.
- Acceptance Criterion: what observable result counts as meeting the requirement.
- Test Case: inputs, preconditions, steps and expected-result authority.
- Test Plan: scope, method, environment, responsibilities, criteria and records.
- SUT Execution: exact build/configuration/dataset/environment and execution status.
- Raw Observation: actual output/log/measurement, preserved without reinterpretation.
- Oracle Definition: expected-result basis, implementation, author/custodian, inputs, version and limitations.
- Oracle Execution: independent expected-result evaluation and output.
- Comparison: relation between observed and expected results.
- Semantic Verdict: pass/fail/indeterminate/blocked/invalid, with claim scope.
- Independent Review: reviewer, scope, independence assessment and decision.
- Owner Acceptance: explicit action against exact revision.

No state should be inferred merely from the existence of the preceding artifact.

### 3.2 Expected-result authority

A test Oracle needs an identified authority for expected behavior. Possible authorities include:
- approved requirement or specification;
- authoritative source or normative contract;
- validated reference model/implementation;
- independent algorithm or analytical derivation;
- property or invariant;
- metamorphic relation;
- simulation model with declared validity;
- expert rubric or qualified human adjudication.

The authority must be suitable for the exact claim and scope. A test can execute without an Oracle, but it cannot produce a definitive correctness verdict without one. A test output, SUT self-report, or assertion embedded in the same code under test is not automatically an independent expected-result authority.

### 3.3 Oracle declaration and independence

An Oracle record should identify:
- basis and expected-result authority;
- implementation and version;
- author, maintainer and custodian;
- inputs and their source/revision;
- output schema and decision rules;
- failure modes and known limitations;
- relationship to the SUT and its developers;
- shared code, fixtures, source data, authorship, credentials and trust-domain overlap;
- independent review or validation of the Oracle itself.

Independence is not proven by a separate repository or account. Shared source data may create common-mode errors even when code is separate. A reference implementation may share the same flawed interpretation as the SUT. An Oracle derived from SUT output is circular. Independence limitations must be declared and considered in the verdict.

### 3.4 Oracle absence and fail-closed behavior

Null, missing, disabled, stale or unexecuted Oracle bindings must resolve to explicit absent/blocked/invalid states. They must never default to PASS. Distinguish:
- ORACLE_ABSENT: no binding exists;
- ORACLE_DISABLED: binding exists but is intentionally disabled;
- ORACLE_STALE: binding does not match the pinned revision;
- ORACLE_NOT_EXECUTED: binding exists but no Oracle run occurred;
- ORACLE_FAILED: Oracle execution failed;
- ORACLE_INVALID: Oracle result cannot be trusted for this scope.

These are candidate states requiring owner approval. A test runner may report that the SUT process completed, but the correctness result remains indeterminate or blocked.

### 3.5 No objective Oracle: expert rubric or human review

When no objective Oracle exists, a declared expert rubric or human review can provide a bounded evaluation. The record should include reviewer qualification, rubric version, scope, evidence considered, conflicts/independence, uncertainty, disagreement and adjudication. Human judgment is not automatically objective or independent; limitations remain part of the result.

### 3.6 Evaluation techniques

The system should support techniques where applicable:
- deterministic/reference-based comparison;
- property-based testing;
- metamorphic testing;
- differential testing;
- statistical evaluation;
- simulation;
- expert rubric;
- human review.

Each technique has different assumptions. A metamorphic relation checks a relationship between outputs, not necessarily absolute correctness. Differential testing finds disagreements between implementations but cannot determine which is correct without an authority. Statistical testing supports probabilistic claims only under sampling assumptions. Simulation results depend on model validity. Human review depends on expertise, rubric quality and adjudication.

### 3.7 Evaluation suite integrity

An evaluation suite should be versioned. Every change must be reviewed for:
- coverage added or lost;
- altered expected results;
- changed scoring or thresholds;
- data leakage or contamination;
- duplicate or near-duplicate cases;
- changed source/build/environment assumptions;
- test removals or exclusions;
- historical comparability.

Failed, invalid, blocked and superseded evaluations remain in history. A corrected evaluation creates a new run or correction event; it does not erase the old result.

### 3.8 Verification and validation plans

Before execution, a plan should define scope, method, environment, responsibilities, entry/exit conditions, criteria, expected-result authority and required records. Verification demonstrates compliance with specified requirements. Validation demonstrates that the realized product meets intended user/stakeholder needs in its intended environment. The two can use similar techniques but answer different questions.

### 3.9 Exact run identity

A passing test is bound to:
- source commit and build artifact digest;
- build configuration and feature flags;
- dataset and test-suite revisions;
- test procedure and Oracle versions;
- runtime environment and dependencies;
- device/hardware or simulator identity where relevant;
- relevant seeds, parameters and runner versions;
- execution timestamp and logs.

A pass on one build/configuration does not automatically transfer to another.

### 3.10 Evidence versus commentary

Evidence is the raw or controlled artifact that can be inspected: output, log, measurement, image, report, source revision or signed record. Commentary is the explanation or interpretation of that artifact. Both are useful, but they must remain distinct. Evidence links to exact claims and scope, and may support or challenge a claim.

Raw observations should be preserved separately from normalized interpretations where feasible and lawful. If privacy, licensing or retention rules prevent preservation of raw material, record the limitation and the permitted derivative/locator instead of silently substituting commentary.

## 4. Requirement-by-requirement findings

### SYS-120 — Critical requirements map to verification procedure and acceptance criterion

**Declaration:** Every critical system requirement must map to at least one verification procedure and acceptance criterion.

**Evidence:** Contract §11.1; NASA SWE-066 states that tests should be traceable to requirements and requirements should be tested; NASA product verification guidance requires a baselined verification plan and acceptance criteria for each requirement.

**Analysis:** A critical requirement without a procedure or criterion cannot be objectively verified. Mapping must be bidirectional: each critical requirement has coverage, and each procedure maps to one or more requirements. The criticality classification itself must be controlled.

**Failure modes:** requirement has test title but no expected criterion; test is orphaned; criticality changed without coverage review; one broad test claims to cover unrelated requirements.

**Proposal:** Maintain a requirement-verification matrix with procedure ID, acceptance criterion ID, test case IDs, expected-result authority and coverage status.

**Preliminary verdict:** CONDITIONAL. The mapping requirement is clear, but criticality criteria and coverage adequacy rules are not.

**Proposed verification:** Create critical requirements with missing, partial and complete mappings; verify readiness is blocked until procedure and criterion links exist.

### SYS-121 — Critical research claims identify supporting and falsifying evidence

**Declaration:** Every critical research claim must identify what evidence could support and falsify it.

**Evidence:** Contract §11.1; PH-08 adversarial reasoning work items; the test-oracle literature identifies the need for expected behavior and discriminating evidence.

**Analysis:** A claim needs both a support path and a falsification path. A statement that only lists supporting sources is vulnerable to confirmation bias. The falsification condition must be specific enough to guide a test or search.

**Failure modes:** generic “more evidence” condition; no contrary evidence sought; claim cannot be distinguished from an alternative; evidence scope does not match claim scope.

**Proposal:** Add support criteria, falsification criteria, expected-result authority and evidence-search outcome to the claim record.

**Preliminary verdict:** CONDITIONAL. The requirement is clear, but specificity and sufficiency rules for critical claims need definition.

**Proposed verification:** Review critical claims and reject non-testable falsification conditions.

### SYS-122 — Separate test, observation, Oracle, verdict, independent review and owner acceptance records

**Declaration:** Test execution, observed output, Oracle execution, semantic verdict, independent review and owner acceptance must be separate records.

**Evidence:** Contract §11.1; ISO/IEC/IEEE 29119-2/3 public scope descriptions; NASA SWE-066 objective-evidence guidance.

**Analysis:** This separation is foundational. A test execution record reports what ran; observation records what happened; Oracle execution reports expected behavior; verdict compares them; independent review assesses the evidence and reasoning; owner acceptance is a separate authority decision.

**Failure modes:** test runner writes PASS directly; SUT output is used as Oracle; reviewer note becomes owner acceptance; report combines all layers without traceable IDs.

**Proposal:** Define distinct record types and immutable links between them. Each record has its own lifecycle, actor, time, revision and authority.

**Preliminary verdict:** CONDITIONAL. The separation is explicit, but schemas, transitions and authorization boundaries require definition.

**Proposed verification:** Complete each stage independently and verify no downstream state is created without the required upstream record.

### SYS-123 — No expected-result authority means no definitive correctness verdict

**Declaration:** A test without an identified expected-result authority must not be treated as a definitive correctness verdict.

**Evidence:** Barr et al. (2015) describe the test-oracle problem: distinguishing desired behavior from incorrect behavior requires an oracle; human judgment remains necessary where automated oracles are insufficient. NASA verification requires acceptance criteria against a specified baseline.

**Analysis:** Execution success is not correctness. Without a source of expected behavior, the system may report observed output or exploratory findings, but not a definitive PASS/FAIL against the requirement.

**Failure modes:** no expected result but runner says PASS; SUT self-check treated as independent authority; undocumented assumption used as expected output; test author invents result after execution.

**Proposal:** Require an Oracle/authority reference before definitive verdict. If absent, status is ORACLE_ABSENT or INDETERMINATE.

**Preliminary verdict:** CONDITIONAL. The rule is strong, but the authority taxonomy and indeterminate result model need approval.

**Proposed verification:** Execute tests with and without expected-result authority; verify only the former can produce a definitive correctness verdict.

### SYS-124 — Oracle declaration fields

**Declaration:** An Oracle must declare basis, implementation, author/custodian, inputs, independence limitations, version and failure modes.

**Evidence:** Contract §11.1; Barr et al. survey discusses specification, model, contract and human oracles and their limitations; NASA independent testing guidance.

**Analysis:** Oracle metadata is needed to evaluate whether the expected result is trustworthy and applicable. The Oracle itself is an artifact that can be wrong, stale or biased. Its version and inputs must be pinned.

**Failure modes:** Oracle has no declared authority; implementation hidden; custodian unknown; inputs differ from SUT scope; limitations omitted; Oracle version silently changes.

**Proposal:** Use an Oracle registry with required fields, immutable revisions and validation history.

**Preliminary verdict:** CONDITIONAL. Required fields are listed, but Oracle trust criteria and validation policy need definition.

**Proposed verification:** Register valid and incomplete Oracle definitions; verify incomplete/stale Oracle cannot be bound as an authoritative result.

### SYS-125 — Challenge Oracle independence for shared code, fixtures, source data, authorship, credentials and trust domain

**Declaration:** Oracle logic must be challenged for shared code, fixtures, source data, authorship, credentials and trust-domain overlap with the SUT.

**Evidence:** Contract §11.1; NASA SWE-066 notes formal testing witnessed/approved by an independent organization outside the development team as a best practice for higher-criticality projects; Barr et al. describe limitations of all Oracle forms.

**Analysis:** Independence is multidimensional. Separate code can still share flawed fixtures or source interpretations; separate credentials can still share administrative control; separate authors can still share a common faulty specification. The system needs an explicit threat/overlap assessment and a rule for unacceptable common-mode risk.

**Failure modes:** Oracle copied from SUT; shared fixtures encode same bug; common author/custodian; common credentials/admin; same trust domain controls both; independence asserted solely because components are in separate repositories.

**Proposal:** Record independence dimensions, evidence, threats, safeguards and residual limitations. Require independent reviewer/owner decision for material residual risks.

**Preliminary verdict:** UNDERSPECIFIED. The overlap dimensions are named, but the scoring/decision criteria and unacceptable-risk threshold are not defined.

**Proposed verification:** Test Oracle/SUT pairs with shared code, fixture, source data, author, credential and trust domain individually and in combination; verify limitations and verdict effects are explicit.

### SYS-126 — Missing/null/disabled/stale/unexecuted Oracle never PASS

**Declaration:** A null, missing, disabled, stale or unexecuted Oracle binding must be reported as absent or blocked, never as PASS.

**Evidence:** Contract §11.1; fail-closed control design; NASA verification requires an approved plan and criteria before verification.

**Analysis:** This is a fail-closed requirement. The system must distinguish missing, stale and unexecuted states rather than collapsing them into generic failure or success.

**Failure modes:** null binding defaults to true; stale Oracle reused; disabled Oracle ignored; execution status omitted; dashboard treats missing as no failures.

**Proposal:** Implement explicit Oracle-binding states and require successful, revision-matched Oracle execution before PASS.

**Preliminary verdict:** CONDITIONAL. The prohibition is unambiguous, but exact absent/blocked state taxonomy and stale-detection rules need definition.

**Proposed verification:** Inject null, missing, disabled, stale and unexecuted bindings; assert no path returns PASS.

### SYS-127 — Independent Oracle evidence separate from SUT output

**Declaration:** Independent Oracle evidence must be separately identifiable from SUT output.

**Evidence:** Contract §11.1; NASA independent testing guidance; Barr et al. Oracle survey.

**Analysis:** SUT and Oracle outputs must have distinct provenance and storage identities. The comparison record links them but must not overwrite either. A shared file containing both results without source attribution is inadequate.

**Failure modes:** SUT output copied into Oracle field; Oracle output derived from SUT; combined log loses actor/source; output identifiers collide.

**Proposal:** Separate SUT execution, raw observation, Oracle execution and comparison records with exact IDs and digests.

**Preliminary verdict:** CONDITIONAL. The separation is clear, but schemas and provenance checks need definition.

**Proposed verification:** Create paired SUT/Oracle runs and attempt to substitute one output for the other; verify origin checks reject substitution.

### SYS-128 — Expert rubric or human review where no objective Oracle exists

**Declaration:** Where no objective Oracle exists, use a declared expert rubric or human review and report limitations.

**Evidence:** Barr et al. (2015) explain that human/domain expertise can provide informal Oracle guidance where automated methods are inadequate; NASA validation uses analysis, inspection, demonstration and test according to product/context.

**Analysis:** Human review is a legitimate evaluation method, but not a magical source of certainty. Reviewer qualifications, rubric version, evidence, conflicts, inter-rater disagreement and adjudication must be documented. If reviewers disagree, the result may remain unresolved.

**Failure modes:** anonymous reviewer; no rubric; unqualified review; one reviewer treated as objective; disagreement suppressed; limitations omitted.

**Proposal:** Require reviewer qualification and conflict record, rubric version, scope, evidence, result, uncertainty and adjudication route.

**Preliminary verdict:** CONDITIONAL. The fallback is clear, but reviewer qualification, independence and disagreement policy need definition.

**Proposed verification:** Evaluate same case with qualified reviewers and a declared rubric; inject disagreement and verify it remains visible pending adjudication.

### SYS-129 — Support diverse evaluation methods where applicable

**Declaration:** Support deterministic, reference-based, property-based, metamorphic, differential, statistical, simulation, expert-rubric and human-review methods where applicable.

**Evidence:** Barr et al. survey covers specifications, models, contract-based and metamorphic oracles; Segura et al. (2016) survey metamorphic testing; ISO/IEC/IEEE 29119-4 public scope describes test-design techniques; NASA lists testing, analysis, inspection and demonstration.

**Analysis:** These methods address different Oracle gaps. Differential testing reveals disagreement but not which implementation is correct. Metamorphic testing checks relations, not necessarily absolute outputs. Statistical testing requires sampling assumptions. Simulation depends on model validity. Human review depends on rubric and expertise.

**Failure modes:** method applied outside assumptions; differential majority treated as truth; metamorphic relation itself wrong; statistical conclusion without sampling basis; simulation output treated as real-world proof.

**Proposal:** Maintain a method registry with applicability, assumptions, expected-result authority and limitations. Selection is claim-specific.

**Preliminary verdict:** CONDITIONAL. Method families are listed, but applicability and validation criteria are not.

**Proposed verification:** Apply each method to a suitable and unsuitable case; verify method selection and limitation reporting.

### SYS-130 — Risk-proportionate edge/negative/ambiguous/malformed/missing/adversarial cases

**Declaration:** Evaluation cases must include edge cases, negative cases, ambiguous inputs, malformed sources, missing data and adversarial examples proportionate to risk.

**Evidence:** NASA SWE-066 lists off-nominal, stress, error and acceptance testing; NIST SP 800-115 covers technical security testing and assessment; ISO/IEC/IEEE 29119-4 describes test-design techniques.

**Analysis:** A nominal-only suite does not establish robustness. Risk proportion determines coverage depth, not whether important failure classes are silently ignored. Each case should map to a requirement/claim and expected-result authority.

**Failure modes:** edge cases omitted; adversarial case not tied to threat model; malformed input accepted without declared behavior; missing data silently defaulted; risk rating used without rationale.

**Proposal:** Define risk-based case selection with documented rationale, class coverage and unresolved gaps.

**Preliminary verdict:** CONDITIONAL. Case classes are explicit, but risk scale and minimum coverage rules are unspecified.

**Proposed verification:** Inspect suites for all required case classes and compare coverage to risk classification.

### SYS-131 — Version suites and review changes for coverage loss, leakage and scoring changes

**Declaration:** Evaluation suites must be versioned and changes reviewed for coverage loss, leakage and altered scoring.

**Evidence:** ISO/IEC/IEEE 29119-3 provides test documentation templates; NIST SP 800-115 emphasizes planned testing and analysis; NIST AI 600-1 recommends evaluation data and method documentation.

**Analysis:** Suite changes can improve quality or silently weaken the evaluation. The change record must compare old/new cases, expected results, scoring, coverage, data exposure and contamination.

**Failure modes:** difficult tests removed; scoring thresholds relaxed; duplicate cases inflate coverage; expected results edited after failure; suite version changes without rationale.

**Proposal:** Use immutable suite revisions and a change-impact report with additions/removals/edits, coverage delta, leakage assessment, scoring delta and approval.

**Preliminary verdict:** CONDITIONAL. The review dimensions are clear, but thresholds and approval authority need definition.

**Proposed verification:** Remove critical cases, alter thresholds, add duplicates and expose evaluation data; verify review detects and records each impact.

### SYS-132 — Failed/invalid evaluations remain in history

**Declaration:** Failed or invalid evaluations must remain in history and must not be deleted to improve apparent scores.

**Evidence:** Contract §11.1; NIST audit/record retention principles; NASA test reporting includes failed/blocked cases and anomalies.

**Analysis:** Historical runs are part of the evidence trail. Invalid does not mean irrelevant; it may reveal a test defect, environment issue or Oracle problem. Corrections should create new records and preserve old results.

**Failure modes:** failed runs deleted; invalid runs excluded without disclosure; rerun overwrites previous; aggregate uses only successful runs with no reason.

**Proposal:** Append-only run history with status and validity reason; aggregates disclose inclusion/exclusion rules and all prior runs remain retrievable.

**Preliminary verdict:** CONDITIONAL. The prohibition is clear, but retention, correction and aggregate inclusion rules need definition.

**Proposed verification:** Fail and invalidate runs, rerun successfully, and verify all versions remain visible with accurate aggregate treatment.

### SYS-133 — Verification/validation plans defined before execution

**Declaration:** Verification and validation plans must define scope, methods, environments, responsibilities, criteria and required records before execution.

**Evidence:** NASA product verification requires a baselined verification plan and specified requirements baseline with acceptance criteria; ISO/IEC/IEEE 29119-2/3 define test process and documentation structures.

**Analysis:** Plans need approval/versioning and controlled changes. Execution against a changed plan must identify the applicable revision and deviations.

**Failure modes:** plan created after run; acceptance criterion retrofitted to observed output; environment unspecified; responsibility unclear; required record list incomplete.

**Proposal:** Enforce a READY-TO-EXECUTE gate requiring approved plan revision, environment and acceptance criteria before any official run.

**Preliminary verdict:** CONDITIONAL. Required plan fields are clear, but approval and change-control rules are unspecified.

**Proposed verification:** Attempt execution with missing or post-dated plan; verify official run is blocked or classified exploratory.

### SYS-134 — Validate critical user workflows with representative users or justified surrogate

**Declaration:** Critical user workflows must be validated with representative users or a justified surrogate method.

**Evidence:** NASA product validation distinguishes intended-purpose validation in intended environment from requirement verification; NASA handbook calls for stakeholder/user expectations and realistic environments.

**Analysis:** Representative users should reflect relevant roles, expertise and context. If unavailable, surrogate methods may be used but must state why they are suitable and what they cannot establish. Developer-only walkthroughs are not automatically representative.

**Failure modes:** convenience sample treated as representative; surrogate has no rationale; workflow tested in unrealistic environment; user feedback not linked to acceptance criteria.

**Proposal:** Define user profiles, workflow scenarios, sampling rationale, environment, measures and surrogate limitations.

**Preliminary verdict:** CONDITIONAL. The principle is clear, but representativeness and surrogate-acceptance criteria need definition.

**Proposed verification:** Test with target users and a surrogate; compare coverage and disclose limitations before acceptance.

### SYS-135 — Acceptance includes operational end-to-end scenarios, not only unit tests

**Declaration:** Acceptance must include operationally meaningful end-to-end scenarios, not only unit tests.

**Evidence:** NASA SWE-066 lists integration, system, validation, end-to-end and acceptance testing; NASA verification guidance requires controlled conditions and objective evidence.

**Analysis:** Unit tests establish local behavior but cannot alone validate workflows across modules, persistence, permissions, source intake, evidence, status and reporting. End-to-end scope should reflect actual user operations and failure/recovery paths.

**Failure modes:** all unit tests pass but end-to-end workflow fails; integration environment omits real permissions; persistence/reload not tested; acceptance based on mocked dependencies only.

**Proposal:** Define critical operational scenarios with real interfaces/dependencies or justified production-equivalent surrogates, including negative/recovery paths.

**Preliminary verdict:** CONDITIONAL. The requirement is clear, but operational scenario coverage and realism criteria are not.

**Proposed verification:** Execute representative workflows across intake, itemization, research, evidence, review, persistence/reload and report.

### SYS-136 — Passing test scoped to exact build/commit/config/dataset/environment

**Declaration:** A passing test must be scoped to exact build, commit, configuration, dataset and environment.

**Evidence:** NASA verification uses a specified requirements baseline and product configuration; ISO/IEC/IEEE 29119 test documentation includes test environment and test records.

**Analysis:** A pass is conditional on the tested artifact and environment. It cannot transfer to another commit, build configuration, dataset or runtime. Relevant tool versions, test runner and dependencies should also be captured.

**Failure modes:** test result tied only to branch name; APK rebuilt after test; dataset updated in place; environment version missing; configuration/feature flag differs.

**Proposal:** Store an immutable run manifest with commit SHA, artifact digest, build/configuration, dataset/suite revision, environment, runner/dependencies and timestamp.

**Preliminary verdict:** CONDITIONAL. Required dimensions are explicit, but minimum environment/tool metadata and artifact identity rules need definition.

**Proposed verification:** Rebuild same commit with changed config, change dataset and environment separately; verify old PASS does not transfer.

### SYS-137 — Evidence distinguished from commentary

**Declaration:** Evidence must be distinguished from commentary about evidence.

**Evidence:** Contract §12.1; NASA SWE-066 objective evidence examples; ISO/IEC/IEEE 29119-3 test documentation.

**Analysis:** Evidence is the artifact/observation; commentary is explanation. Commentary may describe, qualify or challenge evidence but cannot replace it. A report that says “test passed” without the raw result is commentary, not sufficient evidence.

**Failure modes:** screenshot description stored as evidence; summary replaces raw log; author interpretation is mistaken for observed output; report links broken artifact.

**Proposal:** Separate evidence object and commentary record; preserve evidence identity, provenance, source location, integrity and access restrictions.

**Preliminary verdict:** CONDITIONAL. The distinction is clear, but evidence type taxonomy and minimum integrity metadata need definition.

**Proposed verification:** Submit raw logs plus commentary, commentary alone and inaccessible evidence; verify only actual evidence objects are counted as evidence.

### SYS-138 — Evidence linked to exact claim and scope it supports or challenges

**Declaration:** Evidence must be linked to the exact claim and scope it supports or challenges.

**Evidence:** Contract §12.1; W3C PROV-DM/PROV-O; NASA requirements traceability and verification guidance.

**Analysis:** Evidence is not globally supportive. It may support one claim, challenge another, and apply only to a particular version, environment, jurisdiction or test scope. The relation must identify support/challenge polarity and applicability.

**Failure modes:** evidence reused outside its scope; contrary evidence omitted; one source linked to entire requirement without locator; result for old build used for current commit.

**Proposal:** Use claim-evidence relations with polarity, scope, exact source revision/locator, method, validity interval and rationale.

**Preliminary verdict:** CONDITIONAL. The requirement is clear, but relation schema and scope taxonomy need definition.

**Proposed verification:** Link one evidence item to two claims with different polarity and scope; verify no global support status is inferred.

### SYS-139 — Preserve raw observations separately from normalized interpretations where feasible and lawful

**Declaration:** Preserve raw observations separately from normalized interpretations where feasible and lawful.

**Evidence:** Contract §12.1; PREMIS/W3C provenance patterns; NASA objective-evidence requirements.

**Analysis:** Raw observations are the closest record of what was actually observed. Normalization, parsing, redaction, aggregation and interpretation create derivatives. Where law, privacy, licensing or retention constraints prevent raw retention, the system must record why and what substitute is retained.

**Failure modes:** normalized text overwrites raw log; redaction destroys original without a lawful retention policy; interpretation cannot be traced to raw observation; missing raw evidence is hidden.

**Proposal:** Store raw observation and derived interpretation as separate linked objects with hashes, locators, transformation metadata and access/retention policy.

**Preliminary verdict:** CONDITIONAL. The distinction is sound, but lawful-feasibility decision criteria and exception handling need definition.

**Proposed verification:** Normalize, redact and interpret a test output; verify raw observation remains unchanged where permitted and any lawful exception is documented.

## 5. Cross-requirement risks and interactions

1. **SYS-120 / SYS-133:** Requirement-to-test mapping is meaningful only when verification plans and acceptance criteria are baselined before execution.
2. **SYS-121 / SYS-123:** Falsification criteria need an expected-result authority; otherwise a test may be exploratory rather than definitive.
3. **SYS-122 / SYS-127:** SUT output and Oracle output must be distinct records and must not be substituted.
4. **SYS-124 / SYS-125:** Oracle metadata is necessary to assess common-mode and independence limitations.
5. **SYS-125 / SYS-128:** Human/expert review can be a fallback Oracle but requires qualification, conflict and independence assessment.
6. **SYS-126 / SYS-123:** Missing or stale Oracle means no definitive correctness verdict.
7. **SYS-129 / SYS-123:** Some methods provide relational or statistical evidence rather than a single expected value; their authority and limitations must be declared.
8. **SYS-130 / SYS-131:** Evaluation suite revisions must preserve adversarial coverage and review coverage loss.
9. **SYS-132 / SYS-091:** Failed/invalid evaluations remain historical records and aggregate inclusion rules must be explicit.
10. **SYS-134 / SYS-135:** User validation and operational end-to-end acceptance answer different questions and may both be needed.
11. **SYS-136 / SYS-133:** A test plan and run manifest must bind the exact build/configuration/dataset/environment.
12. **SYS-137 / SYS-138:** Evidence object and claim relation are distinct from commentary about that evidence.
13. **SYS-139 / SYS-048:** Raw observation retention must respect confidentiality, license, privacy and deletion rules while preserving traceability where lawful.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Critical requirement coverage | SYS-120 | Critical requirement maps to procedure and criterion | Critical requirement lacks criterion but reports covered |
| Claim support/falsification | SYS-121 | Support and falsification paths recorded | Generic non-testable counterevidence statement |
| Record separation | SYS-122 | Six lifecycle records have separate IDs | One test record auto-creates verdict/review/acceptance |
| Expected-result authority | SYS-123 | Oracle authority resolves to exact revision | No authority but definitive PASS |
| Oracle definition | SYS-124 | Oracle registry record complete | Missing basis/version/failure modes |
| Oracle independence challenge | SYS-125 | Overlap dimensions and residual limits assessed | Shared code/data/author/credentials hidden |
| Oracle fail-closed binding | SYS-126 | Valid current Oracle required for PASS | Null/stale/disabled/unexecuted binding returns PASS |
| Oracle/SUT provenance | SYS-127 | Separate outputs and exact origin | SUT output substituted as Oracle output |
| Expert/human fallback | SYS-128 | Qualified review with rubric and limitations | Unqualified anonymous reviewer auto-accepts |
| Method support | SYS-129 | Suitable methods available for test classes | Method applied outside assumptions |
| Risk-proportionate cases | SYS-130 | Edge/negative/ambiguous/malformed/missing/adversarial coverage | Nominal-only suite marked complete |
| Suite change control | SYS-131 | Coverage/leakage/scoring delta reviewed | Critical tests removed without review |
| Historical failures | SYS-132 | Failed/invalid runs retained after rerun | Failed run deleted or overwritten |
| Pre-execution plan | SYS-133 | Approved plan before official run | Plan retrofitted after output |
| User validation | SYS-134 | Representative users or justified surrogate | Developer walkthrough treated as user validation |
| End-to-end acceptance | SYS-135 | Operational scenario across system boundaries | Unit tests only satisfy acceptance |
| Exact run identity | SYS-136 | PASS pinned to build/config/dataset/environment | PASS transferred to changed artifact |
| Evidence/commentary separation | SYS-137 | Raw artifact and commentary separately stored | Commentary alone counted as evidence |
| Claim/scope evidence link | SYS-138 | Evidence linked with polarity and exact scope | Evidence generalized beyond scope |
| Raw/normalized separation | SYS-139 | Raw observation preserved and derivative linked | Normalization overwrites raw without exception record |

A complete acceptance plan must add exact fixtures, runner/environment, raw outputs, expected results, Oracle identity and evidence-retention rules before execution.

## 7. Research limitations and unresolved decisions

- No frozen criticality taxonomy or requirement-to-test coverage threshold was found.
- No canonical expected-result authority taxonomy or authority hierarchy was approved.
- No Oracle registry schema or Oracle-validation lifecycle was frozen.
- No independence scoring/decision rubric for shared code, fixtures, data, authorship, credentials and trust domain was approved.
- No Oracle absent/stale/disabled/unexecuted status vocabulary was approved.
- No human/expert reviewer qualification, conflict or adjudication policy was approved.
- No owner-approved applicability matrix for deterministic/reference/property/metamorphic/differential/statistical/simulation/human methods was found.
- No risk scale or minimum adversarial coverage threshold was approved.
- No suite-change coverage-loss/leakage/scoring approval criteria were frozen.
- No verification/validation plan approval and change-control schema was frozen.
- No representative-user sampling or surrogate acceptance rubric was approved.
- No operational end-to-end scenario baseline was approved.
- No minimum exact environment manifest or artifact-digest schema was frozen.
- No evidence type taxonomy, claim-scope relation schema or raw-observation lawful-retention exception policy was approved.
- Full ISO/IEC/IEEE 29119 text was not inspected; only official public scope summaries were used.
- No test execution, Oracle execution, independent review, owner acceptance, implementation or audit was performed.

## 8. Decision record

**Decision:** Is SYS-120–SYS-139 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-06/PH-08/PH-12/PH-14 roadmap work items; NASA Systems Engineering Handbook; NASA Software Engineering Handbook SWE-066; ISO/IEC/IEEE 29119 public scope descriptions; NIST SP 800-115; Barr et al. (2015) test-oracle survey; Segura et al. (2016) metamorphic-testing survey.

**Assumptions:** NCVES requires independent expected-result evaluation for critical tests and traceable evidence from SUT execution through owner acceptance. This follows the contract and current NCVES Oracle problem, but does not choose a particular Oracle implementation.

**Material risks:** SUT self-certification; absent Oracle reported as PASS; common-mode Oracle defects; unknown expected-result authority; stale Oracle bindings; evidence/interpretation conflation; unit-test-only acceptance; build/environment drift; deletion of failed runs; untraceable raw observations.

**Counterevidence considered:** Not every test needs a fully independent Oracle; deterministic, property-based, metamorphic, differential and statistical methods may be appropriate in different contexts. A human reviewer may be the only available Oracle for some claims, but must be qualified and transparent about limitations. Exact reproducibility can be constrained by environment/tool availability; this does not justify omitting run identity.

**Alternative:** Establish a typed test-evidence model first: requirement/claim, procedure, criterion, SUT run, raw observation, Oracle definition/run, comparison, verdict, independent review and owner acceptance. Add method-specific Oracle plugins only after their independence and expected-result authority are defined.

**Conditions to change verdict:** Owner-approved Oracle authority taxonomy and independence rubric; fail-closed Oracle states; test/Oracle/evidence record schemas; critical requirement traceability matrix; versioned suite and plan controls; exact build/environment manifests; human fallback qualification; representative end-to-end validation; negative/adversarial tests; independent review when requested.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary standards and institutional guidance

- **S-01 — NASA Systems Engineering Handbook, §5.3 Product Verification and §5.4 Product Validation.** https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf  
  Verification requires a baselined plan, specified requirements and acceptance criteria; validation checks intended purpose in the intended environment.
- **S-02 — NASA Software Engineering Handbook, SWE-066 Perform Testing.** https://swehb.nasa.gov/spaces/7150/pages/16450267/SWE-066%2B-%2BPerform%2BTesting  
  Provides testing traceability, planning, objective evidence, independent witnessing, test logs and reporting guidance.
- **S-03 — ISO/IEC/IEEE 29119-2:2021, Software Testing — Test Processes.** https://standards.ieee.org/ieee/29119-2/7498/  
  Official scope describes generic processes for governing, managing and implementing software testing.
- **S-04 — ISO/IEC/IEEE 29119-3:2021, Software Testing — Test Documentation.** https://standards.ieee.org/ieee/29119-3/7499/  
  Official scope describes test documentation templates and examples.
- **S-05 — ISO/IEC/IEEE 29119-4:2021, Software Testing — Test Techniques.** https://standards.ieee.org/ieee/29119-4/10779/  
  Official scope describes test-design techniques and their use to generate evidence.
- **S-06 — NIST SP 800-115, Technical Guide to Information Security Testing and Assessment.** https://csrc.nist.gov/pubs/sp/800/115/final  
  Guidance for planning/conducting technical security tests, analyzing findings and developing mitigation strategies.

### Peer-reviewed research

- **S-07 — Barr, Harman, McMinn, Shahbaz and Yoo (2015), The Oracle Problem in Software Testing: A Survey.** https://doi.org/10.1109/TSE.2014.2372785  
  Surveys Oracle approaches and the limits of automated and human expected-result determination.
- **S-08 — Segura, Fraser, Sánchez and Ruiz-Cortés (2016), A Survey on Metamorphic Testing.** https://doi.org/10.1109/TSE.2016.2532875  
  Explains metamorphic relations as an alternative when a concrete expected output is difficult to specify.

### Applicability note

NASA guidance is specific to its engineering context. ISO/IEC/IEEE 29119 is an active international standard, but the full text was not inspected here. NIST SP 800-115 focuses on information-security testing. The research papers inform Oracle design but are not normative NCVES requirements.
