# NCVES PH-00 Research Batch 16 — SYS-309

**Document ID:** NCVES-PH00-RESEARCH-B16-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group16-sys309-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-309 (the final remaining PH-00 candidate requirement)

## 1. Executive conclusion

SYS-309 requires critical user workflows to be evaluated for usability, accessibility, error prevention, understandable uncertainty, recovery from mistakes and clear separation between automated findings and human decisions. Applicable accessibility targets must be selected and tested for the intended platforms and users.

The requirement is broader than visual accessibility or a generic “easy to use” claim. Usability is measured in a specified context of use: specified users, goals/tasks, resources and environment. ISO 9241-11 defines usability through effectiveness, efficiency and satisfaction. ISO 9241-210 requires human-centred design activities across the interactive system lifecycle. These principles mean the system must be evaluated with real task scenarios and representative users, not only inspected by developers.

Accessibility targets must be selected by platform, user group, deployment context and applicable legal/contractual requirements. WCAG 2.2 is a W3C Recommendation for web content, including web applications and mobile web. WCAG2ICT provides informative guidance for applying WCAG 2.x to non-web software and documents, but it is not itself a normative standard and does not cover every accessibility need of native software. A native/mobile implementation therefore needs platform accessibility APIs and applicable platform or jurisdictional standards in addition to a carefully scoped WCAG target where appropriate.

The six evaluation dimensions need distinct observable criteria:

1. Usability: task success, error rate, completion time, assistance required and user-reported satisfaction in the intended context.
2. Accessibility: selected standard/version/level and platform-specific accessibility behavior, evaluated with automated tools, manual expert review and assistive technology.
3. Error prevention: prevent foreseeable mistakes, make consequential actions clear, and avoid silent state changes or data loss.
4. Understandable uncertainty: users can distinguish PASS, FAIL, BLOCKED, NOT EXECUTED, INDETERMINATE and UNVERIFIED, and understand what evidence and limitations those states represent.
5. Recovery: users can recover from mistakes or failed operations through undo, retry, restore or an explicit escalation path, with limits clearly disclosed.
6. Human/automation separation: automated findings, human review and owner decisions must be visibly and semantically distinct, with actor, role, time, rationale and scope recorded for human decisions.

A technically correct result can still cause harm if users misunderstand its status, uncertainty or authority. The evaluation must therefore measure comprehension, not merely ask users whether the interface “looks clear.”

**Preliminary verdict: CONDITIONAL.**

SYS-309 is the final remaining PH-00 candidate requirement in the pinned register. PH-00 candidate research now covers the full set of 38 mapped requirements, but the phase is not accepted or audited. The register still marks SYS-309 as PROPOSED / DRAFT_INPUT_ONLY / INCOMPLETE_DRAFT. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §40 Human factors and legal applicability.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, row SYS-309.
- PH-00 scope reconciliation branch: `research/ncves-ph00-scope-reconciliation-20261224`.
- PH-00 candidate mapping: SYS-309 maps to PH-00, PH-10 and PH-14, with candidate work items WI-002, WI-001 and WI-006 respectively.

### 2.2 Exact requirement

**NCVES-SYS-309 — Human factors and accessibility validation.** Critical user workflows MUST be evaluated for usability, accessibility, error prevention, understandable uncertainty, recovery from mistakes and clear separation between automated findings and human decisions. Applicable accessibility targets MUST be selected and tested for the intended platforms and users.

### 2.3 Research questions

- RQ-01: How should usability be measured in the actual context of use?
- RQ-02: How should accessibility targets be selected for web, mobile/native and other intended platforms?
- RQ-03: Which methods are needed beyond automated accessibility scans?
- RQ-04: How can error prevention and recovery be evaluated?
- RQ-05: How can user comprehension of uncertainty and status be tested?
- RQ-06: How should automated findings, human review and owner decisions be distinguished?
- RQ-07: What evidence is needed to validate critical workflows with representative users?

### 2.4 Research method and sources

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-00, PH-10 and PH-14 work-item mappings;
- ISO 9241-11:2018 usability definitions and concepts;
- ISO 9241-210:2019 human-centred design;
- W3C WCAG 2.2 Recommendation and WAI evaluation guidance;
- W3C WCAG2ICT guidance for non-web software;
- NIST AI RMF 1.0 human-AI interaction, transparency and explainability.

ISO full normative text was not inspected; the official public abstract and preview material were used. WCAG2ICT is informative guidance, not a normative standard. WCAG is not a complete substitute for native platform accessibility standards or jurisdiction-specific obligations.

### 2.5 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/domain review.
- UNKNOWN: not established by the available source material.

