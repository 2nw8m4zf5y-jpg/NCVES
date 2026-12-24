# NCVES PH-00 Research Batch 09 — SYS-082 through SYS-097

**Document ID:** NCVES-PH00-RESEARCH-B09-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group09-sys082-sys097-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-082 through NCVES-SYS-097 (16 requirements)

## 1. Executive conclusion

This group defines the status state machine, transition history, independent/owner acceptance boundaries, and truthful progress/reporting model.

The core conclusion is that a status is not a free-form label and a dashboard is not the source of truth. Status transitions must be governed by a versioned state machine. Each accepted transition must record the actor, time, prior and new state, reason, evidence and applicable rule. Invalid transitions must be rejected and logged. Status history must be append-only or equivalently tamper-evident and recoverable.

The contract's status vocabulary is explicit:

`NOT_STARTED`, `IN_PROGRESS`, `BLOCKED`, `AT_RISK`, `READY_FOR_REVIEW`, `REVIEWED`, `VERIFIED`, `VALIDATED`, `ACCEPTED`, `REJECTED`, `DEFERRED`, `NOT_APPLICABLE`, `SUPERSEDED`, `UNKNOWN`, and `FAILED`.

These states are not interchangeable. FAILED describes a failed operation or criterion; UNKNOWN describes an unresolved epistemic state; BLOCKED describes inability to proceed; NOT_APPLICABLE requires an explicit rationale and authority. The model also needs to distinguish review, verification, validation, independent acceptance and owner acceptance. A state machine must be scoped by entity type and status dimension rather than forcing every object through one universal linear sequence.

Status dimensions must remain separate for source acquisition, extraction, semantic research, requirement clarification, scenario design, execution, Oracle, evidence, review and owner decision. A related task completing does not automatically make the source item VERIFIED or ACCEPTED. VERIFIED requires a defined claim, method and evidence; INDEPENDENTLY_ACCEPTED requires a reviewer record and an explicit independence assessment; OWNER ACCEPTED requires an explicit owner action against an exact revision.

Dashboard aggregates must expose numerator, denominator, inclusion/exclusion rules and source records. The dashboard must show identified, unclassified, researched, verified, validated, independently reviewed, owner-accepted, blocked, at-risk, deferred, unknown and not-applicable items separately. It must also expose unresolved questions, missing/stale evidence, broken links, source drift, open risks and overdue decisions. One overall percentage cannot be the sole representation of completion.

A dashboard is a projection over underlying records. It must reconcile to those records, drill down to IDs, and disclose the exact snapshot it represents. A report must identify generation time, source baseline, state snapshot and method versions. Otherwise a report can be internally consistent yet describe an obsolete or mixed state.

**Requirement-level preliminary verdicts**
- SYS-082: CONDITIONAL
- SYS-083: CONDITIONAL
- SYS-084: CONDITIONAL
- SYS-085: CONDITIONAL
- SYS-086: CONDITIONAL
- SYS-087: CONDITIONAL
- SYS-088: UNDERSPECIFIED
- SYS-089: CONDITIONAL
- SYS-090: CONDITIONAL
- SYS-091: CONDITIONAL
- SYS-092: CONDITIONAL
- SYS-093: CONDITIONAL
- SYS-094: CONDITIONAL
- SYS-095: CONDITIONAL
- SYS-096: CONDITIONAL
- SYS-097: CONDITIONAL

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §9.1–§9.2.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-082–SYS-097.
- Research roadmap at Batch 08 intake, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, PH-05 and PH-10 work items.
- PH-00 research batches 01–08, retained in the source branch history.

### 2.2 Research method

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-05 status dimensions, blockers, risk, aggregate metrics, append-only events and dashboard reconciliation work items;
- PH-10 item-by-item progress and human/machine-readable export work items;
- W3C SCXML state-machine notation;
- NIST SP 800-53 Rev.5 audit controls and FedRAMP 2026 consolidated Rev.5 guidance;
- NASA configuration-status-accounting guidance;
- failure modes involving invalid transitions, status inheritance, self-certification, stale projections and misleading aggregates.

NIST/FedRAMP and NASA references are design/control analogies in their stated organizational contexts, not universal NCVES obligations. SCXML is a notation reference, not a requirement to use an SCXML runtime.

