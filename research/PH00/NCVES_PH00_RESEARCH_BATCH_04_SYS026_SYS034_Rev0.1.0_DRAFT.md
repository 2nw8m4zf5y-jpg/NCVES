# NCVES PH-00 Research Batch 04 — SYS-026 through SYS-034

**Document ID:** NCVES-PH00-RESEARCH-B04-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group04-sys026-sys034-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-026 through NCVES-SYS-034 (9 requirements)

## 1. Executive conclusion

The nine requirements form one coherent capability group: a project/subject/session model with explicit scope, provenance, lifecycle, interruption recovery, controlled change, and honest coverage accounting.

The strongest architecture direction is to separate **Project**, **Research Subject**, **Research Session**, **Session Scope Revision**, **Source Baseline**, **Finding**, **Queue Entry**, **Session Event**, and **Coverage Reconciliation** as distinct concepts. Do not collapse these into one generic “workspace” record.

A standard session should bind to exactly one active research subject. A cross-subject comparison is a distinct session type with an explicitly declared set of subjects and source sets. This reconciles SYS-026 with SYS-028 without weakening either declaration. SYS-026 does not establish a global one-session-at-a-time limit: it states one active subject per standard session. Concurrent sessions across projects or subjects remain a separate policy decision.

A session-start event should pin the session's scope revision, source baseline identity, method-pack versions, configuration, actors, and start condition. This is a reproducibility and provenance boundary, not a claim that the underlying external sources can never change. Source drift must be detectable and recorded.

The lifecycle should distinguish execution state from archival/retention state. A completed or cancelled session may subsequently be archived; archival must not itself imply that the work was complete or accepted. An interrupted operation with an uncertain outcome must remain explicitly uncertain until reconciled. A retry must not silently duplicate a committed result.

Scope changes need append-only events and impact assessments. They must not retroactively rewrite the original scope or silently make previously completed evidence appear to have been produced against a later scope. Coverage reporting must preserve excluded-item counts and reasons rather than allowing exclusions to disappear from the denominator without disclosure.

**Requirement-level preliminary verdicts**
- SYS-026: CONDITIONAL
- SYS-027: CONDITIONAL
- SYS-028: CONDITIONAL
- SYS-029: CONDITIONAL
- SYS-030: CONDITIONAL
- SYS-031: CONDITIONAL
- SYS-032: CONDITIONAL
- SYS-033: CONDITIONAL
- SYS-034: UNDERSPECIFIED

The group is not ready for acceptance. The register records these requirements as `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`; this research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §4 and §4.1.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-026–SYS-034.
- Research roadmap at Batch 03 intake, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, PH-00/PH-01/PH-09/PH-12 work-item descriptions.
- Prior PH-00 research batches 01–03 retained in the source branch history.

### 2.2 Evidence method

Each requirement was assessed against:
1. its exact contract declaration and corresponding register row;
2. relevant roadmap work-item intent;
3. authoritative external models or standards where they provide applicable design guidance;
4. counterexamples and failure modes that could make a superficial implementation appear compliant while violating the requirement's purpose.

External standards are used as **design references**, not silently imported as binding NCVES requirements. In particular, NIST SP 800-53 and FedRAMP controls are written for defined organizational/security contexts; their applicability to NCVES depends on the eventual deployment, data, jurisdiction, and owner-approved assurance profile.

### 2.3 Evidence classes

- FACT: exact text or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/domain review.
- UNKNOWN: not established by the available source material.

No executable test was run in this research batch.

## 3. Cross-cutting model

### 3.1 Proposed conceptual separation

