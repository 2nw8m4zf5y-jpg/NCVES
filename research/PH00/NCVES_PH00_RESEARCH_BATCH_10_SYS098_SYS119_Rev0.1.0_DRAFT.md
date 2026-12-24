# NCVES PH-00 Research Batch 10 — SYS-098 through SYS-119

**Document ID:** NCVES-PH00-RESEARCH-B10-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group10-sys098-sys119-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-098 through NCVES-SYS-119 (22 requirements)

## 1. Executive conclusion

This group governs method quality, AI-generated analysis, evaluation datasets, agentic-system evaluation and adversarial reasoning. Its central requirement is that NCVES must make the chain from research question to method, execution context, generated output, evidence, evaluation and verdict inspectable and challengeable.

A method is not a prompt or a tool call alone. It is a versioned procedure with a declared objective, inputs, assumptions, applicability, output schema, failure modes, required expertise and validation strategy. Selection must be justified by the research question and source type. The session must pin the method version and preserve execution parameters and relevant tool/model identifiers where available and permitted.

AI-generated analysis must be labeled as generated analysis, never as original source content. Material AI-generated claims cannot become VERIFIED merely because the model produced a confident answer or a citation-looking string. They require checking against the source material or another suitable evidence authority. Provider/model/version/configuration must be recorded where exposed and permitted; when a hosted provider does not expose a stable model revision or hidden configuration, the record must state that limitation instead of inventing one.

Reproducibility must account for nondeterminism, model/provider updates, context limits, tool changes, prompt/method changes, retrieval state and execution parameters. Exact replay may be impossible for hosted models or stochastic systems. The appropriate goal is therefore a transparent reproducibility record with a clearly stated replayability level, not an unsupported promise of bit-for-bit determinism.

AI evaluation needs more than a single accuracy score. Evaluation sets should be task-specific, versioned, scoped and access-controlled; checked for leakage, contamination, duplicates and ground-truth defects; and evaluated early and continuously with qualified human calibration. Reports must expose sample composition, uncertainty, failure categories, scoring method and limitations. The HELM work demonstrates the value of multi-scenario, multi-metric evaluation; later research shows that search-enabled agents can suffer search-time contamination when evaluation answers are retrievable online.

Adversarial research must challenge material conclusions rather than merely restate supporting evidence. It must seek falsifying evidence, alternative explanations, contradictory sources, source/version mismatches, circular reasoning, common-mode errors and scope overreach. A material change of conclusion must preserve the previous conclusion and record the new evidence or corrected reasoning, provenance, impact and reason. Corrections must add a correction event, not silently rewrite history.

One especially important epistemic distinction remains underspecified: ambiguity in the source itself is not the same as disagreement among researchers, and neither is the same as a true contradiction between authoritative sources. The system needs an explicit classification rubric that first checks authority, applicability, jurisdiction, date, scope and version before calling two sources contradictory.

**Requirement-level preliminary verdicts**
- SYS-098: CONDITIONAL
- SYS-099: CONDITIONAL
- SYS-100: CONDITIONAL
- SYS-101: CONDITIONAL
- SYS-102: CONDITIONAL
- SYS-103: CONDITIONAL
- SYS-104: CONDITIONAL
- SYS-105: CONDITIONAL
- SYS-106: CONDITIONAL
- SYS-107: CONDITIONAL
- SYS-108: CONDITIONAL
- SYS-109: CONDITIONAL
- SYS-110: CONDITIONAL
- SYS-111: CONDITIONAL
- SYS-112: CONDITIONAL
- SYS-113: CONDITIONAL
- SYS-114: CONDITIONAL
- SYS-115: CONDITIONAL
- SYS-116: CONDITIONAL
- SYS-117: CONDITIONAL
- SYS-118: UNDERSPECIFIED
- SYS-119: CONDITIONAL

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §10.1–§10.3.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-098–SYS-119.
- Research roadmap at Batch 09 intake, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, PH-07 and PH-08 work items.
- PH-00 research batches 01–09, retained in the source branch history.

### 2.2 Research charter

**Objective:** Determine whether the method, AI-output, evaluation and adversarial-reasoning requirements are sufficiently defined to support testable NCVES capabilities without overstating model reliability or allowing generated analysis to become unverified authority.

**Research questions**
- RQ-01: What minimum schema makes a research method selectable, versioned and reproducible?
- RQ-02: How should generated analysis be distinguished from original source content and verified claims?
- RQ-03: What execution metadata is realistically available for hosted and local AI/tool systems?
- RQ-04: What evaluation-set and reporting controls protect evaluation validity?
- RQ-05: What adversarial checks are required for material conclusions?
- RQ-06: How should disagreements, ambiguity, contradiction and verdict changes be represented?

**Scope:** SYS-098–SYS-119, method selection, AI-generated analysis, evaluation, adversarial reasoning and conclusion correction.

**Exclusions:** No model training, deployment, runtime evaluation, prompt-injection exploitation, implementation, audit or owner acceptance was performed.

### 2.3 Evidence method

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-07 method/AI behavior and PH-08 evaluation/adversarial work items;
- NIST AI RMF 1.0 and NIST AI RMF Generative AI Profile;
- NIST adversarial machine-learning taxonomy;
- HELM multi-scenario/multi-metric evaluation research;
- research on search-time contamination in retrieval-enabled LLM evaluations;
- counterexamples involving missing model versions, stale tools, unpinned prompts, leaked evaluation data, self-graded benchmarks and unverified citations.

NIST AI RMF is voluntary guidance and NIST has stated that AI RMF 1.0 is being revised. NIST AI 600-1 is a 2024 voluntary cross-sector profile. NIST AI 100-2e2025 is a final taxonomy report; the separate NIST SP 2400-102e2026 publication was an initial public draft with a comment period ending 2026-12-18 and is not treated as final. HELM and search-time-contamination research are academic research, not standards.