No usability study, representative-user test, accessibility audit, assistive-technology test, uncertainty-comprehension test or implementation was performed in this research batch.

## 3. Human-factors and accessibility evaluation model

### 3.1 Define intended users and context of use

For each critical workflow, define:
- user roles and responsibilities;
- user goals and tasks;
- relevant experience and knowledge assumptions;
- operating environment, devices and input methods;
- accessibility needs and assistive technologies;
- task frequency and consequence of error;
- dependencies, time pressure and degraded conditions.

Usability cannot be meaningfully evaluated without specifying users, goals and context. A successful developer walkthrough is not evidence that a representative user can complete the workflow safely.

### 3.2 Usability measures

Select measurable criteria for:
- effectiveness: task completion and accuracy;
- efficiency: time, steps, assistance and resource use;
- satisfaction: structured user feedback in context;
- learnability: ability to complete tasks after defined instruction/practice;
- error consequences: frequency, severity, detectability and recoverability.

Avoid relying on a single satisfaction score. A workflow can feel simple while causing users to make serious mistakes, or be efficient for expert users but inaccessible to novices.

### 3.3 Accessibility target selection

Select and document:
- platform type: web, mobile web, native mobile, desktop or other ICT;
- standard and version;
- conformance level or selected criteria;
- applicable laws/contracts and target markets;
- intended users and assistive technology;
- criteria not applicable and the rationale;
- manual, automated and assistive-technology test methods.

For web UI, WCAG 2.2 is a current W3C Recommendation with testable success criteria organized around perceivable, operable, understandable and robust content. For non-web/native software, WCAG2ICT helps interpret WCAG criteria but is informative and incomplete; platform accessibility APIs and applicable native/ICT standards must also be considered.

Do not claim universal accessibility from passing an automated scanner or from a single WCAG conformance label.

### 3.4 Evaluation methods

Use a combination appropriate to the workflow:
- representative-user task testing;
- accessibility expert inspection;
- automated accessibility checks;
- manual keyboard/touch navigation review;
- assistive-technology interoperability tests;
- usability heuristic review;
- error and recovery scenario testing;
- comprehension testing for uncertainty/status;
- post-task interviews or structured questionnaires.

Automated tools can detect some issues but cannot establish full usability or accessibility. Human evaluation must include relevant expertise and, where practicable, people who use assistive technologies or have relevant accessibility needs.

### 3.5 Error prevention and recovery

For each critical workflow, identify foreseeable user errors and consequences. Evaluate whether the system:
- makes state and consequences visible before consequential actions;
- prevents invalid transitions and unsafe defaults;
- validates inputs with actionable explanations;
- preserves work when an operation fails;
- provides undo/restore/retry where appropriate;
- makes irreversible actions explicit;
- prevents silent data loss or ambiguous completion;
- offers a clear escalation path when recovery is not possible.

A confirmation dialog alone does not establish error prevention if the user cannot understand what is being confirmed.

### 3.6 Understandable uncertainty

Users must understand the difference between:
- PASS: required check executed and supported by valid expected-result authority;
- FAIL: check executed and evidence contradicts the criterion;
- BLOCKED: execution could not proceed due to a prerequisite or authority gap;
- NOT EXECUTED: no run occurred;
- INDETERMINATE: evidence exists but does not support a definitive conclusion;
- UNVERIFIED: claim or result has not received the required verification.

The interface should expose what was checked, what was not checked, the source of the result, known limitations and the next responsible actor. Confidence values must not be presented as certainty or as a substitute for an evidence-based verdict.

### 3.7 Automated findings versus human decisions

Clearly distinguish:
- automated observation or suggestion;
- automated rule/check result;
- human review finding;
- independent review verdict;
- authorized owner decision.

A model-generated suggestion must not appear as an owner approval. Human decisions should identify actor, role/authority, time, target revision, scope and rationale. Automated findings should identify tool/model version, inputs, evidence and limitations. The user must be able to tell which actor made which decision.

### 3.8 Critical workflow validation

Select critical workflows using consequence of error, importance to system objectives, frequency, dependency and privilege. Derive scenarios from the reviewed ConOps and stakeholder-needs model. Include normal, alternate, degraded and recovery paths.

Candidate NCVES workflow classes include:
- research intake and source classification;
- evidence inspection and provenance review;
- Oracle/test status interpretation;
- requirement and baseline review;
- risk/defect status handling;
- owner approval and rejection;
- export, retention and deletion;
- incident or recovery workflows.

These are candidate workflow classes, not an approved criticality list.

## 4. Requirement-level findings

### SYS-309 — Human factors and accessibility validation

