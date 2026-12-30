# NCVES PH-00 — Preliminary Research Review SYS-082…SYS-097

**Document ID:** NCVES-PH00-REVIEW-SYS082-SYS097-20261230
**Revision:** Rev0.1.0 DRAFT
**Date:** 2026-12-30
**Status:** PRELIMINARY ROW-LEVEL REVIEW / NOT ACCEPTED / NOT AUDITED / NOT TESTED
**Normative effect:** NONE
**Scope:** FND-008 Group 04 source slice SYS-082…SYS-097 only (16 requirements).
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Purpose, authority and boundaries

This review examines the next ordered Group 04 source slice from Research Batch 09. It does not close Group 04, approve any requirement or roadmap mapping, execute FND-008 acceptance tests, or authorize PH-05/PH-10 implementation.

Authority and input state:
- Engineering Mandate Rev0.7.1: APPROVED / ACTIVE.
- Continuous Execution Directive Rev0.1.0: APPROVED / ACTIVE / NON-NORMATIVE.
- System Contract Rev0.3.0: DRAFT working source; no normative promotion is implied.
- Requirements Register Rev0.1.0: DRAFT / candidate records only.
- Roadmap Rev1.2.0: DRAFT / OWNER REVIEW REQUIRED / non-normative.
- B09 report/matrix/session log: Rev0.1.0 DRAFT / non-normative.

Original B09 artifacts remain immutable. Review sources added here are supplemental review sources; they do not prove which sources the original researcher actually consulted.

## 2. Source lineage and baseline

The B09 report, evidence matrix and session log were fetched from the original NCVES and Documents B09 research branches and from both current working branches. All six copies matched exact Git blob SHA:
- B09 report: a2ef6e66bf8ec69bb10f95b20beaebee9286ab7e.
- B09 evidence matrix: 4a9b0a88766be3a061f31465054e6a1346733b94.
- B09 session log: aab95b4b65284e1c3a1e8d7f3406930ec9714277.

Pinned internal inputs:
- Contract Rev0.3.0: e6a0bf2f11ac32467db93595202566b9e96cc575.
- Requirements Register Rev0.1.0: 48ba9c818ce27ba001fef303e790782f726b39fe.
- Roadmap Rev1.2.0: dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7.

B09's original baseline is historical Roadmap Rev1.0.0 blob e908783993bedc1ef781f1721a6b0d036ea9d4ab. Current candidate alignment was checked separately against Rev1.2.0; the historical baseline is not rewritten.

## 3. Exact declaration and candidate mapping checks

- Exact declaration equality: 16/16 between Contract Rev0.3.0 §9.1–§9.2 and Requirements Register Rev0.1.0.
- Requirement IDs are unique and contiguous: SYS-082…SYS-097.
- All seven candidate WI IDs recorded in each row resolve as exact IDs in Roadmap Rev1.2.0: RM-NCVES-PH-05-WI-001…WI-005 and RM-NCVES-PH-10-WI-003, WI-006.
- Both candidate gate IDs resolve exactly: NCVES-GATE-04 and NCVES-GATE-07.
- Every register row repeats the same seven candidate WIs and the same two candidate gates. Exact membership is verified; semantic relevance and sufficiency of this repeated set are not. No candidate mapping is promoted or rewritten.

## 4. Source verification and provenance corrections

### 4.1 W3C SCXML

W3C SCXML is a Recommendation (1 September 2015) describing state-machine notation, states, events, transitions and guard conditions. It is a notation reference, not a requirement to use an SCXML runtime and not a complete NCVES state-machine policy.

### 4.2 NIST SP 800-53 version identity

B09 source S-02 cites “NIST SP 800-53 Rev.5” without a minor-release identifier. The official NIST publication page states that SP 800-53 Rev.5 was published in September 2020, includes updates through 10 December 2020, and separately identifies a minor Release 5.2.0 issued 27 August 2025. The 2026 FedRAMP Rev5 control guidance identifies its catalog as NIST SP 800-53 Revision 5.2.0, OSCAL 1.2.2, last modified 11 May 2026.

Therefore:
- “Rev.5” is preserved as the original B09 citation.
- “Rev.5, Release 5.2.0” is separately recorded as the verified 2026 review reference.
- The exact NIST release actually consulted by the original researcher is UNKNOWN.
- The 2026 FedRAMP catalog is not treated as proof of the original researcher's source version.
- FND-016 records the unresolved source-version attribution.