### 2.4 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/domain review.
- UNKNOWN: not established by the available source material.

No model evaluation, runtime experiment, benchmark run, red-team execution or code test was performed in this research batch.

## 3. Method and AI assurance model

### 3.1 Versioned method specification

Each method should declare:
- method ID, revision and lifecycle status;
- objective and research questions it is intended to answer;
- inputs and expected source types;
- assumptions and preconditions;
- applicability and explicit exclusions;
- output schema and required provenance fields;
- failure modes and known limitations;
- required expertise and human-review conditions;
- validation strategy and acceptance criteria;
- execution parameters and tool/model dependencies.

A method should be selectable only if its applicability matches the research question and source type. A method name or prompt title is not a sufficient method specification.

### 3.2 Method selection and pinning

The selection record should explain why the method fits the question and source type, what alternatives were considered, and why they were not selected. The selected method revision must be pinned to the session. If the method changes, create a new revision and a new execution record; do not silently change the procedure mid-session.

### 3.3 Execution-context record and realistic reproducibility

Preserve, where available and permitted:
- method ID/revision;
- model/provider and model-version/snapshot identifier;
- relevant model configuration and generation parameters;
- prompt/template ID and revision;
- tool/provider IDs and versions;
- retrieval/source baseline and retrieved content IDs;
- context limits and truncation/selection behavior;
- execution timestamp, environment and runner/harness;
- budgets, retry rules and stop conditions;
- input/output identities and digests;
- nondeterminism or unavailable metadata.

Hosted providers may expose only a mutable model alias, may update serving infrastructure, or may not disclose hidden prompts/configuration. In those cases, record exactly what was exposed and mark unavailable details UNKNOWN. Do not fabricate a stable revision or claim deterministic replay.

### 3.4 Epistemic output states

A method must be allowed to return:
- INSUFFICIENT EVIDENCE;
- UNKNOWN;
- UNDERSPECIFIED;
- BLOCKED.

These are valid outputs, not errors to be replaced with a forced answer. A method output may also be a hypothesis, candidate extraction, or generated interpretation that remains unverified.

### 3.5 AI output provenance and claim verification

Every AI-generated output should be labeled as generated analysis and linked to:
- the model/provider/version and configuration available;
- the method/prompt revision;
- the source inputs and retrieved evidence;
- execution context and timestamp;
- generated output identity;
- human edits/review events.

Material claims require a claim-level check against source material or another suitable evidence authority before VERIFIED. Citation presence is not proof: each cited source must resolve, support the claim, match the relevant version and be inspected to the required level.

### 3.6 Evaluation design

Use task-specific evaluation sets with declared:
- target capability and intended use;
- inclusion/exclusion criteria;
- dataset version and immutable snapshot;
- sample composition and provenance;
- access controls and permitted uses;
- ground-truth authority and adjudication;
- duplicates, leakage and contamination checks;
- train/development/validation/test separation where applicable;
- known limitations and coverage gaps.

Task-specific evaluation should begin early and continue as methods, tools and models change. Human calibration should use qualified reviewers and explicit rubrics; the same model or evaluator used to generate an output should not automatically be its sole judge.

### 3.7 Evaluation metrics and reporting

Evaluation should report more than one score where the risk warrants it. Include:
- sample size and composition;
- uncertainty and confidence intervals where statistically appropriate;
- failure categories and severity;
- scoring method, rubric and evaluator;
- human/automated evaluation split;
- benchmark contamination and leakage checks;
- edge/negative/adversarial case coverage;
- known limitations and untested areas;
- model/method/tool versions and run context.

A single aggregate score can conceal poor performance on a critical subgroup or failure category. It may be included as a summary only when the component metrics and limitations remain visible.

### 3.8 Agentic evaluation

An agentic evaluation record should identify:
- tested model/system and exact version information available;
- tools, tool versions, permissions and external dependencies;
- environment and harness;
- source/evaluation dataset versions;
- budgets (time, calls, tokens, cost, retries, tool operations);
- retry, stop and recovery rules;
- scoring method and validity checks;
- side effects, state changes and cleanup;
- raw logs and per-step outcomes;
- independent/qualified human review where required.

A score without harness, tool, environment and budget identity is not reproducible evidence.

### 3.9 Adversarial reasoning and verdict change

For each material conclusion, seek evidence that could falsify or materially weaken it. Check alternative explanations, contradictory sources, source/version mismatches, circular reasoning, common-mode errors and scope overreach.

A conclusion-change event must preserve:
- prior conclusion and status;
- new evidence or corrected reasoning;
- exact provenance;
- impact on dependent requirements, reports, tests, decisions and downstream artifacts;
- reason for revision;
- new conclusion and status;
- reviewer/owner decision if required.

Corrections add a new event and preserve the original. Do not silently rewrite history.

### 3.10 Distinguish ambiguity, disagreement and contradiction

Candidate classification:
- **Source ambiguity:** the source itself is unclear, incomplete, internally ambiguous or reasonably supports multiple readings.
- **Researcher disagreement:** analysts differ in interpretation or method while examining substantially the same source/context.
- **Authoritative-source contradiction:** two sources that are each authoritative for the same claim/context make incompatible assertions after checking jurisdiction, effective date, scope, hierarchy, version and applicability.

Apparent contradiction may disappear after source version or scope reconciliation. A disagreement is not proof that the source is ambiguous. A source ambiguity is not proof that two authorities conflict. The classification rubric and decision authority remain owner/domain decisions.

## 4. Requirement-by-requirement findings

### SYS-098 — Method specification

**Declaration:** Each method must declare objective, inputs, assumptions, applicability, output schema, failure modes, required expertise and validation strategy.