**Declaration:** Critical user workflows must be evaluated for usability, accessibility, error prevention, understandable uncertainty, recovery from mistakes and clear separation between automated findings and human decisions. Applicable accessibility targets must be selected and tested for intended platforms and users.

**Evidence:**
- ISO 9241-11:2018 defines usability in terms of effectiveness, efficiency and satisfaction for specified users, goals and context of use.
- ISO 9241-210:2019 covers human-centred design principles and activities throughout the lifecycle of interactive systems.
- WCAG 2.2 provides testable success criteria under perceivable, operable, understandable and robust principles; W3C recommends combining tools and human evaluation.
- W3C WCAG2ICT provides informative guidance for applying WCAG 2.x to non-web software and documents, with explicit limitations.
- NIST AI RMF 1.0 discusses human-AI roles/responsibilities, transparency, explainability and interpretability.

**Analysis:** The requirement correctly combines human factors with AI-result interpretation and decision authority. It is not enough to pass automated accessibility checks. The workflow must be tested with intended users in context, including users with accessibility needs where practicable. The system must make the provenance and authority of findings visible so users do not mistake automated output for human approval.

**Failure modes:**
- interface tested only by developers;
- no specified user/task/context;
- accessibility target chosen without platform or jurisdiction analysis;
- automated scanner treated as complete accessibility proof;
- uncertainty labels are visually similar or semantically ambiguous;
- users mistake NOT EXECUTED or BLOCKED for PASS;
- AI suggestion appears as human/owner approval;
- error recovery silently discards user work;
- critical workflow tested only on happy path.

**Proposal:** Create a human-factors validation plan per critical workflow. Define user profiles, context, task success measures, accessibility target, error/recovery scenarios, uncertainty-comprehension questions, human/automation authority cues and evidence records.

**Preliminary verdict:** CONDITIONAL. The requirement is well-scoped at the outcome level, but critical workflow selection, user sampling, accessibility target selection, measurable acceptance criteria and comprehension thresholds remain undefined.

**Proposed verification:**
1. Define critical workflows from ConOps and risk.
2. Select intended user groups, including accessibility needs.
3. Select platform-appropriate accessibility targets and criteria.
4. Run automated and manual accessibility checks plus assistive-technology tests.
5. Have representative users complete normal and degraded scenarios.
6. Measure task success, errors, assistance, time and user comprehension.
7. Test whether users distinguish automated findings, human review and owner decisions.
8. Verify recovery from mistakes and failed operations.
9. Record issues, severity, corrective actions and retest evidence.

## 5. Cross-requirement risks and interactions

1. **SYS-309 / SYS-289:** Human-factors validation must use stakeholder needs and ConOps scenarios, not invented developer-only workflows.
2. **SYS-309 / SYS-134:** Representative-user validation should include intended roles and accessibility needs.
3. **SYS-309 / SYS-135:** End-to-end acceptance must include user comprehension and recovery, not only technical completion.
4. **SYS-309 / SYS-122:** Automated finding, human review, semantic verdict and owner acceptance must remain distinct in records and interface.
5. **SYS-309 / SYS-123:** Users must understand that a test without expected-result authority has no definitive correctness verdict.
6. **SYS-309 / SYS-126:** Missing/stale/unexecuted Oracle states must be understandable and never visually resemble PASS.
7. **SYS-309 / SYS-157:** Authentication and session workflows must be accessible while maintaining appropriate security.
8. **SYS-309 / SYS-151:** Risk acceptance and owner approval interfaces must clearly identify decision authority, target baseline and rationale.
9. **SYS-309 / SYS-168:** Deletion workflows must explain which copies were deleted and what limitations remain.
10. **SYS-309 / SYS-159:** Untrusted content warnings and tool-authority boundaries must be understandable without implying that content itself has authority.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Context-of-use definition | SYS-309 | User roles, goals, tasks and environment defined | Workflow tested without intended user/context |
| Usability measures | SYS-309 | Task success, errors, time, assistance and satisfaction recorded | “Easy to use” accepted without measurable criteria |
| Accessibility target | SYS-309 | Platform/version/level and criteria selected | WCAG label applied to native app without applicability analysis |
| Accessibility evaluation | SYS-309 | Automated, manual and assistive-technology evaluation | Scanner-only pass reported as full conformance |
| Error prevention | SYS-309 | Consequences visible and invalid actions prevented | Silent destructive state change |
| Recovery | SYS-309 | Failed operation can be safely recovered or limitation disclosed | User work lost without warning/recovery |
| Uncertainty comprehension | SYS-309 | Users correctly distinguish PASS/FAIL/BLOCKED/NOT EXECUTED/INDETERMINATE/UNVERIFIED | Users interpret BLOCKED or NOT EXECUTED as PASS |
| Human/automation separation | SYS-309 | Automated finding and owner decision have distinct labels/actors | AI suggestion displayed as owner approval |
| Representative-user workflow | SYS-309 | Target users complete critical scenario | Developer-only walkthrough treated as validation |
| Corrective action and retest | SYS-309 | Usability/accessibility defect fixed and retested | Issue closed without evidence of improvement |