| Concept | Proposed responsibility | Key invariant |
|---|---|---|
| Project | Portfolio/container for related research subjects and sessions | A project may contain multiple subjects; it is not itself a subject session. |
| Research Subject | The specific object being researched | A standard session binds to one subject identity. |
| Queue Entry | Ordered, schedulable reference to a subject plus requested work context | Queued does not mean active or started. |
| Research Session | Bounded execution context | Session type and subject cardinality are explicit. |
| Session Scope Revision | Immutable version of the question, boundaries, inclusions and exclusions | A change creates a new revision/event; it does not rewrite the prior snapshot. |
| Source Baseline | Identified set of source artifacts and revisions | Baseline identity and source drift are recorded separately. |
| Method Pack / Configuration | Versioned procedures, prompts, tools and parameters | Exact versions/configuration are pinned at start. |
| Finding | A result tied to subject, session, evidence and method lineage | Reuse in another subject/session is explicit and revalidated. |
| Session Event | Append-only record of start, pause, resume, interruption, change, completion, cancellation, archive | Events are attributable and ordered; current status is a projection. |
| Coverage Reconciliation | Accounting of all required in-scope items and approved exclusions | No complete status while any required item is unaccounted for. |

This separation is a proposed model, not an assertion that the contract already mandates these exact entity names or database tables.

### 3.2 Session types and cardinality

At minimum, distinguish:
- `STANDARD_SINGLE_SUBJECT`: exactly one active subject reference.
- `CROSS_SUBJECT_COMPARISON`: an explicit subject/source set, comparison questions, and traceability to each source and finding.

A comparison session is not a loophole that permits a standard session to accumulate unrelated active subjects. Conversely, SYS-026 must not be misread as prohibiting several independent sessions from existing or running across a project portfolio. The exact concurrency limit, if any, is UNKNOWN and needs an owner decision.

### 3.3 Session context pin

The start event should reference a canonical session manifest containing, at minimum:
- stable session and project identifiers;
- subject identifier(s) and session type;
- scope revision and explicit question/boundary set;
- source-baseline identifier, member list, source revisions, and available content fingerprints;
- method-pack identifiers and exact versions;
- configuration and relevant tool/provider versions where available;
- actor identities and their session roles;
- start condition, start timestamp, and initiating event identity.

A mutable pointer such as “latest source” is not a pin. A source URL alone is not a revision identity. If the source cannot be captured or fingerprinted, the limitation must be recorded rather than replaced with a guessed immutable identity.

### 3.4 Lifecycle: separate execution from archive state

**Proposed execution states:** `DRAFT`, `QUEUED`, `READY`, `ACTIVE`, `PAUSED`, `INTERRUPTED`, `RECOVERY_REQUIRED`, `COMPLETED`, `CANCELLED`.

**Proposed archival/retention states:** `NOT_ARCHIVED`, `ARCHIVE_PENDING`, `ARCHIVED`, `RETENTION_HOLD`, `DISPOSITION_PENDING` (where applicable).

These are candidate state labels only. The normative requirement is that start, pause/resume, completion, cancellation, and archival behavior be explicit. The final state machine must define:
- legal transitions and their guards;
- who/what may request and authorize each transition;
- whether a transition is reversible;
- required event/evidence payload;
- treatment of in-flight operations;
- recovery behavior after process or infrastructure failure;
- terminal-state semantics and retention obligations.

Do not infer completion from an archive event. Do not infer successful resume from a retry request. A cancelled session is not a completed session.

### 3.5 Evidence and interruption model

Use append-only events and provenance links. For an operation, distinguish at least:
- not started;
- started;
- committed with verifiable output;
- failed with known outcome;
- interrupted with unknown outcome;
- reconciled after interruption.

The system should preserve completed evidence and checkpoints, identify in-flight work, and reconcile uncertain operations before retrying. Where a repeated request could create duplicate findings or exports, use stable operation/idempotency identities or an equivalent deduplication rule. A checkpoint is not proof that all later effects were committed.

### 3.6 Scope-change model

A scope change should record:
- requesting actor and authority context;
- prior scope revision and proposed new revision;
- changed fields/items and rationale;
- impact assessment over source sets, required items, work packages, findings, evidence validity, coverage, schedule/risk where applicable;
- decision and authorizing actor, if approval is required by the adopted governance model;
- effective event/time and resulting session disposition.