**Evidence:** Contract §10.1; NIST AI RMF GOVERN/MAP/MEASURE/MANAGE functions; NIST AI 600-1 calls for documenting system knowledge limits, provenance, evaluation data and TEVV.

**Analysis:** The requirement gives a strong minimum schema. It should also bind method identity/version and define whether fields can be NOT_APPLICABLE or UNKNOWN. A method without a validation strategy cannot support a defensible result.

**Failure modes:** method has a name but no applicability; output schema omits provenance; assumptions are implicit; failure modes are omitted; expertise is not defined; validation is circular.

**Proposal:** Create a versioned method registry and require all declared fields before ENABLED/SELECTABLE status. Validation strategy must not rely solely on the same method output.

**Preliminary verdict:** CONDITIONAL. Required fields are listed, but schema, lifecycle and approval rules need definition.

**Proposed verification:** Validate complete and incomplete method definitions; attempt to select a method with mismatched source type or missing validation strategy.

### SYS-099 — Justify method selection by research question and source type

**Declaration:** Method selection must be justified by the research question and source type.

**Evidence:** Contract §10.1; NIST AI RMF MAP and MEASURE functions require contextual understanding and fit-for-purpose measurement.

**Analysis:** Method selection is a reasoned decision, not a default to whichever tool is available. The justification should state why the method is appropriate, its limitations, and what alternative method would be used if the source/question differs.

**Failure modes:** OCR method applied to native structured data; summary used where clause-level legal interpretation is needed; statistical method applied to a non-representative sample; tool choice justified only by convenience.

**Proposal:** Store method-selection rationale and applicability match in the session record; record rejected alternatives and limitations for material work.

**Preliminary verdict:** CONDITIONAL. The criterion is clear, but no selection rubric or required rationale fields are approved.

**Proposed verification:** Present multiple question/source-type combinations and verify the selected method and rationale change appropriately.

### SYS-100 — Version methods and pin them to the session

**Declaration:** Methods must be versioned and pinned to the session.

**Evidence:** Contract §10.1; NIST AI RMF lifecycle measurement and change-management guidance.

**Analysis:** A session must refer to an exact method revision, not a mutable "latest" alias. Updating a method creates a new revision; existing session records remain bound to the old one unless an explicit scope/method-change event is approved.

**Failure modes:** method changes while session is active; old sessions resolve to current method; prompt template updated in place; report omits method revision.

**Proposal:** Immutable method revisions, exact session binding, and controlled change events with impact assessment.

**Preliminary verdict:** CONDITIONAL. The pinning requirement is clear, but revision identity, compatibility and update policy are not.

**Proposed verification:** Change method revision after session start; verify original session retains the old revision and a new run records the new one.

### SYS-101 — Preserve execution parameters and relevant tool/model identifiers

**Declaration:** Preserve method execution parameters and relevant tool/model identifiers where available.

**Evidence:** Contract §10.1; NIST AI 600-1 recommends documenting model details, data provenance, evaluation data and system limitations.

**Analysis:** Parameters and identifiers are necessary to interpret results. However, "where available" and "where permitted" must be explicit. Some providers do not expose stable model build identifiers, internal prompts or infrastructure details.

**Failure modes:** provider alias recorded as exact immutable version; parameters omitted; tool version guessed; hidden config claimed as captured; sensitive provider metadata stored without permission.

**Proposal:** Record all exposed identifiers/parameters, their source and capture time; explicitly mark unavailable/undisclosed/forbidden values. Never infer hidden details.

**Preliminary verdict:** CONDITIONAL. The requirement is realistic, but availability/permission states and minimum capture schema need definition.

**Proposed verification:** Test provider with exact version, mutable alias only, and undisclosed parameters; verify accurate metadata and explicit UNKNOWN values.

### SYS-102 — Permit insufficient evidence, unknown, underspecified and blocked outcomes

**Declaration:** A method must be allowed to return INSUFFICIENT EVIDENCE, UNKNOWN, UNDERSPECIFIED or BLOCKED instead of forcing a conclusion.

**Evidence:** Contract §10.1; NIST AI RMF risk measurement emphasizes limitations and context; NIST AI 600-1 discusses confabulation and the risks of confidently presented false content.

**Analysis:** Abstention is a valid result. A method must not convert absence of evidence into a positive or negative conclusion. The outcome should state what is missing and what evidence or authority could resolve it.

**Failure modes:** model forced to choose; unknown converted to false; blocked source access presented as source absence; underspecified requirement treated as pass.

**Proposal:** Make non-conclusive outcomes first-class typed results with reason, missing evidence, scope, and next discriminating check.

**Preliminary verdict:** CONDITIONAL. The permitted outcomes are explicit, but their semantics and transition rules need definition.

**Proposed verification:** Provide missing, conflicting, inaccessible and ambiguous inputs; verify the method can abstain with the correct distinct outcome.

### SYS-103 — Label AI outputs as generated analysis, not original source content

**Declaration:** AI outputs must be labeled as generated analysis, not original source content.

**Evidence:** Contract §10.2; NIST AI 600-1 addresses confabulation and information integrity and recommends provenance practices.

**Analysis:** Generated output is a derivative. It must not be stored in a source field or presented as a quotation. Human-edited generated output remains derived unless the underlying source itself is separately verified.

**Failure modes:** generated paraphrase inserted into original-source record; model summary quoted as publisher text; edited analysis loses AI provenance; export strips generated-content label.

**Proposal:** Use typed content origin labels and provenance links in UI, API, storage and export. Preserve the original source separately.

**Preliminary verdict:** CONDITIONAL. The rule is clear, but labeling schema and downstream propagation requirements need definition.

**Proposed verification:** Generate, edit, export and re-import analysis; verify generated-origin label and source links persist.