### 2.3 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/domain review.
- UNKNOWN: not established by the available source material.

No executable state-machine or dashboard test was run in this research batch.

## 3. Status and reporting model

### 3.1 Versioned state machine

A state machine definition should be versioned and include:
- entity type and status dimension to which it applies;
- allowed states and terminal/non-terminal semantics;
- events that may trigger transitions;
- guard/precondition and required evidence;
- actor/role authority;
- transition side effects and downstream impact;
- invalid-transition behavior;
- recovery and migration rules;
- effective version and compatibility policy.

The state machine should not assume a single linear path. For example, BLOCKED and AT_RISK may occur from multiple active states; DEFERRED may return to IN_PROGRESS after review; UNKNOWN may require evidence gathering; FAILED may require correction/retry or closure. ACCEPTED, VERIFIED and VALIDATED should not be treated as synonyms.

### 3.2 Transition event record

A transition event should include:
- event ID and target object ID/revision;
- status dimension;
- prior state and requested/new state;
- actor identity and effective/on-behalf-of identity where relevant;
- timestamp with explicit timezone/UTC basis;
- reason and applicable rule/state-machine version;
- evidence references and decision/review record;
- outcome (accepted/rejected) and rejection reason;
- correlation/causation reference to related events.

An invalid transition is not a successful state change. It should be rejected, with an attempt/rejection event retained. The object remains in its prior state.

### 3.3 Append-only and tamper-evident history

History should be append-only or provide equivalent tamper evidence and recoverability. Corrections should be new compensating/correction events, not destructive edits to the historical transition. Access to the history and its configuration should be protected. Retention and long-term retrieval should follow an approved policy.

Append-only storage alone does not prove WORM custody, cryptographic signatures, independent custody or non-repudiation. These are separate assurance claims and must not be inferred.

### 3.4 Separate status dimensions and non-inheritance

Track independent dimensions for:
- source acquisition;
- extraction;
- semantic research;
- requirement clarification;
- scenario design;
- execution;
- Oracle;
- evidence;
- review;
- owner decision.

An object may be complete in one dimension and unresolved in another. A related work item passing does not transfer VERIFIED or ACCEPTED to the source item. Status propagation, if allowed, must be explicit, typed, scoped and justified by evidence.

### 3.5 Verification, independent acceptance and owner acceptance

- **VERIFIED:** a defined claim has a defined verification method and linked evidence.
- **INDEPENDENTLY_ACCEPTED:** a reviewer record exists and includes an independence assessment. The assessment should identify relevant threats, safeguards and residual limitations; role labels alone are insufficient.
- **OWNER ACCEPTED:** an explicit owner action is recorded against an exact revision. Silence, report generation, green CI, a merged PR or an engineer's status update is not owner acceptance.

These states require separate transition authorities and evidence.

### 3.6 Aggregate metrics and dashboard

Each aggregate should expose:
- numerator and denominator;
- inclusion/exclusion rules;
- exact source records and query/filter definition;
- snapshot time and freshness;
- drill-down to underlying IDs;
- unresolved/unknown/blocked/deferred/NA/excluded counts.

Status dimensions can overlap. Therefore status counts should not be blindly summed into one total unless the aggregation definition proves they are mutually exclusive. An overall percentage may be shown as supplemental context, but never as the sole completion representation.

### 3.7 Reporting snapshot

A generated report should pin:
- generation time and timezone;
- source baseline and revisions;
- state/event snapshot or cutoff;
- state-machine version;
- method-pack versions and relevant configuration;
- report template/schema version;
- aggregate query/filters and inclusion/exclusion rules;
- generator/tool version where available.

A report should not mix live data read at different times without disclosing that it is a non-atomic snapshot. If it is generated from a point-in-time snapshot, the snapshot identity must be retrievable.

## 4. Requirement-by-requirement findings

### SYS-082 — Versioned state machine

**Declaration:** Status transitions must be defined by a versioned state machine.

**Evidence:** W3C SCXML is a Recommendation defining a generic state-machine notation with states, transitions, events and conditions. Contract §9.1 lists the minimum status vocabulary and PH-05-WI-001 requires status dimensions and permitted transitions.