The system should mark affected results as needing review, invalidated, stale, or revalidated according to a declared rule. It must not silently reinterpret earlier evidence under the new scope.

### 3.7 Completion and exclusions

Completion should be a reconciliation, not a button. For each required in-scope item, the system must establish an allowed disposition with evidence or a documented reason. A candidate disposition set is:
- `SATISFIED` with evidence;
- `NOT_APPLICABLE` with rationale and authority;
- `APPROVED_EXCLUSION` with the full exclusion record;
- `BLOCKED` / `UNRESOLVED` (prevents completion);
- `PENDING` (prevents completion).

The final approved model must define what “accounted for” means and whether any other disposition is permitted. Empty or reduced scope must not produce misleading 100% coverage.

For exclusions, report at least:
- total baseline items;
- included/assessed items;
- excluded items and count;
- reasons and authorizing authority;
- unresolved items;
- coverage numerator and denominator;
- both gross baseline coverage and any adjusted coverage, with the adjustment explicitly explained.

An exclusion must remain visible as an excluded item; it must not be deleted from the source inventory or hidden as if it never existed.

## 4. Requirement-by-requirement findings

### SYS-026 — Multiple projects, queued subjects, one active subject per standard session

**Declaration:** NCVES must support multiple projects and queued subjects while maintaining one active subject per standard research session.

**Evidence:** The contract and register place this requirement in the research subject/session model. The roadmap assigns PH-00-WI-004 to session boundaries and the one-subject-at-a-time rule; PH-01-WI-001/WI-004 to source identity and drift; PH-09-WI-002 to session/source-baseline management; PH-12-WI-001 to a representative subject.

**Analysis:** The requirement distinguishes portfolio scale from execution scope. A project may contain many subjects and a queue may contain many pending entries, while an individual standard session remains single-subject. The phrase does not establish a global serialization rule across all projects. It also does not specify whether a subject can appear in multiple projects, whether queue order is strict FIFO, or whether multiple sessions may be active concurrently.

**Failure modes / counterexamples:**
- A single mutable “current subject” field shared across all projects causes one project to overwrite another's context.
- A session can silently switch subjects after it has started.
- Queue entries are treated as started sessions, making it impossible to distinguish waiting work from active work.
- A cross-subject comparison is implemented as an ordinary session with multiple active subjects, weakening the cardinality rule.
- A global lock is imposed without requirement support, unnecessarily preventing independent project work.

**Proposal:** Use project-scoped subject references and explicit queue entries. Enforce one active subject in each standard session at the session boundary. Define comparison sessions separately. Treat concurrency and queue ordering as explicit policy parameters, not inferred defaults.

**Preliminary verdict:** CONDITIONAL. The core intent is understandable, but identity, queue semantics, subject/project relationship, and concurrency semantics need specification.

**Proposed verification:** Create two projects with multiple queued subjects; start separate standard sessions; verify each session's single-subject binding; attempt subject switching after start; verify rejection or explicit new-session creation; test comparison session routing separately.

### SYS-027 — Pin session scope, baseline, methods, configuration, actors, start event

**Declaration:** A session must pin its scope, source baseline, method-pack versions, configuration, actors, and start event.

**Evidence:** W3C PROV-O distinguishes entities, activities, agents, generation, usage, derivation, attribution, association, and delegation. NASA requirements/configuration-management guidance treats baselines as identified configurations and expects changes to be evaluated and traceable. NIST AU-3 provides an analogous audit-record content model: event, time, location/source, outcome, and associated identities.

**Analysis:** A session needs a reproducible manifest, not just a session row with a timestamp. “Pin” should mean stable reference to exact revisions/identities and a retrievable manifest. Source identity, method identity, and configuration identity are different dimensions. A baseline can be immutable as a record while the external source later changes; drift detection is therefore a separate mechanism.