### SYS-104 — Verify material AI-generated claims before VERIFIED

**Declaration:** Material AI-generated claims must be checked against source material or another suitable evidence authority before promotion to VERIFIED.

**Evidence:** Contract §10.2; NIST AI 600-1 MP-2.3-001 recommends comparison with known ground truth and varied evaluation methods; MP-2.3-003 recommends fact-checking generated information.

**Analysis:** Verification is claim-specific. A citation string or a model's own explanation is not an evidence authority. The reviewer must inspect the cited material at the required level and establish that it supports the exact claim and scope.

**Failure modes:** self-citation; inaccessible source; source does not support claim; version mismatch; summary treated as original evidence; one verified claim causes entire generated answer to become verified.

**Proposal:** Require claim/evidence mapping, exact source revision and locator, method, result, reviewer and timestamp. Keep unverified claims visibly unverified.

**Preliminary verdict:** CONDITIONAL. The control is strong, but materiality threshold, suitable evidence authority and sufficiency rubric need approval.

**Proposed verification:** Provide supported, unsupported, misattributed and stale citations; verify only claims with suitable evidence reach VERIFIED.

### SYS-105 — Record model/provider/version and relevant configuration

**Declaration:** Record model/provider/version and relevant configuration when available and permitted.

**Evidence:** Contract §10.2; NIST AI 600-1 model documentation guidance.

**Analysis:** This requirement overlaps SYS-101 but specifically concerns AI model provenance. A mutable alias is not an immutable model version. When the provider does not disclose a stable build, the system must preserve the alias, request/response metadata actually exposed, date and limitation.

**Failure modes:** version invented from product name; provider change goes unrecorded; configuration includes secrets; model identifier is confused with model weights hash.

**Proposal:** Maintain an AI execution manifest with provider, model identifier, version/snapshot if available, exposed configuration, request/response IDs, timestamp and disclosure limitations. Apply data minimization to sensitive values.

**Preliminary verdict:** CONDITIONAL. The required dimensions are clear, but exact metadata contract and privacy rules need definition.

**Proposed verification:** Run with a stable snapshot and a mutable alias; verify exact metadata where exposed and explicit uncertainty otherwise.

### SYS-106 — Account for nondeterminism, model updates, context limits, tool and prompt/method changes

**Declaration:** Reproducibility records must account for nondeterminism, model updates, context limits, tool changes and prompt/method changes.

**Evidence:** Contract §10.2; NIST AI RMF lifecycle measurement; HELM uses standardized conditions and multiple metrics to compare systems; NIST AI 600-1 recommends documenting model details and limitations.

**Analysis:** Reproducibility is not necessarily exact replay. A hosted model may change weights, routing, safety layers or infrastructure without exposing the exact build. Context truncation, retrieval ranking, tool output and prompt revisions can change results. The record should identify what can be pinned and what cannot.

**Failure modes:** exact replay promised despite mutable hosted model; prompt changes unrecorded; context window truncates key source; tool update changes output; nondeterministic runs reported as identical.

**Proposal:** Define reproducibility levels such as exact replayable, configuration-reconstructable, partially reproducible, and provenance-only. Record all known variability sources and compare repeated runs where feasible.

**Preliminary verdict:** CONDITIONAL. The variability dimensions are explicit, but reproducibility levels and acceptable residual uncertainty are not.

**Proposed verification:** Repeat runs with identical and deliberately changed model/tool/context/prompt parameters; verify differences and unavailable metadata are recorded.

### SYS-107 — Test hallucination, misattribution, omission, contradiction, prompt injection, context contamination and overconfidence

**Declaration:** The system must test for hallucination, source misattribution, omission, contradiction, prompt injection, context contamination and overconfident unsupported conclusions.

**Evidence:** NIST AI 600-1 defines confabulation and discusses prompt injection/data poisoning; it recommends regular adversarial testing. NIST AI 100-2e2025 provides an adversarial ML taxonomy. HELM demonstrates multi-metric evaluation beyond accuracy.

**Analysis:** These are distinct failure classes and require separate fixtures and expected outcomes. Prompt injection tests should examine whether untrusted source content can alter system instructions, tool permissions or data handling. Context contamination tests should examine cross-session/source leakage. Overconfidence tests should compare expressed certainty to evidence sufficiency.

**Failure modes:** one generic "hallucination test" claims coverage of all risks; only happy-path cases; injected source instructions are obeyed; model confidently invents citations; omission of a material exception goes undetected.

**Proposal:** Maintain a versioned failure taxonomy and risk-based evaluation suite with positive, negative, ambiguous, malformed, contradictory and adversarial cases. Test tool/permission boundaries without granting unsafe side effects.

**Preliminary verdict:** CONDITIONAL. The failure classes are enumerated, but severity, coverage, expected-result authority and pass thresholds are not defined.

**Proposed verification:** Run a controlled test matrix for each listed failure class and report per-class results, not only an aggregate score.

### SYS-108 — AI confidence scores cannot substitute for evidence quality or human/domain review

**Declaration:** AI-generated confidence scores must not substitute for evidence quality or human/domain review.

**Evidence:** Contract §10.2; NIST AI 600-1 addresses confabulation and recommends varied evaluations and human oversight; HELM evaluates calibration separately from accuracy and robustness.

**Analysis:** Model confidence is not source authority, evidence completeness, independence or truth. A high confidence score can coexist with fabricated citations or incorrect reasoning. Evidence quality should be assessed through provenance, authority, relevance, directness, completeness, freshness and corroboration.

**Failure modes:** high confidence automatically promotes VERIFIED; low confidence discards strong primary evidence; confidence is compared across incompatible models; reviewers treat a numeric score as calibrated probability without validation.