**Analysis:** A state machine definition must be versioned because transition rules can change. Existing objects and events must remain interpretable under the version that governed them. Different entity types and status dimensions may need different transition maps.

**Failure modes:** state changes are accepted by arbitrary UI/API calls; one global linear sequence cannot represent blocked/deferred/unknown; state-machine update reinterprets old transitions; transitions have no guards.

**Proposal:** Version each state machine and bind every transition event to its exact version and rule. Define transition matrices per entity type/status dimension.

**Preliminary verdict:** CONDITIONAL. Versioning is explicit, but state-machine schema, migration and compatibility rules are not.

**Proposed verification:** Attempt every valid/invalid transition for representative entity types; change the state-machine version and verify historical events remain interpretable.

### SYS-083 — Record actor, time, prior/new state, reason, evidence and rule

**Declaration:** Every transition must record actor, timestamp, prior state, new state, reason, evidence and applicable rule.

**Evidence:** NIST AU-3 defines audit-record content; AU-8 addresses timestamps; PROV-O provides attribution/association patterns; NASA configuration-status accounting tracks status and change history.

**Analysis:** The event must be attributable and reconstructable. Actor identity should be stable and distinguish the human, service, and delegated/on-behalf-of actor where applicable. Time needs a declared timezone basis. Evidence and rule references must resolve to exact revisions.

**Failure modes:** display name only; timestamp without timezone; missing prior state; rule version not retained; evidence link points to a later revision; actor is inferred from commit author.

**Proposal:** Define a transition-event schema with immutable event ID, actor context, time, state delta, reason, evidence and rule version.

**Preliminary verdict:** CONDITIONAL. Required fields are named, but actor attribution, timestamp semantics, event identity and exact-reference requirements need definition.

**Proposed verification:** Perform transitions through user, service and delegated actions; verify full event reconstruction and exact evidence/rule resolution.

### SYS-084 — Reject and log invalid transitions

**Declaration:** Invalid transitions must be rejected and logged.

**Evidence:** SCXML models transitions with events and conditions; NIST AU-12 addresses audit-record generation for defined event types; NIST AU-3 describes event/outcome content.

**Analysis:** The system must distinguish a rejected transition attempt from an accepted transition. Rejected attempts should not mutate the object's state but should be logged with the requested action, applicable rule and rejection reason.

**Failure modes:** invalid transition silently ignored; UI shows new status before server acceptance; rejection is not logged; failed attempt changes a projection; invalid transitions are logged as successful.

**Proposal:** Make transition evaluation atomic: validate guard/authority/evidence, commit state plus event, or reject and record attempt. The caller must receive the authoritative outcome.

**Preliminary verdict:** CONDITIONAL. The requirement is clear, but atomicity, rejection event schema and failure behavior are unspecified.

**Proposed verification:** Submit transitions that violate state, authority, evidence and revision guards; verify no state mutation and a complete rejection record.

### SYS-085 — Separate status dimensions

**Declaration:** Status dimensions must be tracked separately for source acquisition, extraction, semantic research, requirement clarification, scenario design, execution, Oracle, evidence, review and owner decision.

**Evidence:** Contract §9.1 lists the dimensions. NASA configuration-status accounting distinguishes status of configuration items and change requests; PH-05-WI-001 requires separate status dimensions.

**Analysis:** One status field cannot represent independent progress stages. A source may be acquired while extraction is incomplete; evidence may be ready while Oracle is blocked; review may be complete while owner decision is pending.

**Failure modes:** one VERIFIED flag hides missing Oracle/review; execution success is mistaken for evidence acceptance; owner decision status overwrites research status; a work item status is copied to source item.

**Proposal:** Use typed status dimensions per entity and a declared aggregation policy. Display each dimension separately and define which dimensions are required for each workflow/gate.

**Preliminary verdict:** CONDITIONAL. The dimensions are listed, but their schemas, applicable entity types and cross-dimension rules need specification.

**Proposed verification:** Create objects with mixed dimension states; verify no dimension overwrites another and aggregate status is not falsely inferred.

### SYS-086 — No inherited VERIFIED/ACCEPTED from related work item

**Declaration:** A source item must not inherit VERIFIED or ACCEPTED merely because a related work item passed.