The NIST controls are control-design analogies in their stated organizational context, not universal NCVES obligations.

### 4.3 Missing PROV-O bibliography record

B09 SYS-083 cites PROV-O as evidence, but the B09 §9 source list contains no PROV-O record. The review source register adds the W3C PROV-O Recommendation as a supplemental review source and explicitly marks original researcher attribution UNKNOWN. This does not retroactively repair the original bibliography. FND-017 records the missing source-register record.

### 4.4 NASA verification/validation locator

B09 SYS-087 relies on NASA verification/validation definitions, while B09 §9 lists the NASA Systems Engineering Handbook with a §6.5 Configuration Management locator. The official NASA handbook's §2.4 and §5.3 provide the relevant verification/validation distinction. Those exact locators are added as supplemental review references; the original bibliography remains unchanged.

### 4.5 NASA status accounting and GAO independence

NASA SWE-083 status accounting guidance supports item-level configuration-status records and history, but is software-configuration guidance in NASA's context. GAO Government Auditing Standards 2024 Revision §§3.31–3.50 discuss threats to independence and safeguards in GAGAS audits. They are analogies, not automatic NCVES independence criteria. NIST AC-5 addresses separation of duties; it does not by itself prove auditor independence.

## 5. Row-level findings

### SYS-082 — Versioned state machine

**Declaration:** Status transitions MUST be defined by a versioned state machine.

SCXML supplies state/event/transition/guard notation. It does not define NCVES state vocabularies, per-entity/per-dimension transition matrices, state-machine authority, migration, compatibility, effective dates or historical interpretation rules.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Enumerate valid and invalid transitions by entity type and status dimension; version the model; verify old events remain interpretable after a version change.

### SYS-083 — Complete transition event record

**Declaration:** Every transition MUST record actor, timestamp, prior state, new state, reason, evidence and applicable rule.

NIST AU-3/AU-8 and NASA status accounting support event content, timestamps and status history. PROV-O offers a provenance vocabulary, but B09 did not include a PROV-O source-register record.

Open gaps: stable actor identity, delegated/on-behalf-of identity, timezone/granularity, event identity, exact evidence/rule revisions, causal links, correction/rejection events and event immutability.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Reconstruct human, service and delegated transitions from event records; test missing actor/time/prior-state/evidence/rule fields and stale references.

### SYS-084 — Reject and log invalid transitions

**Declaration:** Invalid transitions MUST be rejected and logged.

SCXML guards and NIST audit controls support guarded transitions and attributable event logging. They do not define NCVES atomicity, rejection-event schema, authorization semantics or state mutation guarantees.

Open gaps: atomic validate/commit/reject behavior; rejection reason and rule revision; no mutation on rejection; caller-visible authoritative outcome; retry/duplicate handling.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Invalid state, authority, evidence and stale-revision requests; prove state unchanged and rejection event retained.

### SYS-085 — Separate status dimensions

**Declaration:** Status dimensions MUST be tracked separately for source acquisition, extraction, semantic research, requirement clarification, scenario design, execution, Oracle, evidence, review and owner decision.

Contract §9.1 explicitly names the dimensions. NASA status accounting supports item-specific configuration status, but does not define NCVES entity/dimension applicability.

Open gaps: dimension schema, entity applicability, independence/overlap, required workflow combinations, propagation rules and dashboard aggregation.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Mixed status vectors across source, task, evidence and decision entities; prove no dimension silently overwrites another.

### SYS-086 — No inherited VERIFIED/ACCEPTED from related work

**Declaration:** A source item MUST NOT inherit VERIFIED or ACCEPTED merely because a related work item passed.

The contract separates source and work-item status; NASA configuration status accounting maintains status per configuration item. Neither defines NCVES's permitted explicit propagation rules.

Open gaps: typed relation semantics, target-specific evidence applicability, propagation authority, scope and audit event.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Pass a related task while source evidence is missing/stale; source status must remain unchanged unless a separately approved, target-specific transition is evidenced.

### SYS-087 — VERIFIED requires claim, method and evidence

**Declaration:** A task MUST NOT transition to VERIFIED without a defined claim, verification method and evidence.

NASA §2.4 and §5.3 distinguish verification of compliance with requirements from validation of intended use. The B09 report's §9 bibliography did not provide the exact NASA locator; this review supplies it.