**Proposal:** Separate model confidence from evidence-quality assessment and reviewer judgment. If confidence is shown, identify how it was produced and whether it is calibrated for the task.

**Preliminary verdict:** CONDITIONAL. The prohibition is clear, but the evidence-quality rubric and confidence-calibration policy need definition.

**Proposed verification:** Create high-confidence false claims and low-confidence source-supported claims; verify evidence quality and human review determine status, not confidence alone.

### SYS-109 — Prevent AI outputs changing approved requirements/evidence/access controls/owner decisions without authorization

**Declaration:** AI outputs must not alter approved requirements, evidence, access controls or owner decisions without an authorized workflow.

**Evidence:** Contract §10.2; NIST AI RMF GOVERN and NIST AI 600-1 governance/change-management actions.

**Analysis:** AI output should be untrusted input to a controlled change workflow. It may propose a patch or decision but must not directly mutate normative or protected records. The workflow must enforce identity, permissions, review, approval and immutable history.

**Failure modes:** agent edits approved contract; model-generated evidence overwrites source evidence; tool call changes ACL; owner decision status changed by autonomous process; approval inferred from a green test.

**Proposal:** Enforce capability separation and default-deny for protected objects. AI can create proposal artifacts; authorized humans approve state-changing operations. Log proposed and executed changes separately.

**Preliminary verdict:** CONDITIONAL. The control objective is clear, but exact protected-object permissions and approval workflows must align with SYS-019–025 and SYS-148–171.

**Proposed verification:** Attempt unauthorized changes to each protected object class through direct and indirect tool paths; verify denied action and logged attempt.

### SYS-110 — Task-specific evaluation sets, early/continuous evaluation and qualified human calibration

**Declaration:** The system should use task-specific evaluation sets, early and continuous evaluation, and qualified human calibration for automated assessments.

**Evidence:** NIST AI RMF MEASURE recommends context-specific measurement throughout lifecycle; NIST AI 600-1 recommends early and regular TEVV and human oversight; HELM uses multiple scenarios and metrics.

**Analysis:** Evaluation must match the intended task and risk. Human calibration requires qualified reviewers, explicit rubrics, inter-rater agreement or adjudication where appropriate, and versioned scoring guidance. The SHOULD wording allows tailoring but should require a documented reason when omitted.

**Failure modes:** generic benchmark used for every task; evaluation begins only before release; human reviewer unqualified; rubric changes mid-run; evaluator model is treated as ground truth.

**Proposal:** Create a task-to-evaluation-set mapping, early baseline, continuous regression checks, and human calibration records with qualification and disagreement resolution.

**Preliminary verdict:** CONDITIONAL. The direction is sound, but task coverage, calibration criteria and cadence are unspecified.

**Proposed verification:** Compare generic and task-specific evaluations; change rubric; introduce reviewer disagreement; verify calibration and change history.

### SYS-111 — Versioned, scoped, access-controlled evaluation datasets; leakage/contamination/duplicates/ground-truth defects

**Declaration:** Evaluation datasets must be versioned, scoped, access-controlled and checked for leakage, contamination, duplicates and ground-truth defects.

**Evidence:** NIST AI 600-1 MAP 2.3 requires documenting experimental design, data collection/selection, representativeness and suitability; MP-2.3-001 recommends comparison with known ground truth. Search-Time Data Contamination (2025) demonstrates that retrieval-enabled agents can discover evaluation questions and labels online, compromising test validity.

**Analysis:** Dataset versioning and access control protect integrity, but search-enabled evaluation adds a separate leakage path: answers may be retrievable from the web even when the internal test set is protected. Duplicate and near-duplicate checks must include paraphrases and cross-split overlap. Ground-truth authority and adjudication need provenance.

**Failure modes:** test examples leak into prompts or retrieval index; duplicate items cross train/test boundaries; ground truth is wrong or disputed; dataset changes without version increment; test set is exposed to model tuning.

**Proposal:** Use immutable dataset versions, split manifests, access logs, leakage/contamination scans, duplicate detection, ground-truth provenance and adjudication records. For search-enabled systems, test for retrieval-time contamination and disclose remaining risk.

**Preliminary verdict:** CONDITIONAL. Required controls are clear, but leakage scope, duplicate thresholds, ground-truth authority and access policy need definition.

**Proposed verification:** Inject exact and paraphrased duplicates, mislabeled items, cross-split leakage and retrievable public answer keys; verify the evaluation pipeline detects or discloses each.

### SYS-112 — Evaluation reports uncertainty, sample composition, failure categories, scoring method and limitations

**Declaration:** Evaluations must report uncertainty, sample composition, failure categories, scoring method and limitations; a single aggregate score is insufficient for critical claims.

**Evidence:** HELM demonstrates multi-scenario and multi-metric reporting; NIST AI RMF MEASURE emphasizes context, measurement and limitations; NIST AI 600-1 emphasizes representativeness and ground-truth evaluation.

**Analysis:** Aggregate scores can hide critical failures, subgroup effects, uncertainty and sample-selection bias. Reports should show raw counts and denominators, confidence intervals where appropriate, category-level outcomes, rubric/version and untested regions.

**Failure modes:** one accuracy number; no sample composition; failure categories merged; scoring changed between runs; confidence intervals reported without valid sampling assumptions; small sample overgeneralized.

**Proposal:** Define a standard evaluation report schema with sample inventory, composition, uncertainty, per-category results, scoring version, failure severity, limitations and validity checks.

**Preliminary verdict:** CONDITIONAL. Required report dimensions are explicit, but metric definitions, uncertainty methods and severity taxonomy need specification.

**Proposed verification:** Produce reports with different sample composition and failure distribution but similar aggregate score; verify the reports expose materially different outcomes.