**Failure modes / counterexamples:**
- “Latest” source or method references change after session start.
- A URL is treated as an exact source revision.
- A method-pack name is recorded without its version or content identity.
- Actor fields store display names but not stable identities or effective delegation context.
- The start timestamp exists, but no atomic manifest records what was actually in force.

**Proposal:** Create a canonical session-start manifest and append-only start event. Pin exact source and method revisions, configuration identity, actors, and scope revision. If a source lacks a stable revision/fingerprint, mark that limitation explicitly.

**Preliminary verdict:** CONDITIONAL. The required pin dimensions are clear, but the semantics of identity, immutability, retrieval, and unavailable version metadata are not defined.

**Proposed verification:** Start a session, mutate a source/method/configuration reference, then retrieve the session manifest and prove the pinned values remain unchanged; verify source drift creates a separate event/status rather than silently updating the baseline.

### SYS-028 — Cross-subject comparison as a separate session

**Declaration:** Cross-subject comparison must be declared as a separate session with explicit source sets, comparison questions, and traceability.

**Evidence:** PROV-O supports provenance chains across entities, activities, and agents, including derivation and association. NASA traceability guidance requires bidirectional traceability between requirements, design, and verification artifacts; its change-management guidance expects impact assessment and review.

**Analysis:** Comparison is a distinct research activity, not merely a report that happens to mention two subjects. It requires a declared comparison question and source set for each subject. The comparison output should trace to the source entities and prior findings actually used. This requirement creates a deliberate exception to the one-subject cardinality of a standard session, so session type must be explicit.

**Failure modes / counterexamples:**
- A standard session silently imports another subject's sources.
- A comparison is generated from cached findings without exposing their origins.
- The comparison question is absent or changes after analysis without a scope-change event.
- The comparison set is incomplete but presented as representative of all subjects.
- Cross-subject findings are stored as facts belonging to one subject only.

**Proposal:** Require `CROSS_SUBJECT_COMPARISON` session type, explicit subject/source membership, comparison questions, and typed traceability links. Report missing source coverage and limitations.

**Preliminary verdict:** CONDITIONAL. The distinction is sound, but minimum source-set semantics, comparison cardinality, and provenance requirements need formalization.

**Proposed verification:** Attempt multi-subject input in a standard session; verify rejection. Create a comparison session with two or more subjects, explicit source sets and questions; verify every comparison claim traces to its supporting sources/findings.

### SYS-029 — No silent reuse of subject-specific findings

**Declaration:** Subject-specific findings must not be silently reused as facts in another session; reuse must be marked as a cited prior finding and revalidated for applicability.

**Evidence:** PROV-O models derivation and attribution, enabling an output to point to prior entities and responsible activities. NASA traceability guidance supports trace links from requirements to sources and verification artifacts.

**Analysis:** A prior finding is not automatically a fact about a new subject. Reuse must preserve the identity and context of the original finding, identify the new session, state why the finding may apply, and record the revalidation result. Revalidation should consider source/version differences, jurisdiction/domain, date, assumptions, scope, and method changes where relevant.

**Failure modes / counterexamples:**
- A cached answer is copied into a new subject without source attribution.
- A prior finding is cited, but its original scope or assumptions are omitted.
- Revalidation is inferred from a reviewer opening the old report.
- A finding from one jurisdiction, contract type, or version is treated as universal.
- A prior finding is updated in place, erasing what the original session concluded.

**Proposal:** Model reuse as a new activity that uses a prior finding entity, cites its original session and source lineage, records applicability criteria, and creates a new revalidation decision. Preserve the old finding unchanged.

**Preliminary verdict:** CONDITIONAL. The prohibition and required citation/revalidation are clear, but “applicability” criteria and decision authority remain unspecified.