Open gaps: claim identity/scope, method version, acceptance criterion, evidence sufficiency, result, reviewer and timestamp; distinction between administrative task completion, verification and validation.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Attempt VERIFIED with missing claim, missing method, stale evidence, mismatched revision or validation-only evidence.

### SYS-088 — INDEPENDENTLY_ACCEPTED requires independence assessment

**Declaration:** A task MUST NOT transition to INDEPENDENTLY_ACCEPTED without a reviewer record and declared independence assessment.

GAO GAGAS 2024 describes threats, safeguards and residual independence evaluation in audit engagements. NIST AC-5 addresses separation of duties. Neither provides an NCVES-specific independence policy.

Open gaps: threat taxonomy, self-review and self-interest tests, familiarity/undue influence, evidence access, safeguards, residual-risk threshold, decision authority and independence of the assessment itself. A separate account or role label is insufficient.

**Disposition:** UNDERSPECIFIED.
**Proposed verification:** Self-review, close collaboration, management influence, restricted evidence access, undeclared conflicts, ineffective safeguards and unacceptable residual threats.

### SYS-089 — Explicit Owner action against exact revision

**Declaration:** Owner acceptance MUST require an explicit owner action against an exact revision.

NASA configuration control and NIST audit-record patterns support attributable decisions against controlled records. They do not define NCVES Owner identity, delegation, signature, revocation or correction semantics.

Open gaps: authorized Owner identity, delegated authority, exact object/blob/commit binding, decision rationale, conditions, revocation and correction event.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Accept one exact revision, mutate the object, and prove acceptance does not transfer; test silence, PR merge and delegated action.

### SYS-090 — Append-only or tamper-evident and recoverable history

**Declaration:** Status history MUST be append-only or equivalently tamper-evident and recoverable.

NIST AU-9, AU-11 and AU-12 address protection, retention and generation of audit records. NASA status accounting supports current/historical configuration status. Neither proves WORM custody, independent custody, cryptographic integrity or recovery objectives for NCVES.

Open gaps: retention period, backup/restore objectives, integrity verification, access separation, correction events, long-term retrieval, ordering and recovery testing.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Unauthorized edit/delete, event reorder, partial restore, schema migration, corrupted archive and long-term retrieval.

### SYS-091 — Aggregate transparency

**Declaration:** Every aggregate MUST expose numerator, denominator, inclusion/exclusion rules and source records.

The contract and PH-05-WI-003 candidate establish the required outcome. NIST audit guidance supports event traceability but does not define NCVES metric semantics.

Open gaps: metric registry, query/version identity, counting unit, deduplication, snapshot cutoff, excluded-item authority and recomputation oracle.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Recompute aggregates independently from pinned records and filters; test hidden exclusions and duplicate IDs.

### SYS-092 — Separate dashboard progress states

**Declaration:** The dashboard MUST expose identified, unclassified, researched, verified, validated, independently reviewed, owner-accepted, blocked, at-risk, deferred, unknown and not-applicable items separately.

Contract §9.2 and PH-10-WI-003 candidate identify the categories. NASA status accounting supports item-level state visibility.

Open gaps: counting unit, overlap rules, per-dimension versus per-item totals, category definitions and handling of state transitions across dimensions.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Construct overlapping status dimensions and verify counts neither collapse distinct states nor double-count without disclosure.

### SYS-093 — Surface unresolved questions and exceptions

**Declaration:** The dashboard MUST show unresolved questions, missing/stale evidence, broken links, source drift, open risks and overdue decisions.

Contract §9.2 and PH-05-WI-002 candidate support visibility. NASA status accounting supports discrepancy/change tracking.

Open gaps: detection rules, freshness windows, severity, owner, age, due-date/trigger semantics, source-to-impact links and disposition lifecycle.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Inject each exception class and prove it is visible with ID, owner, age/severity, source link and disposition.

### SYS-094 — No single overall percentage as sole completion representation

**Declaration:** The system MUST NOT use one overall percentage as the sole representation of completion.

The contract's prohibition is clear. A percentage can remain supplemental only when its denominator and inclusion rules are visible and it is accompanied by status dimensions and exceptions.

Open gaps: mandatory minimum dashboard views, dimension-specific completion, threshold semantics and aggregation rules.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Compare two projects with equal percentages but different blocker, Oracle, review and Owner-acceptance states; the dashboard must expose the difference.