**Evidence:** Contract §9.1 separates source and task status; NASA configuration status accounting maintains status per configuration item and change request.

**Analysis:** A work item may have passed its own acceptance criteria without proving the source item or claim is verified. Any propagation must be explicit and supported by a direct relation and evidence applicable to the target item.

**Failure modes:** task completion auto-verifies source item; a report-writing task marks every referenced claim accepted; one passing test is applied to an entire source item without scope analysis.

**Proposal:** Prohibit implicit status inheritance. If a propagation rule is later approved, record it as a typed, evidence-backed transition with target-specific applicability.

**Preliminary verdict:** CONDITIONAL. The prohibition is clear, but any permitted explicit propagation and target-level evidence rules need definition.

**Proposed verification:** Complete related work items while leaving source evidence incomplete; verify source status remains unchanged.

### SYS-087 — VERIFIED requires claim, method and evidence

**Declaration:** A task must not transition to VERIFIED without a defined claim, verification method and evidence.

**Evidence:** NASA distinguishes verification (proof of compliance with specifications) from validation (proof that the product accomplishes intended purpose). NIST AU-3 supports recording event/outcome information.

**Analysis:** Verification is a claim-specific conclusion. The claim, method version, acceptance criterion and evidence must be linked. A task may be completed administratively without being verified; the states must not be conflated.

**Failure modes:** task marked VERIFIED because code exists; method not specified; evidence is a report title only; test output does not correspond to exact revision; validation is confused with verification.

**Proposal:** Require a verification record linking claim ID, method/version, acceptance criterion, evidence IDs/revisions, result, reviewer and timestamp.

**Preliminary verdict:** CONDITIONAL. The minimum logical conditions are clear, but evidence sufficiency and method/claim schemas are not.

**Proposed verification:** Attempt VERIFIED transition with each required component missing or stale; verify rejection; pass with a complete linked verification record.

### SYS-088 — INDEPENDENTLY_ACCEPTED requires reviewer record and independence assessment

**Declaration:** A task must not transition to INDEPENDENTLY_ACCEPTED without a reviewer record and declared independence assessment.

**Evidence:** Contract §9.1 requires both artifacts. GAO Government Auditing Standards 2024 Revision describes independence threats and safeguards in the GAGAS audit context; NIST AC-5 separation-of-duties is a useful access-control design reference.

**Analysis:** A reviewer record and an independence assessment are necessary, but the requirement does not define the assessment method. A role label or separate account does not prove independence. The assessment should consider self-review, self-interest, bias, familiarity, undue influence, management participation, access to primary evidence and residual threats. It should identify safeguards and any unacceptable residual risk.

**Failure modes:** engineer self-accepts as auditor; reviewer is independent by title only; reviewer cannot access primary evidence; same person prepares and accepts the same work without declared safeguards; assessment is a checkbox with no rationale.

**Proposal:** Define an independence assessment schema and acceptance policy, including reviewer identity, relationship to work, threat analysis, safeguards, evidence access, residual risk, decision and authority. Reject INDEPENDENTLY_ACCEPTED if unacceptable threats remain or the assessment is missing.

**Preliminary verdict:** UNDERSPECIFIED. The required records are named, but independence criteria, threat thresholds, safeguards and decision authority are not defined.

**Proposed verification:** Test self-review, shared control, reviewer with no source access, disclosed conflict with safeguards, and unacceptable residual threat; verify only permitted cases can reach the state.

### SYS-089 — Explicit owner action against exact revision

**Declaration:** Owner acceptance must require an explicit owner action against an exact revision.

**Evidence:** NASA configuration management uses documented change/decision points and controlled baselines; NIST AU-3/AU-12 provide audit-record patterns.

**Analysis:** Acceptance must identify the owner actor, authority, object and exact revision/baseline accepted. Silence, elapsed time, PR merge, green CI, report generation or engineer status change cannot substitute for owner action.

**Failure modes:** owner accepts a moving branch name rather than commit/revision; acceptance applies to a later modified document; acceptance is inferred from lack of objection; delegated action is not recorded.

**Proposal:** Use a signed/attributed owner decision event with exact object revision, decision, rationale, timestamp, authority and any conditions.

**Preliminary verdict:** CONDITIONAL. The rule is strong, but the exact revision identifier, delegated authority and revocation/correction semantics need definition.