**Proposed verification:** Seed a finding in subject A; attempt to surface it in subject B as a fact; verify the system requires a prior-finding reference and applicability record; verify failure or uncertainty remains visible when revalidation is inconclusive.

### SYS-030 — Explicit session lifecycle

**Declaration:** A session must have explicit start condition, pause/resume behavior, completion condition, cancellation behavior, and archival state.

**Evidence:** BPMN 2.0.2 provides a formal process-modeling vocabulary for events, activities, gateways, and subprocesses. NIST contingency guidance addresses defined recovery plans, roles, restoration priorities, and recovery to a known state. These are useful design references, not direct NCVES lifecycle requirements.

**Analysis:** A lifecycle is more than a status string. Each transition needs a trigger, guard, actor/authority, side effects, event record, and recovery semantics. Completion and archival must remain distinct. A paused session is intentionally suspended; an interrupted session may have suffered an unexpected stop and require reconciliation. Cancellation must state what happens to completed evidence and outstanding operations.

**Failure modes / counterexamples:**
- Any session can jump directly from draft to completed.
- Pause and interruption are treated as the same state despite different recovery requirements.
- Cancellation deletes or discards completed evidence.
- Archival implies acceptance or successful completion.
- Resume continues with changed sources/configuration without revalidation.

**Proposal:** Specify a state-transition table and separate execution state from archive/retention state. Define allowed transitions, guards, roles, event payloads, and terminal-state semantics.

**Preliminary verdict:** CONDITIONAL. Required lifecycle behaviors are named, but transition semantics and state boundaries are absent.

**Proposed verification:** Execute valid and invalid transition sequences; verify invalid transitions are rejected, every accepted transition creates an attributable event, cancellation preserves completed evidence, and archive state does not imply acceptance.

### SYS-031 — Preserve completed evidence and expose uncertain operations after interruption

**Declaration:** Session interruption must preserve completed evidence and identify incomplete or uncertain operations.

**Evidence:** NIST SP 800-34 Rev.1 recommends documenting recovery activities, responsible persons, start/completion times, problems, testing results, and lessons learned. NIST SP 800-53 CP-10/CP-10(2) provide recovery/reconstitution and transaction-recovery control references; the 2026 FedRAMP control guidance identifies the current 5.2.0 catalog context. These controls are context-specific, not automatically binding on NCVES.

**Analysis:** Recovery must restore a known, reconcilable session state. The system needs to distinguish committed outputs from work that may or may not have committed. If an operation is interrupted after an external side effect but before local confirmation, its outcome is unknown, not failed. Retrying blindly may duplicate work or evidence.

**Failure modes / counterexamples:**
- The session status is restored, but the evidence artifact was not.
- A partially written result is treated as complete.
- The same operation is retried and creates duplicate findings.
- A request times out after remote success and is incorrectly repeated.
- The recovery log omits actor, time, operation identity, or error context.

**Proposal:** Use checkpointed session manifests, durable evidence commits, stable operation IDs, idempotent retries where possible, and an explicit `OUTCOME_UNKNOWN` state requiring reconciliation. Preserve failed attempts and original evidence; corrections create linked new artifacts.

**Preliminary verdict:** CONDITIONAL. The requirement's intent is clear, but atomicity boundaries, checkpoint guarantees, retry policy, and reconciliation rules are not specified.

**Proposed verification:** Inject interruption before write, during write, after commit-before-acknowledgment, and during resume; verify committed evidence survives, partial evidence is not promoted, uncertain outcomes are surfaced, and retries do not duplicate committed results.

### SYS-032 — Scope changes through recorded event and impact assessment

**Declaration:** A session must support scope changes only through a recorded change event and impact assessment.

**Evidence:** NASA Systems Engineering Handbook §6.2.1.2.4 calls for evaluation of requirement changes and their impacts, review/approval cycles, and traceability. NASA configuration-management guidance treats baselines as identified configurations and requires controlled change/status accounting.