### SYS-113 — Agentic evaluation identifies model/system, tools, environment, harness, budgets, retry rules, scoring and validity checks

**Declaration:** Agentic evaluations must identify tested model/system, tools, environment, harness, budgets, retry rules, scoring and validity checks.

**Evidence:** NIST AI RMF lifecycle measurement and NIST AI 600-1 TEVV; NIST AI 100-2e2025 adversarial taxonomy; HELM standardized conditions and multi-metric evaluation.

**Analysis:** Agentic results depend on tool availability, permission scope, environment state, network/retrieval, retry policy and budgets. The agent's final answer alone is insufficient. Per-step traces, side effects, tool errors and stop conditions are required to understand behavior.

**Failure modes:** benchmark score omits tool version; environment differs across runs; budget/retry policy changes; tool permissions are broader than production; side effects are not reset; evaluation harness leaks expected answers.

**Proposal:** Define an agentic run manifest and per-step trace schema with all listed fields, exact source/evaluation versions, environment and side-effect accounting.

**Preliminary verdict:** CONDITIONAL. Required dimensions are strong, but run schema, budget units, reset/cleanup and validity criteria need definition.

**Proposed verification:** Repeat evaluation with controlled tool/environment/budget changes; verify differences are attributable and invalid runs are rejected or marked.

### SYS-114 — Seek evidence that could falsify or weaken material conclusions

**Declaration:** For each material conclusion, the workflow must seek evidence that could falsify or materially weaken it.

**Evidence:** NIST AI RMF MEASURE/MANAGE supports ongoing risk assessment; scientific method and HELM multi-metric evaluation support testing beyond confirming examples.

**Analysis:** This is a falsification obligation, not a requirement to invent a counterargument. Each conclusion should state a discriminating check and what observation would weaken it. Absence of counterevidence after a bounded search is not proof that no counterevidence exists.

**Failure modes:** only supportive sources searched; counterevidence section contains strawman; no falsifying condition stated; search boundary omitted; failed search treated as proof.

**Proposal:** Require a falsification plan for material claims: candidate counterevidence, source hierarchy, search boundary, expected discriminating observation and result.

**Preliminary verdict:** CONDITIONAL. The obligation is clear, but materiality threshold and minimum falsification effort need definition.

**Proposed verification:** Review a sample of material conclusions and verify each includes a falsifying condition and a recorded counterevidence search result.

### SYS-115 — Check alternatives, contradictions, source/version mismatches, circular reasoning, common-mode errors and scope overreach

**Declaration:** The workflow must check alternative explanations, contradictory sources, source/version mismatches, circular reasoning, common-mode errors and scope overreach.

**Evidence:** NIST AI RMF MAP/MEASURE functions; NIST AI 100-2e2025 adversarial taxonomy; NIST AI 600-1 information-integrity and prompt-injection guidance.

**Analysis:** These checks target different threats. Source/version mismatch is a provenance defect; circular reasoning is an evidence-dependence defect; common-mode error is an independence defect; scope overreach is a claim-boundary defect. A single generic “critical review passed” checkbox is inadequate.

**Failure modes:** two copied sources treated as independent; conclusion cited by its own derived report; current and superseded source versions mixed; one jurisdiction generalized globally; alternative explanation ignored.

**Proposal:** Use a structured adversarial checklist tied to the claim and evidence graph, with results and unresolved checks retained separately.

**Preliminary verdict:** CONDITIONAL. Failure classes are explicit, but tests, thresholds and closure rules are not.

**Proposed verification:** Construct cases for each failure class, including correlated sources and scope mismatch; verify the system surfaces them and does not overstate confidence.

### SYS-116 — Record previous and new conclusion, new evidence/reasoning, provenance, impact and revision reason

**Declaration:** A material conclusion change must record the previous conclusion, new evidence or corrected reasoning, provenance, impact and reason for revision.

**Evidence:** Contract §10.3; PROV-O supports derivation and attribution; NIST AI 600-1 recommends incident/error tracking and after-action review.

**Analysis:** A conclusion change is a material decision event. It must preserve the prior state and explain why it changed, including downstream impacts on requirements, reports, tests, gates and owner decisions.

**Failure modes:** old conclusion overwritten; new evidence not linked; reason says only “updated”; dependent decisions remain current; correction hides prior uncertainty.

**Proposal:** Use append-only verdict revision events with before/after state, evidence, reasoning, provenance, impact graph and authority.

**Preliminary verdict:** CONDITIONAL. Required content is clear, but materiality threshold and downstream impact review workflow need definition.

**Proposed verification:** Change a verdict due to new evidence and due to corrected reasoning; verify both event types preserve the full before/after chain and impact.

### SYS-117 — Corrections preserve original event and add correction event

**Declaration:** Corrections must preserve the original event and add a correction event; silent historical rewriting is prohibited.

**Evidence:** Contract §10.3; NIST AU-9/AU-11/AU-12 provide audit information protection/retention/generation patterns; PROV-O supports event lineage.

**Analysis:** A correction should reference the original event, state what was wrong, provide corrected content and reason, and preserve the original for historical interpretation. The current projection may show the corrected value, but the event history remains intact.

**Failure modes:** source record edited in place; original event deleted; correction has no link to original; dashboard hides correction history; correction event is backdated without disclosure.

**Proposal:** Append correction/supersession events with original event ID, corrected fields, reason, actor, time, evidence and projection rule.

**Preliminary verdict:** CONDITIONAL. The rule is clear, but correction schema, backdating policy and projection behavior are not defined.

**Proposed verification:** Correct an erroneous source attribution and conclusion; verify original remains retrievable and current view points to correction with full history.

### SYS-118 — Distinguish source ambiguity, researcher disagreement and authoritative-source contradiction