**Proposed verification:** Accept one exact revision, change the object, and verify acceptance does not transfer to the new revision; attempt acceptance without owner authority.

### SYS-090 — Append-only or tamper-evident and recoverable status history

**Declaration:** Status history must be append-only or equivalently tamper-evident and recoverable.

**Evidence:** NIST AU-9 protects audit information from unauthorized access/modification/deletion; AU-11 addresses retention and long-term retrieval; AU-12 addresses event generation. NASA status accounting preserves current and historical configuration status.

**Analysis:** History must be reconstructable after correction, migration, partial failure and recovery. Append-only is one implementation; tamper-evident and recoverable are alternatives in the requirement. None of these terms alone proves independent custody or WORM retention.

**Failure modes:** current status overwritten without history; event order cannot be reconstructed; corrections delete prior events; logs are retained but unreadable; unauthorized changes go undetected.

**Proposal:** Use immutable event IDs and append-only correction events; protect logs; define retention, backup/restore, integrity checking and long-term retrieval. Record system limitations explicitly.

**Preliminary verdict:** CONDITIONAL. The required property is clear, but assurance level, retention period, tamper evidence and recovery objectives are unspecified.

**Proposed verification:** Attempt unauthorized modification/deletion, restore from backup, migrate event schema and reconstruct object history; verify gaps and recovery limitations are reported.

### SYS-091 — Aggregate numerator, denominator, inclusion/exclusion rules and source records

**Declaration:** Every aggregate must expose its numerator, denominator, inclusion/exclusion rules and source records.

**Evidence:** Contract §9.2; PH-05-WI-003 defines aggregate metrics and denominators; NIST audit controls support traceable event records.

**Analysis:** A percentage without its denominator and filter rules is not reproducible. Aggregates should disclose the query/snapshot and all included/excluded IDs or a drill-down that resolves to them.

**Failure modes:** 95% shown with no total; exclusions hidden; different filters silently applied to different cards; duplicate IDs counted twice; snapshot changes during calculation.

**Proposal:** Attach a metric definition and snapshot ID to every aggregate, including numerator, denominator, inclusion/exclusion rules, source records and query/version.

**Preliminary verdict:** CONDITIONAL. Required fields are explicit, but metric definitions, deduplication and snapshot semantics are not.

**Proposed verification:** Independently recompute aggregates from underlying IDs and compare all components.

### SYS-092 — Expose all required progress states separately

**Declaration:** Dashboard must expose identified, unclassified, researched, verified, validated, independently reviewed, owner-accepted, blocked, at-risk, deferred, unknown and not-applicable items separately.

**Evidence:** Contract §9.2 and PH-10-WI-003 require item-by-item progress and blocker views; NASA status accounting guidance supports per-item status reports.

**Analysis:** These categories include workflow states and classification/progress dimensions. Some may overlap and are not necessarily mutually exclusive. The dashboard must state whether counts are per item, per dimension or per state and avoid double-counting.

**Failure modes:** one total collapses independent review and owner acceptance; blocked items disappear from researched count; unknown is counted as not started; categories treated as mutually exclusive when they overlap.

**Proposal:** Define the dashboard taxonomy and counting unit. Display each dimension separately and document overlap rules.

**Preliminary verdict:** CONDITIONAL. Required categories are listed, but category semantics and overlap rules need definition.

**Proposed verification:** Seed items with overlapping statuses across dimensions; verify each dashboard count follows declared rules and drills to exact IDs.

### SYS-093 — Surface unresolved questions, evidence gaps, source drift, risks and overdue decisions

**Declaration:** Dashboard must show unresolved questions, missing/stale evidence, broken links, source drift, open risks and overdue decisions.

**Evidence:** Contract §9.2; PH-05-WI-002 covers blockers/risks/owner decisions; NASA configuration status accounting supports tracking discrepancies and change dispositions.

**Analysis:** These are exception and attention signals, not merely counts. Each needs a detection rule, owner, severity, age/due date and resolution state. A stale evidence signal depends on the freshness policy; an overdue decision depends on an explicit due date or trigger.

**Failure modes:** unresolved question hidden by filters; source drift not linked to affected evidence; overdue decision has no due date; broken link is reported but not assigned; stale evidence signal lacks rule/version.