**Analysis:** A scope change can alter source selection, required items, method applicability, evidence sufficiency, completion criteria, and coverage. Recording only the new scope is inadequate: the system must preserve the previous revision and show the delta and impact. Whether every scope change needs owner approval is not resolved by this requirement alone and must follow the approved governance model.

**Failure modes / counterexamples:**
- Scope is edited in place, erasing the original session boundary.
- A new item is added after completion but the session remains complete without reassessment.
- Existing evidence is silently assumed to cover the new scope.
- A scope-change event exists but contains no affected-item/evidence analysis.
- A proposed change is treated as effective before authorization.

**Proposal:** Version scope snapshots; record change request, actor, rationale, delta, impact assessment, decision/authority, effective event, and resulting revalidation or new-session requirement. Preserve the prior scope.

**Preliminary verdict:** CONDITIONAL. The event and impact-assessment requirement is clear, but authority, approval threshold, impact taxonomy, and evidence invalidation rules are unspecified.

**Proposed verification:** Change scope after partial and full execution; verify old scope remains retrievable, the delta is recorded, affected work/evidence is identified, and completion cannot remain valid if the new scope introduces unresolved required items.

### SYS-033 — No false completion while required items remain unaccounted for

**Declaration:** The system must prevent a session from appearing complete while required in-scope items remain unaccounted for.

**Evidence:** NASA requirements management and traceability guidance supports explicit requirement inventories, bidirectional traceability, and status accounting. NIST AU-3 and AU-12 provide audit event/result recording references, but do not define NCVES coverage semantics.

**Analysis:** Completion must be computed from an authoritative in-scope inventory, not from the number of generated reports or a manually selected status. Each item must have a valid disposition and evidence/rationale. An unresolved, pending, blocked, or unknown item must prevent a completed state unless the approved model explicitly defines another authorized disposition. “Accounted for” is broader than “passed,” but it cannot mean merely “has a row.”

**Failure modes / counterexamples:**
- The report lists only completed items and omits the missing denominator.
- A session is marked complete while a required source unit has no item record.
- A failed or blocked item is counted as complete.
- An empty scope yields 100% completion.
- An item is silently removed during a scope edit.

**Proposal:** Reconcile the full pinned in-scope inventory against item dispositions and linked evidence before allowing completion. Expose total, resolved, unresolved, blocked, not-applicable, and excluded counts. Define the allowed disposition set and prohibit silent denominator changes.

**Preliminary verdict:** CONDITIONAL. The guardrail is clear, but the exact inventory authority and acceptable “accounted for” dispositions need definition.

**Proposed verification:** Remove one required item from the result set; create an item with no disposition; create a blocked item; submit an empty scope; and change scope after completion. Each must prevent or invalidate completion until reconciled under the approved rules.

### SYS-034 — User-declared exclusions with reason, authority, and visible coverage effect

**Declaration:** The user must be able to declare exclusions, and each exclusion must have a reason, authority, and visible effect on coverage reporting.

**Evidence:** NASA configuration management distinguishes an authorized waiver/deviation from an ordinary change and preserves status/history of proposed changes and waivers. NASA requirements traceability guidance supports maintaining traceability to the baseline. This is an analogy for controlled exceptions, not an assertion that NASA waiver rules govern NCVES.

**Analysis:** The phrase “declare exclusions” does not clarify whether the user is the requester, the authorizer, or both. “Authority” could mean the identity/role of the person declaring the exclusion, the policy granting permission, or a separate approving authority. The requirement also does not specify whether exclusions reduce the coverage denominator, remain in gross coverage, or affect completion eligibility.

This ambiguity is material: an unauthorized or poorly reported exclusion can make incomplete work appear complete. An exclusion should remain visible as an exclusion, not disappear from the inventory.