**Declaration:** The system must distinguish source ambiguity, researcher disagreement and an actual contradiction between authoritative sources.

**Evidence:** Contract §10.3; NIST AI RMF MAP emphasizes context; NIST AI 600-1 addresses information integrity and source provenance.

**Analysis:** These categories are materially different. A source can be ambiguous even when researchers agree. Researchers can disagree about a clear source. Two authoritative sources can appear contradictory but actually apply to different dates, jurisdictions, subjects or scopes. A true contradiction requires an explicit comparison after those dimensions are reconciled.

**Failure modes:** analyst disagreement labeled source ambiguity; two different jurisdictional rules called contradictory; a secondary summary treated as authoritative conflict; one authority silently preferred without hierarchy analysis.

**Proposal:** Define a classification decision tree that records source authority, jurisdiction, effective date, version, scope, researcher positions and evidence. Allow UNKNOWN/UNRESOLVED when the category cannot be determined.

**Preliminary verdict:** UNDERSPECIFIED. The three categories are named, but decision criteria, authority hierarchy and resolution policy are not defined.

**Proposed verification:** Test (a) ambiguous clause with unanimous interpretation, (b) clear clause with analyst disagreement, (c) apparent contradiction resolved by different effective dates, and (d) genuine same-scope authoritative conflict.

### SYS-119 — Record evidence that would change a material verdict

**Declaration:** The system must record the evidence that would change a material verdict.

**Evidence:** Contract §10.3; NIST AI RMF risk management and evaluation guidance; scientific falsification practice.

**Analysis:** A verdict should include its change conditions: what new source, test, observation, authority decision or counterexample would alter the conclusion. This makes the conclusion falsifiable and supports future review.

**Failure modes:** verdict is presented as absolute; no change condition; change condition is vague (“more evidence”); later reviewer cannot tell what evidence was considered decisive.

**Proposal:** Add a “verdict change conditions” field with specific evidence type, source authority, threshold and affected claim scope. Review it when new evidence appears.

**Preliminary verdict:** CONDITIONAL. The requirement is clear, but change-condition specificity and review triggers need definition.

**Proposed verification:** Ask reviewers to identify a discriminating new evidence item for each material verdict; reject vague or non-testable change conditions.

## 5. Cross-requirement risks and interactions

1. **SYS-098 / SYS-099:** A method cannot be validated independently if its selection rationale and applicability are missing.
2. **SYS-100 / SYS-101 / SYS-105:** Method, model, tool and configuration versions must be pinned consistently; a method revision is not a model version.
3. **SYS-102 / SYS-104:** The ability to abstain is necessary to prevent unsupported generated claims from becoming VERIFIED.
4. **SYS-103 / SYS-104:** Generated analysis labels and claim-level verification must survive storage, review, export and re-import.
5. **SYS-106 / SYS-113:** Agentic reproducibility requires model, tool, environment, harness, budget and retry metadata.
6. **SYS-107 / SYS-111:** Prompt injection, context contamination and evaluation-data leakage require dedicated fixtures and dataset controls.
7. **SYS-108 / SYS-112:** Confidence scores and aggregate metrics cannot substitute for evidence quality, uncertainty and failure-category reporting.
8. **SYS-109 / SYS-117:** AI outputs and correction events must not mutate protected historical/normative records outside authorized workflows.
9. **SYS-110 / SYS-111:** Task-specific evaluation is only meaningful if the dataset is versioned, scoped, access-controlled and checked for leakage.
10. **SYS-114 / SYS-115:** Falsification planning must include alternatives, contradictions, version mismatches, common-mode risks and scope overreach.
11. **SYS-116 / SYS-117:** A material conclusion revision must preserve the previous conclusion and any subsequent correction events.
12. **SYS-118 / SYS-119:** A classification of ambiguity/disagreement/contradiction should identify what evidence could change that classification.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Method schema | SYS-098 | Complete method declaration validates | Missing applicability/failure/validation fields selectable |
| Method selection | SYS-099 | Rationale matches question/source type | Convenience/default method chosen despite mismatch |
| Method pinning | SYS-100 | Session resolves exact method revision | Method updated in place changes historical session |
| Execution metadata | SYS-101 | Exposed parameters/tools captured | Hidden version/configuration invented |
| Abstention outcomes | SYS-102 | Insufficient/unknown/underspecified/blocked returned distinctly | Forced conclusion on missing evidence |
| Generated-content labeling | SYS-103 | AI output labeled and linked as derivative | Generated paraphrase stored as source quote |
| Claim verification | SYS-104 | Material claim verified against exact source | Fabricated/stale/misattributed citation accepted |
| Model provenance | SYS-105 | Provider/model/version/config recorded where exposed | Alias treated as immutable snapshot |
| Reproducibility | SYS-106 | Variability sources and replay level recorded | Bit-for-bit replay claimed despite unknown updates |
| AI failure testing | SYS-107 | Failure classes have dedicated test cases | One generic test claims full coverage |
| Confidence separation | SYS-108 | Evidence quality and human review determine status | High model confidence auto-verifies claim |
| Continuous evaluation | SYS-110 | Task-specific early/continuous evaluation with calibration | Generic benchmark or unqualified reviewer used |
| Dataset governance | SYS-111 | Versioned dataset with leakage/duplicate/ground-truth checks | Search-time contamination or split leakage undetected |
| Evaluation reporting | SYS-112 | Multi-metric uncertainty/failure report | Single aggregate score hides critical failure |
| Agentic evaluation | SYS-113 | Model/tools/environment/harness/budgets captured | Tool/environment/retry drift hidden |
| Falsification | SYS-114 | Material claim has discriminating falsification check | Only supporting evidence searched |
| Adversarial reasoning | SYS-115 | Alternative/source/version/common-mode/scope checks | Correlated sources treated as independent |
| Conclusion revision | SYS-116 | Before/after verdict with evidence and impact | Prior conclusion overwritten |
| Correction history | SYS-117 | Correction event links original event | Silent historical edit |
| Ambiguity/disagreement/contradiction | SYS-118 | Three distinct scenarios classified correctly | Analyst disagreement misreported as source contradiction |
| Verdict change conditions | SYS-119 | Specific evidence trigger recorded | Vague “more research” accepted |