**Proposal:** Define exception records and dashboard queries with owner, severity, due/review trigger, source IDs, age and disposition.

**Preliminary verdict:** CONDITIONAL. Required signal classes are clear, but detection rules, severity and overdue/freshness policies are unspecified.

**Proposed verification:** Inject each exception class and verify it appears with correct IDs, owner, age, severity and resolution state.

### SYS-094 — No single overall percentage as sole completion representation

**Declaration:** The system must not use one overall percentage as the sole representation of completion.

**Evidence:** Contract §9.2; PH-05-WI-003 defines aggregate metrics; NASA status accounting guidance separates item status and configuration content.

**Analysis:** One percentage can hide blocked, unknown, deferred, unverified, independently unreviewed and unaccepted work. A supplemental percentage may be useful if its denominator is transparent, but it cannot replace the state breakdown and exception view.

**Failure modes:** “95% complete” conceals that the critical Oracle or owner acceptance dimension is 0%; excluded items inflate the percentage; a high average hides a single blocking item.

**Proposal:** Provide multidimensional status and exception views; any summary percentage must be supplementary, formula-bound and accompanied by denominators and unresolved work.

**Preliminary verdict:** CONDITIONAL. The prohibition is clear, but the minimum mandatory dashboard composition and permitted supplemental metric policy are not specified.

**Proposed verification:** Create datasets with identical percentages but materially different blocked/unknown/accepted distributions; verify dashboards visibly distinguish them.

### SYS-095 — Unknown and blocked items visible and included in completion calculations

**Declaration:** Unknown and blocked items must remain visible and must not be silently excluded from completion calculations.

**Evidence:** Contract §9.1 explicitly distinguishes UNKNOWN and BLOCKED; §9.2 prohibits silent exclusion. NIST AU-3/AU-12 provide audit/event traceability analogies.

**Analysis:** Unknown and blocked items are materially different: unknown is epistemic uncertainty; blocked is inability to proceed. Both remain visible. Their effect on a denominator must be explicit; they cannot be silently removed to inflate progress.

**Failure modes:** UNKNOWN converted to NOT_APPLICABLE; BLOCKED hidden by filters; dashboard denominator excludes both; blocker is counted as completed because a related task finished.

**Proposal:** Keep separate states and include them in the default denominator or expose an explicit policy-defined denominator alongside gross counts. Never omit them without a visible authorized rule.

**Preliminary verdict:** CONDITIONAL. The guardrail is clear, but exact denominator treatment must align with SYS-091 and SYS-062.

**Proposed verification:** Create unknown and blocked items and compare gross/adjusted metrics; verify both remain visible and cannot disappear through default filters.

### SYS-096 — Dashboard projections reconcile and drill down to IDs

**Declaration:** Every dashboard projection must reconcile to underlying records and provide drill-down to IDs.

**Evidence:** PH-05-WI-005 requires dashboard projections to be tested against item records; NASA configuration-status accounting provides current/historical item-level status records.

**Analysis:** A dashboard is a derived view. It must be reproducible from a consistent record snapshot and query definition. If it uses cached/materialized data, it must disclose freshness and reconcile at the same snapshot cutoff.

**Failure modes:** card total differs from registry count; duplicate items counted twice; drill-down IDs do not sum to total; projection mixes event times; cache is stale but appears current.

**Proposal:** Give each projection a snapshot/query identity and reconciliation result; drill-down must expose exact IDs and filters. Display freshness/lag when using cached data.

**Preliminary verdict:** CONDITIONAL. The requirement is clear, but snapshot consistency, cache freshness and reconciliation tolerance are unspecified.

**Proposed verification:** Compare dashboard projections with direct registry queries at a fixed snapshot; inject duplicates, stale cache and late events; verify discrepancy reporting.

### SYS-097 — Report pins generation time, source baseline, state snapshot and method versions

**Declaration:** Report generation must identify exact time, source baseline, state snapshot and method versions represented.

**Evidence:** Contract §9.2; NIST AU-8 timestamps; NIST AU-3 event content; NASA configuration baselines/status accounting; PH-10-WI-006 human/machine-readable export.