**Failure modes / counterexamples:**
- A user can exclude any required item without permission or review.
- A reason is recorded, but no authorizing identity or policy is captured.
- Excluded items vanish from the coverage report.
- Coverage rises because the denominator shrinks, with no disclosure.
- An exclusion is applied retroactively to erase an earlier failure.

**Proposal:** Separate exclusion request from authorization where the governance model requires it. Record target item(s), baseline/scope revision, reason, requester, authorizer/authority basis, decision, timestamp, and effect on completion/coverage. Report excluded counts and reasons alongside gross and adjusted coverage.

**Preliminary verdict:** UNDERSPECIFIED. The required fields and visibility are named, but authority semantics, approval policy, denominator treatment, and whether an exclusion can satisfy completion are not defined.

**Proposed verification:** Attempt an exclusion with no reason, no authority, an unauthorized actor, and a valid approved decision. Verify only the valid case changes coverage, and verify all exclusions remain visible in gross and adjusted reporting.

## 5. Cross-requirement conflicts and design risks

1. **SYS-026 versus SYS-028:** The one-subject rule applies to standard sessions; comparison sessions must be explicitly typed and separately scoped. Do not resolve the tension by silently weakening either requirement.
2. **SYS-030 versus SYS-031:** Pause, unexpected interruption, and recovery-required are not interchangeable. Lifecycle transitions need distinct semantics.
3. **SYS-030 versus archival:** Archival is a retention/access state, not evidence that research completed successfully or received acceptance.
4. **SYS-032 versus SYS-033:** Scope changes can alter the required inventory. A completion decision must be bound to a scope revision and recalculated or invalidated when that revision changes.
5. **SYS-034 versus SYS-033:** Exclusions must be explicit accounted-for dispositions, but must not be silently treated as satisfied work. The approved policy must define whether exclusions permit session completion and how coverage is presented.
6. **SYS-027 versus SYS-029:** A reused finding must preserve its original session/source/method lineage while creating a new revalidation activity in the receiving session.
7. **SYS-031 versus retry:** A timeout or interruption is not proof of failure. Unknown outcomes require reconciliation before non-idempotent retry.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Project/queue isolation | SYS-026 | Multiple projects and queued subjects remain independently addressable | One session changes another session's active subject |
| Session pinning | SYS-027 | Start event captures exact scope/source/method/config/actors | Mutable “latest” pointer silently changes pinned context |
| Comparison isolation | SYS-028 | Typed comparison session traces all subjects/sources/questions | Standard session silently accepts multiple active subjects |
| Finding reuse | SYS-029 | Prior finding is cited and applicability revalidated | Cached finding appears as a new subject fact without lineage |
| Lifecycle transitions | SYS-030 | Valid start/pause/resume/complete/cancel/archive transitions | Illegal transition or archive-as-acceptance |
| Interruption/recovery | SYS-031 | Restore known state with completed evidence preserved | Partial commit, duplicate retry, or unresolved operation hidden |
| Scope change | SYS-032 | New revision plus impact assessment and authorization context | In-place edit or missing impact analysis |
| Completion reconciliation | SYS-033 | All required items have valid dispositions | Missing, pending, blocked, or unknown item marked complete |
| Exclusion accounting | SYS-034 | Authorized exclusion visible in gross and adjusted coverage | Missing reason/authority or hidden denominator reduction |

A complete acceptance plan must add exact fixtures, runner/environment, operation IDs, raw outputs, expected results, and evidence retention rules before execution.

## 7. Research limitations and unresolved decisions

- No owner-approved definitions for Project, Subject, Session, Comparison Session, Queue Entry, or Scope Revision were found in the inspected inputs.
- No explicit cross-project or cross-session concurrency policy was established.
- No complete state-transition table or failure-recovery contract was found.
- No normative definition of source-baseline pinning, source drift, or method-pack identity was established in this requirement group.
- No exact rule was found for applicability revalidation of reused findings.
- No exact approval threshold or authority model for scope changes/exclusions was established.
- No formula or denominator policy for coverage reporting was established.
- External standards cited here do not automatically apply to all NCVES deployments.
- No code, executable tests, or runtime behavior were inspected in this research-only batch.