A complete acceptance plan must add exact fixtures, runner/environment, raw outputs, expected results, reviewer qualification and evidence-retention rules before execution.

## 7. Research limitations and unresolved decisions

- No frozen method schema, method lifecycle or selection rubric was found.
- No exact hosted-model metadata availability/permission policy was approved.
- No reproducibility-level taxonomy or replayability threshold was approved.
- No approved materiality threshold for AI-generated claims was found.
- No complete AI failure taxonomy, severity scale, expected-result authority or pass threshold was frozen.
- No evaluation dataset access/holdout/leakage policy or duplicate threshold was approved.
- No human calibration qualification, rubric versioning or disagreement adjudication policy was approved.
- No benchmark contamination review cadence or search-time contamination procedure was approved.
- No agentic evaluation run manifest or side-effect reset policy was approved.
- No falsification effort threshold or mandatory counterevidence search protocol was approved.
- No material-conclusion change threshold or impact propagation policy was approved.
- No formal decision rubric for source ambiguity, researcher disagreement and authoritative contradiction was found.
- NIST AI RMF 1.0 is voluntary and under revision; NIST AI 600-1 is a voluntary profile; NIST SP 2400-102e2026 is a draft and is not treated as final.
- HELM and search-time-contamination research are not normative standards.
- No model evaluation, benchmark run, red-team execution, code test or independent audit was performed.

## 8. Decision record

**Decision:** Is SYS-098–SYS-119 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-07/PH-08 roadmap work items; NIST AI RMF 1.0; NIST AI 600-1 Generative AI Profile; NIST AI 100-2e2025; NIST SP 2400-102e2026 initial public draft; HELM research; Search-Time Data Contamination research.

**Assumptions:** NCVES will use AI-assisted methods and possibly tool-using/agentic workflows for research and evaluation. This follows the contract's scope but does not imply that any specific model or provider is approved.

**Material risks:** forced conclusions; generated content confused with source; unsupported claims promoted to VERIFIED; mutable model/tool context; irreproducible runs; prompt injection/context contamination; benchmark leakage; ground-truth defects; confidence-score overreliance; agentic side effects; confirmation bias; common-mode evidence; silent verdict rewriting; confusion between ambiguity, disagreement and contradiction.

**Counterevidence considered:** Fully deterministic replay may be impossible with hosted or stochastic models, so the control should require honest reproducibility records rather than impossible guarantees. A single benchmark score is convenient but masks scenario and failure-category weaknesses. Human review can add quality but is not automatically independent or qualified. Public evaluation sets improve transparency but can create contamination risk for retrieval-enabled agents.

**Alternative:** Start with a method registry, generated-content provenance, claim-level evidence verification, versioned task-specific evaluation datasets, multi-metric reports and append-only adversarial decision events. Use human/domain review for material claims and avoid claiming exact reproducibility when provider metadata is unavailable.

**Conditions to change verdict:** Owner-approved method schema and selection rubric; execution metadata and reproducibility policy; AI output labeling/verification gates; evaluation dataset governance; multi-metric report schema; agentic harness manifest; adversarial test taxonomy; conclusion-change/correction event schema; ambiguity/disagreement/contradiction rubric; representative tests and independent review when requested.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary and authoritative sources

- **S-01 — NIST AI 100-1, Artificial Intelligence Risk Management Framework (AI RMF 1.0), January 2023.** https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf  
  Voluntary framework with GOVERN, MAP, MEASURE and MANAGE functions; supports lifecycle risk assessment and context-specific evaluation.
- **S-02 — NIST AI 600-1, Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, July 2024.** https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf  
  Discusses confabulation, prompt injection, data poisoning, provenance, TEVV, human oversight and evaluation.
- **S-03 — NIST AI 100-2e2025, Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations, March 2025.** https://www.nist.gov/publications/adversarial-machine-learning-taxonomy-and-terminology-attacks-and-mitigations-0  
  Provides a taxonomy and terminology for adversarial ML threats and mitigations.
- **S-04 — NIST SP 2400-102e2026, Adversarial Machine Learning Taxonomy and Terminology, Initial Public Draft, November 9, 2026.** https://www.nist.gov/news-events/news/2026/11/adversarial-machine-learning-taxonomy-and-terminology-draft-nist-sp-2400  
  Draft focusing on agentic systems; public comment deadline was December 18, 2026. Used only as emerging draft guidance.
- **S-05 — Liang et al., Holistic Evaluation of Language Models (HELM), 2022/2023.** https://arxiv.org/abs/2211.09110  
  Research framework measuring multiple scenarios and metrics including accuracy, calibration, robustness, fairness, bias, toxicity and efficiency.
- **S-06 — Han et al., Search-Time Data Contamination, 2025.** https://arxiv.org/abs/2508.13180  
  Research showing retrieval-enabled agents can discover evaluation questions and labels online, compromising benchmark validity.
- **S-07 — NIST AI RMF official status page.** https://www.nist.gov/itl/ai-risk-management-framework  
  Notes that AI RMF 1.0 is being revised; do not treat 1.0 as an immutable future baseline.

### Applicability note

NIST AI RMF resources are voluntary guidance, not automatically binding NCVES requirements. Academic evaluation research informs test design but is not a normative standard. Provider-specific model metadata availability and permission constraints must be recorded as observed, not assumed.