**Analysis:** A report should be a reproducible snapshot, not a live view with ambiguous temporal boundaries. The timestamp needs timezone; source baseline and state snapshot must be exact; method versions must identify the procedures used. Template/schema and query versions are also recommended to reproduce presentation and aggregation.

**Failure modes:** report uses “latest” source; status changes during report generation; timestamp has no timezone; method version omitted; export regenerated later but presented as same report.

**Proposal:** Generate reports from a pinned snapshot manifest with generation timestamp/timezone, source baseline, state/event cutoff, method versions, template/query version and output digest.

**Preliminary verdict:** CONDITIONAL. Required snapshot dimensions are explicit, but atomic snapshot semantics and report-template/query identity need definition.

**Proposed verification:** Generate a report, mutate source/status/method afterward, and verify the original report remains bound to its initial snapshot and a new report records the new state.

## 5. Cross-requirement risks and interactions

1. **SYS-082 / SYS-085:** A state machine must be scoped to status dimensions; one global state path cannot represent independent progress.
2. **SYS-083 / SYS-090:** Transition events need durable history and tamper-evident protection; logging fields alone do not ensure recoverability.
3. **SYS-084 / SYS-083:** Rejected attempts are not state transitions, but should still be attributable and logged.
4. **SYS-086 / SYS-087:** Related work completion is not proof of a source claim; VERIFIED must bind to a claim, method and evidence.
5. **SYS-088 / SYS-089:** Independent acceptance and owner acceptance are distinct authorities and must not be merged.
6. **SYS-090 / SYS-097:** A report must identify the event/state snapshot and method version used; history retention must support later reconstruction.
7. **SYS-091 / SYS-095:** Unknown and blocked items must remain visible in aggregate denominators under explicit rules.
8. **SYS-092 / SYS-094:** A list of status categories is not a single mutually exclusive partition; the dashboard must not collapse them into one percentage.
9. **SYS-093 / SYS-096:** Exception dashboards must reconcile to underlying exception records and drill down to IDs.
10. **SYS-096 / SYS-097:** A dashboard projection and generated report must disclose the exact snapshot and freshness.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Versioned state machine | SYS-082 | Valid transition under pinned version | Historical transition reinterpreted after version change |
| Transition event completeness | SYS-083 | Full actor/time/state/reason/evidence/rule record | Missing actor/time/evidence or wrong revision |
| Invalid transition rejection | SYS-084 | Invalid request rejected and attempt logged | UI/projected state changes despite rejection |
| Separate status dimensions | SYS-085 | Mixed states coexist independently | One dimension overwrites another |
| No status inheritance | SYS-086 | Related task completes; source status unchanged | Task completion auto-verifies source |
| Verification prerequisites | SYS-087 | Claim/method/evidence permit VERIFIED | Missing or stale evidence permits VERIFIED |
| Independence assessment | SYS-088 | Reviewer record with acceptable safeguards | Self-review or unacceptable residual threat |
| Owner acceptance | SYS-089 | Owner accepts exact revision | Acceptance transfers to modified revision |
| History protection/recovery | SYS-090 | Reconstruct history after recovery | Unauthorized edit/delete goes undetected |
| Aggregate transparency | SYS-091 | Numerator/denominator/rules/source IDs exposed | Hidden exclusions or double counting |
| Status dashboard categories | SYS-092 | Required categories visible with overlap rules | Categories collapsed or miscounted |
| Exception visibility | SYS-093 | All exception classes surfaced with owner/age | Stale/missing/broken/overdue items hidden |
| Multi-dimensional completion | SYS-094 | Same percentage, different state mix shown distinctly | One percentage masks critical zero-progress dimension |
| Unknown/blocked accounting | SYS-095 | Both remain visible and counted per rule | Default filters silently exclude them |
| Projection reconciliation | SYS-096 | Dashboard matches fixed registry snapshot | Cache drift or drill-down mismatch hidden |
| Report snapshot reproducibility | SYS-097 | Report pins exact source/state/method versions | Later mutation silently changes report basis |

A complete acceptance plan must add exact fixtures, runner/environment, raw outputs, expected results and evidence-retention rules before execution.

## 7. Research limitations and unresolved decisions