## 8. Decision record

**Decision:** Is the SYS-026–SYS-034 requirement group sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned contract/register declarations; roadmap mapping; W3C PROV-O provenance model; NASA systems engineering/configuration-management guidance; NIST contingency, recovery, and audit-record guidance; OMG BPMN process-modeling specification.

**Assumptions:** The system is intended to manage multiple research projects and subjects, with session-level provenance and resumable work. This is consistent with the declarations but does not resolve all operational semantics.

**Material risks:** Subject leakage between sessions; mutable baselines; false reproducibility; untraceable finding reuse; lifecycle-state confusion; loss/duplication after interruption; retroactive scope mutation; false completion; exclusion-driven coverage inflation.

**Counterevidence considered:** A single global active-subject lock would be simpler but is not required by SYS-026 and may unnecessarily serialize independent work. A generic status field is insufficient to express lifecycle guards and uncertain recovery. A flat evidence list is insufficient to express provenance and cross-subject derivation. A single adjusted coverage percentage can conceal exclusions.

**Alternative:** Use typed sessions and append-only event/provenance records, with a simpler relational implementation first. Do not introduce distributed services or autonomous orchestration solely to satisfy these requirements.

**Conditions to change verdict:** Owner-approved definitions and transition/authority policies; measurable pin/recovery/coverage semantics; testable acceptance criteria; evidence from implementation and execution; independent review when requested.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary and authoritative sources

- **S-01 — W3C PROV-O: The PROV Ontology.** https://www.w3.org/TR/prov-o/  
  Supports the entity/activity/agent model, usage/generation, derivation, attribution, association, delegation, collections and provenance bundles.
- **S-02 — W3C PROV-DM: The PROV Data Model.** https://www.w3.org/TR/prov-dm/  
  Supports provenance concepts and qualified relationships.
- **S-03 — NASA Systems Engineering Handbook.** https://science.nasa.gov/wp-content/uploads/2023/04/nasa_systems_engineering_handbook_0.pdf  
  §6.2.1.2.2–§6.2.1.2.4: requirements management, bidirectional traceability, and change-impact review; §6.5: configuration baselines and status accounting.
- **S-04 — NASA NPR 7123.1B, Systems Engineering Processes and Requirements (with Change 4).** https://nodis3.gsfc.nasa.gov/displayAll.cfm?Internal_ID=N_PR_7123_001B_&page_name=ALL  
  Supports formal baseline/change control, requirement compliance matrices, and change disposition records in NASA's own governance context.
- **S-05 — NIST SP 800-34 Rev.1, Contingency Planning Guide for Federal Information Systems.** https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-34r1.pdf  
  §5.9 event documentation supports recording actions, actors, times, problems, tests and recovery lessons.
- **S-06 — NIST SP 800-53 Rev.5 publication page.** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final  
  Official publication page; planning note identifies Release 5.2.0 issued 2025-08-27.
- **S-07 — FedRAMP 2026 consolidated Rev.5 control guidance.** https://www.fedramp.gov/2026/reference/rev5-control-guidance/  
  Current 5.2.0 control reference for CP-02, CP-10, AU-3/AU-11/AU-12 and related controls. FedRAMP-specific applicability; not a universal NCVES obligation.
- **S-08 — OMG Business Process Model and Notation (BPMN), Version 2.0.2.** https://www.omg.org/spec/BPMN/  
  Formal process vocabulary for modeling events, activities, gateways and process flows. It does not prescribe NCVES's session states.

### Applicability note

The standards and handbooks above provide models and control examples. They are not represented as legally binding on NCVES, and they do not supply owner decisions missing from the contract/register. Their applicability must be evaluated for the eventual deployment and jurisdiction.