A complete acceptance plan must define user profiles, sample rationale, task scripts, accessibility target, platform/device matrix, test environment, thresholds, consent/privacy controls and evidence-retention rules before execution.

## 7. Research limitations and unresolved decisions

- No owner-approved list of critical user workflows was found.
- No target-user/stakeholder profile or sampling plan was approved.
- No usability measures or acceptance thresholds were frozen.
- No platform-specific accessibility target, conformance level or jurisdictional applicability matrix was approved.
- No accessibility exception/non-applicability process was frozen.
- No assistive-technology/device test matrix was approved.
- No error severity/recovery taxonomy was frozen.
- No uncertainty-comprehension rubric or minimum pass threshold was approved.
- No UI authority-cue standard for automated findings versus human/owner decisions was approved.
- ISO 9241 full normative texts were not inspected; public abstracts/previews were used.
- WCAG2ICT is informative and does not cover every accessibility need of native software.
- No usability study, representative-user test, accessibility audit, assistive-technology test, uncertainty-comprehension test or implementation was performed.

## 8. Decision record

**Decision:** Is SYS-309 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register row SYS-309; PH-00/PH-10/PH-14 mappings; ISO 9241-11:2018; ISO 9241-210:2019; W3C WCAG 2.2; W3C WCAG2ICT; NIST AI RMF 1.0.

**Assumptions:** NCVES includes interactive workflows where users interpret research evidence, uncertainty, system status and human decisions. This follows the contract's intended platform scope but does not assert that a particular UI is implemented.

**Material risks:** user misunderstanding of uncertainty; inaccessible critical actions; error-prone approvals; unrecoverable mistakes; automated findings mistaken for owner decisions; accessibility target mismatched to native/web platform; developer-only validation.

**Counterevidence considered:** WCAG 2.2 is a strong web accessibility target but is not sufficient by itself for every native/mobile platform. WCAG2ICT helps interpret WCAG for non-web software but is informative and incomplete. Automated checks are valuable but cannot replace manual and representative-user evaluation. Human testing without representative users or measurable tasks is also insufficient.

**Alternative:** Use a layered validation program: context-of-use and ConOps scenarios; platform-specific accessibility targets; automated/manual/assistive-technology checks; representative-user task testing; uncertainty comprehension; error/recovery tests; explicit human/automation authority cues.

**Conditions to change verdict:** Owner-approved critical workflow list; representative user profiles and test plan; platform-specific accessibility targets; measurable usability/error/recovery criteria; uncertainty comprehension rubric; human/automation authority design; accessibility and usability retest evidence.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary standards and institutional guidance

- **S-01 — ISO 9241-11:2018, Usability: Definitions and Concepts.** https://www.iso.org/standard/63500.html  
  Defines usability for specified users, goals and context of use through effectiveness, efficiency and satisfaction.
- **S-02 — ISO 9241-210:2019, Human-Centred Design for Interactive Systems.** https://www.iso.org/standard/9241-210  
  Provides human-centred design principles and activities across the lifecycle of interactive systems.
- **S-03 — W3C Web Content Accessibility Guidelines (WCAG) 2.2.** https://www.w3.org/TR/WCAG22/  
  W3C Recommendation with testable success criteria organized under perceivable, operable, understandable and robust principles.
- **S-04 — W3C WAI, Introduction to Understanding WCAG 2.2.** https://www.w3.org/WAI/WCAG22/Understanding/intro.html  
  Explains that criteria may require automated and manual evaluation and recommends usability testing with people who understand disability/assistive-technology use.
- **S-05 — W3C WCAG2ICT Overview and current guidance.** https://www.w3.org/WAI/standards-guidelines/wcag/non-web-ict/  
  Informative guidance on applying WCAG 2.x to non-web documents and software, including native/mobile apps; not a normative standard and not complete for all non-web accessibility needs.
- **S-06 — NIST AI Risk Management Framework 1.0, Appendix C and trustworthy AI characteristics.** https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf  
  Discusses human-AI roles/responsibilities, transparency, explainability and interpretability.

### Applicability note

ISO 9241 full text is not freely available; only official public abstract/preview material was inspected. WCAG 2.2 applies directly to web content; WCAG2ICT is informative guidance for non-web software and documents. The accessibility target for NCVES must be selected against actual platforms, users and legal obligations.