- No frozen state-machine specification or per-entity transition matrix was found.
- No migration/compatibility policy for state-machine versions was approved.
- No canonical transition-event schema or rejection-event schema was frozen.
- No exact mapping of status dimensions to entity types and workflow stages was approved.
- No permitted explicit status-propagation rules were defined.
- No evidence sufficiency standard for VERIFIED was approved.
- No independence assessment criteria, threat thresholds, safeguards or residual-risk policy were approved.
- No owner-acceptance schema or revocation/correction policy was frozen.
- No retention, tamper-evidence and recovery objectives for status history were approved.
- No aggregate metric registry, denominator policy or overlap/counting rules were frozen.
- No freshness/overdue detection rules or exception severity model were approved.
- No dashboard snapshot/cache freshness policy was approved.
- No report snapshot manifest, template/query versioning or atomicity model was frozen.
- NIST/FedRAMP controls are context-specific and not automatically binding on NCVES.
- No code, executable tests or runtime dashboard/state-machine behavior was inspected.

## 8. Decision record

**Decision:** Is SYS-082–SYS-097 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-05/PH-10 roadmap work items; W3C SCXML Recommendation; NIST SP 800-53 Rev.5/5.2.0 audit controls; FedRAMP 2026 Rev.5 guidance; NASA configuration-status-accounting guidance.

**Assumptions:** NCVES needs truthful, reconstructable status across research, evidence, review and owner decision dimensions. This follows the contract and roadmap intent but does not choose a state-machine implementation or dashboard technology.

**Material risks:** invalid state changes; missing transition attribution; status inheritance; self-certification; acceptance against moving revisions; lost history; opaque denominators; misleading aggregate percentages; hidden unknown/blocked work; stale dashboards; irreproducible reports.

**Counterevidence considered:** A single status field and percentage are simpler, but cannot represent independent progress dimensions or preserve acceptance boundaries. Append-only event storage is useful but does not alone prove tamper-proof custody. A dashboard can be internally consistent while stale or based on mixed snapshots. A reviewer role label does not prove independence.

**Alternative:** Use versioned state-machine definitions, append-only transition events, separate status dimensions, explicit acceptance authorities, and snapshot-based dashboard/report projections. Keep the implementation technology simple until assurance requirements justify stronger controls.

**Conditions to change verdict:** Owner-approved state machine and event schemas; independence assessment policy; exact-revision owner acceptance; history retention/recovery requirements; metric/denominator registry; dashboard reconciliation tests; snapshot/report manifest; representative negative/adversarial tests; independent review when requested.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary and authoritative sources

- **S-01 — W3C State Chart XML (SCXML): State Machine Notation for Control Abstraction.** https://www.w3.org/TR/scxml/  
  W3C Recommendation describing state-machine notation, states, events, transitions and conditions.
- **S-02 — NIST SP 800-53 Rev.5, Security and Privacy Controls for Information Systems and Organizations.** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final  
  Official publication page; relevant audit controls include AU-3, AU-8, AU-9, AU-11 and AU-12.
- **S-03 — FedRAMP 2026 consolidated Rev.5 control guidance, Audit and Accountability.** https://www.fedramp.gov/2026/providers/rev5/b/controls/audit-and-accountability/  
  Current FedRAMP context for timestamps, audit-information protection, retention and audit generation. FedRAMP-specific applicability.
- **S-04 — FedRAMP 2026 Rev.5 control guidance reference.** https://www.fedramp.gov/2026/reference/rev5-control-guidance/  
  Identifies NIST SP 800-53 Revision 5.2.0 control guidance and catalog metadata.
- **S-05 — NASA Systems Engineering Handbook, §6.5 Configuration Management.** https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf  
  Supports configuration-status accounting, current/historical configuration records, change dispositions and decision-point evidence.
- **S-06 — NASA Software Engineering Handbook, SWE-083 Status Accounting.** https://swehb.nasa.gov/spaces/7150/pages/16450536/SWE-083%2B-%2BStatus%2BAccounting  
  Explains lifecycle status accounting for configuration items and change records.

### Applicability note

These sources provide state-machine and audit/status-accounting patterns. NIST/FedRAMP controls are not universal NCVES requirements. SCXML is a notation option, not a required runtime. Owner-approved status, retention and assurance policies remain necessary.