### SYS-095 — Unknown and blocked remain visible and counted

**Declaration:** Unknown and blocked items MUST remain visible and MUST NOT be silently excluded from completion calculations.

Contract §9.1 distinguishes UNKNOWN from BLOCKED; §9.2 requires visibility and prohibits silent exclusion. NIST audit controls support traceable event records but do not decide NCVES denominators.

Open gaps: gross versus adjusted denominator, authorized exclusion criteria, overlap with deferred/NA states, and alignment with SYS-062.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Hide/filter attempts, unknown-to-NA relabeling, blocked-item denominator manipulation and explicit authorized exclusions.

### SYS-096 — Dashboard projection reconciliation

**Declaration:** Every dashboard projection MUST reconcile to underlying records and provide drill-down to IDs.

PH-05-WI-005 candidate and NASA status accounting support projection-to-record traceability.

Open gaps: atomic snapshot, query/filter identity, cache freshness, reconciliation tolerance, duplicate handling, drill-down completeness and source record version.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Reconcile a fixed snapshot independently; mutate source records during projection; test stale cache and mismatched drill-down IDs.

### SYS-097 — Reproducible report snapshot

**Declaration:** Report generation MUST identify exact time, source baseline, state snapshot and method versions represented.

NIST AU-3/AU-8 and NASA configuration management support event content, time and baseline identity. They do not define the NCVES report manifest, atomic snapshot or template/query versioning.

Open gaps: timezone, source baseline identity, event cutoff, state-machine/method versions, template/query/schema versions, atomicity and output digest.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Generate a report, mutate source/state/method, and verify the original report still resolves to its exact snapshot and method set.

## 6. Cross-row risks and interactions

1. SYS-082/083/084/090: state-machine version, transition events, rejection events and history integrity must share consistent version and event semantics.
2. SYS-085/086/087: separate status dimensions and no implicit inheritance are prerequisites for trustworthy VERIFIED.
3. SYS-088/089: independent acceptance and Owner acceptance are separate decisions with different authorities.
4. SYS-091/092/094/095: aggregates, dashboard categories, no-single-percentage and unknown/blocked accounting must share a consistent denominator model.
5. SYS-096/097: dashboard reconciliation and report reproducibility require compatible snapshot/query/baseline identities.
6. SYS-090/097: a report's snapshot must remain retrievable under the history retention/recovery policy.

## 7. Finding-register impact

- FND-003 is extended to SYS-082…SYS-097: B09 pins historical Roadmap Rev1.0.0; current candidate membership is checked against Rev1.2.0.
- FND-014 is extended to B09: original bibliography lacks per-source access dates and exact claim-level locators; the review source register supplements it without changing B09.
- FND-016 records NIST SP 800-53 version ambiguity: original source attribution between generic Rev.5 and Release 5.2.0 is UNKNOWN.
- FND-017 records that B09 SYS-083 cites PROV-O without a corresponding source-register entry.
- No existing Owner decision, requirement status, gate status or roadmap mapping is changed.

## 8. Verification and limitations

- Exact declarations: 16/16.
- Candidate WI membership: 7/7 exact IDs resolve in Roadmap Rev1.2.0.
- Candidate gate membership: 2/2 exact IDs resolve in Roadmap Rev1.2.0.
- Source records: review sources include exact dates/locators and distinguish original source attribution from supplemental review references.
- No executable state-machine, audit-event, dashboard, report or FND-008 acceptance tests were run.
- No code, runtime behavior, implementation, Independent Audit or Owner acceptance is claimed.

## 9. Decision

**Review verdict:** 15 rows CONDITIONAL / UNDERSPECIFIED; SYS-088 UNDERSPECIFIED.
**Package status:** PRELIMINARY ROW-LEVEL REVIEW COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.
**Group 04 status:** IN PROGRESS. SYS-076…SYS-097 have preliminary review coverage (22/25); SYS-098…SYS-100 remain outstanding.
**FND-008 status:** DRAFT / NOT EXECUTED.
**PH-00 status:** ENGINEERING IN PROGRESS / NOT ACCEPTED. GATE-00 OPEN. PH-01 NOT AUTHORIZED.

**End of Research Review SYS-082…SYS-097 Rev0.1.0 DRAFT.**
