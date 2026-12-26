# NCVES FND-008 Batch007 — SYS-151–SYS-171 Adversarial Acceptance and Oracle Challenge

**Artifact ID:** NCVES-FND008-B007-SYS151-171-ADV-CHALLENGE-001  
**Revision:** 0.1.0  
**Status:** DRAFT / ENGINEERING RESEARCH / NOT EXECUTED  
**Date:** 2026-12-26  
**Scope:** NCVES-SYS-151 through NCVES-SYS-171 (21 records)  
**Workstream:** PH-00 / Layer 00 / FND-008 global quality review / Batch007

## 1. Executive verdict

**Primary verdict: INSUFFICIENT EVIDENCE.**

The Rev0.1.2 acceptance/oracle design is a useful decomposition baseline, but it is not yet a complete, measurable, independently executable acceptance specification. The adversarial challenge identifies unresolved policy inputs, incomplete test denominators, potential Oracle common-mode failures, and legal/operational applicability decisions. These are not test failures: no FND-008 execution or SUT test was performed.

The 21 SYS records remain **DRAFT / PROPOSED ONLY**. No criterion, WI mapping, Owner role, risk rating, applicability value, legal interpretation, or verification result is approved by this report.

## 2. Authoritative baseline and scope boundary

| Source | Revision / identity | Exact Git blob |
|---|---|---|
| Engineering Mandate | Rev0.6.0 DRAFT | `97164e63c4e3da160e917a7ad3d03955699b2489` |
| Universal System Contract | Rev0.3.0 working source | `e6a0bf2f11ac32467db93595202566b9e96cc575` |
| System Requirements Register | Rev0.1.0 DRAFT | `48ba9c818ce27ba001fef303e790782f726b39fe` |
| Contract Traceability | Rev0.3.0 | `05ba18d3297d5ca7704c451868cb8a361de22b81` |
| Foundation Acceptance Tests | Rev0.1.0 DRAFT; FND-008 | `ae4100b1cfd102d2f6bf0ac1b3d493ab42ccf075` |
| Roadmap in NCVES branch | ROADMAP.md declares Rev1.0.0; mandate selects Documents Rev1.2.0 as working sequence | `e908783993bedc1ef781f1721a6b0d036ea9d4ab` |
| Prior acceptance/oracle matrix | Rev0.1.2 DRAFT | `21fcea5913081ab96b8acf05cfac19e62c5ecfbd` |
| Prior acceptance/oracle report | Rev0.1.2 DRAFT | `2749c425993baf70a01b9a381fbc379147b217e1` |

Mandate Rev0.6.0 §45 separates (A) 38 PH-00 phase-mapped candidate requirements from (B) 310 global FND-008 quality-review records. SYS-151–SYS-171 are outside the 38 direct PH-00 set but inside the 310 global review. This package therefore performs requirement-quality research only. It does not implement PH-11, close GATE-10, authorize PH-01, or execute FND-008.

The mandate and selected Roadmap Rev1.2.0 remain DRAFT / Owner review required / normative effect none as recorded in the mandate. The NCVES branch ROADMAP.md still declares Rev1.0.0; this configuration discrepancy remains open and is not silently resolved here.

## 3. Method

Each of the 21 records was challenged against eight failure classes:

1. **Boundary and scope bypass:** stale approvals, scope drift, missing inputs, unapproved exceptions.
2. **False-positive acceptance:** a status says PASS although a required control is absent or stale.
3. **False-negative / overblocking:** a narrow risk or restriction disables unrelated work.
4. **Lifecycle failure:** expiry, revocation, deletion, recovery, duplicate and change events are not handled.
5. **Oracle common mode:** expected results, fixtures, policy tables, inventories or digests share the same source or implementation defect as the SUT.
6. **Coverage illusion:** undefined denominators, omitted object classes, untested paths or unjustified exclusions.
7. **Authority failure:** an implementer, model, scanner or reviewer performs an Owner/legal decision it is not authorized to make.
8. **Applicability failure:** public availability, sensitivity, privacy, IP, jurisdiction or processor facts are inferred rather than established.

The review was a source-and-design challenge. It did not execute attacks, tests, scanners, legal review, or production controls.

## 4. Row-level adversarial challenge

The complete 21-row challenge ledger is in `research/PH00/NCVES_SYS288_BATCH007_SYS151_SYS171_ADVERSARIAL_CHALLENGE_MATRIX_Rev0.1.0_DRAFT.csv`. The following findings summarize the decisive challenge for each requirement.

### SYS-151 — Risk gate and waiver lifecycle

**Challenge:** a waiver may be reused after the baseline changes, remain active after expiry, or unlock unrelated scope. Conversely, a high-impact issue may block more scope than it affects.

**Required refinement:** bind the decision to exact baseline, affected scope, policy revision, expiry/review trigger and compensating controls; define invalidation and reopening transitions. Numeric/severity boundaries and authority must come from an approved Owner policy. Until then the threshold oracle is not established.

**Disposition:** OWNER_POLICY_AND_GATE_MODEL_REQUIRED.

### SYS-152 — Incident, defect and corrective-action lifecycle

**Challenge:** an incident can be closed while evidence is orphaned, a duplicate hides a distinct event, or a corrective action has not demonstrated effectiveness.

**Required refinement:** define record types and lifecycle transitions, duplicate/split semantics, mandatory graph links, escalation timing and an objective effectiveness observation window. Keep the expected graph independently maintained; do not derive it solely from the same persistence store being tested.

**Disposition:** LIFECYCLE_AND_EFFECTIVENESS_POLICY_REQUIRED.

### SYS-153 — Threat-model completeness

**Challenge:** a threat model can appear complete while its architecture diagram, connector list or author omitted the same asset or trust boundary.

**Required refinement:** reconcile against separately obtained component, identity, connector, data-store, ingress/egress and runtime inventories. Define in-scope boundary, exclusion rationale and change-triggered refresh. A model reviewed only against its own source diagram is not an independent completeness oracle.

**Disposition:** INDEPENDENT_INVENTORY_AND_OWNER_BOUNDARY_REQUIRED.

### SYS-154 — Security/privacy requirements before sensitive processing

**Challenge:** the trigger “sensitive real-world data” is undefined, and an approval may be reused for a different source, purpose or destination.

**Required refinement:** bind the approval to source revision, purpose, destination/service, processor and policy revision. Unknown classification blocks processing. Keep the relationship with SYS-163 explicit: SYS-163 is the broader pre-ingestion classification obligation; SYS-154 requires the applicable security/privacy control set before processing sensitive real-world data. Define the trigger and approving authority.

**Disposition:** OWNER_CLASSIFICATION_AND_TRIGGER_REQUIRED.

### SYS-155 — Least privilege and default deny

**Challenge:** wildcard grants, inherited roles, service identities, cached sessions, delegation or emergency access may bypass a simple role/action table. Revocation may be delayed.

**Required refinement:** define the permission vocabulary and full decision dimensions (identity class, role, action, object, context, session), service identities, delegation, break-glass and maximum revocation latency. Expected authorization decisions must be independently specified, not copied from enforcement code.

**Disposition:** OWNER_ROLE_POLICY_REQUIRED.

### SYS-156 — Secret handling

**Challenge:** a scanner can miss encoded, transformed or novel secrets; a clean scan may be misrepresented as proof that no secret exists. Redaction may leave active credentials or derivative copies.

**Required refinement:** define secret classes, artifact surfaces, transformation coverage, exception expiry, revocation/rotation and downstream artifact review. Use synthetic canaries only. State coverage bounds and residual false-negative risk; do not claim universal absence based on scanner output.

**Disposition:** SECRET_TAXONOMY_AND_COVERAGE_REQUIRED.

### SYS-157 — Authentication, authorization and session testing

**Challenge:** successful authentication can be mistaken for authorization. A matrix may omit identity types, protected objects, role downgrade, stale sessions or revocation cases.

**Required refinement:** freeze the test denominator and policy revision; enumerate identity × role × action × object × context × session state; justify any risk-based reduction; define session state transitions and measurable revocation bound. The policy oracle must be independent of the implementation.

**Disposition:** OWNER_IDENTITY_AND_SESSION_POLICY_REQUIRED.

### SYS-158 — Evidence/status/history integrity

**Challenge:** evidence bytes, digest reference, status event or history order may be changed while a dashboard still displays PASS. If the expected digest and tested evidence live under the same mutable trust root, coordinated rewriting can remain self-consistent.

**Required refinement:** define the trusted baseline, independent custodian or trust root, append-only/tamper-evident mechanism, status invalidation and restore behavior. Git blob/commit integrity is not WORM, independent custody or proof of an external trust root.

**Disposition:** TRUST_ROOT_AND_CUSTODY_DECISION_REQUIRED.

### SYS-159 — Untrusted content and embedded instructions

**Challenge:** retrieved text or model-generated content may alter scope, induce a tool action, or lose its untrusted label during summarization, extraction or multi-hop handoff.

**Required refinement:** preserve provenance labels through transformations; compare actions to the original user-authorized scope; define action allowlists, permission checks, confirmation boundaries and a versioned adversarial fixture corpus. A model judge or classifier evaluating the same model output is not an independent Oracle. No finite fixture set proves universal prompt-injection resistance.

**Disposition:** POLICY_AND_ADVERSARIAL_CORPUS_REQUIRED.

### SYS-160 — Dependency, extension, parser and connector inventory

**Challenge:** transitive, optional, dynamically loaded, build-time, development/test and connector components may be omitted. Vulnerability data may be stale.

**Required refinement:** define inventory scope by lifecycle, reconcile build and runtime views, record exclusions, pin component identities and record vulnerability-source freshness and disposition. An SBOM generated from a build graph and checked only against that same graph may share omissions.

**Disposition:** SCOPE_AND_FRESHNESS_POLICY_REQUIRED.

### SYS-161 — Risk-based security testing

**Challenge:** “proportionate to risk” can become an escape hatch for excluding difficult tests, while a green scanner is treated as complete security evidence.

**Required refinement:** approve risk tiers, test classes per tier, component/control coverage denominator, exclusion rationale, findings disposition and retest rules. Scanner output is one evidence input, not the verdict.

**Disposition:** SECURITY_TEST_POLICY_REQUIRED.

### SYS-162 — Incident response

**Challenge:** a written procedure may omit detection, triage, evidence preservation, escalation, notification, recovery authorization or post-incident learning. Legal notification timelines are context-dependent.

**Required refinement:** define incident taxonomy, severity thresholds, internal escalation clocks, authority and tabletop acceptance criteria. Keep external notification duties conditional on qualified review of jurisdiction, contract and incident type.

**Disposition:** INCIDENT_AUTHORITY_AND_JURISDICTION_REVIEW_REQUIRED.

### SYS-163 — Data classification before ingestion

**Challenge:** public availability may be mistaken for unrestricted use; mixed-content sources may contain personal, confidential, contractual or IP-restricted material not captured by a single source-level label.

**Required refinement:** approve taxonomy, precedence, mixed-content/field-level handling, UNKNOWN quarantine, reviewer authority and separate dimensions for sensitivity, confidentiality, personal data and IP/licensing. Automated classification cannot decide ambiguous legal/IP status.

**Disposition:** CLASSIFICATION_TAXONOMY_AND_HUMAN_REVIEW_REQUIRED.

### SYS-164 — Public disclosure approval

**Challenge:** the artifact approved may differ from the artifact published. A mutable branch, generated file, release asset or repository history may expose content not included in the approval.

**Required refinement:** bind approval to exact tree/commit and all release artifacts; re-check immediately before publication; define disclosure authority, artifact set and public-history policy. Scanning supplements but does not replace authorization.

**Disposition:** DISCLOSURE_AUTHORITY_AND_ARTIFACT_SCOPE_REQUIRED.

### SYS-165 — Restricted data and unapproved services

**Challenge:** data may leave through an alternate connector, telemetry, logs or support path. Provider terms, model, region, subprocessors or retention settings may change after approval.

**Required refinement:** maintain an authoritative approved-service registry; bind each transfer to data class, exact destination, purpose, provider/terms revision, subprocessors and processing settings; define change triggers and fail-closed egress enforcement. A gateway and policy engine using the same stale registry share a common-mode risk.

**Disposition:** SERVICE_REGISTRY_AND_EGRESS_CONTROL_REQUIRED.

### SYS-166 — Data minimization

**Challenge:** optional fields, derived metadata or telemetry may be collected without necessity; a changed purpose may silently expand prior permission.

**Required refinement:** define purpose taxonomy and a separately approved field-level necessity matrix; compare actual collected data against it; specify minimization point and reapproval triggers. No universal minimization ratio is defensible across different research purposes.

**Disposition:** OWNER_PURPOSE_AND_NECESSITY_POLICY_REQUIRED.

### SYS-167 — Retention and deletion periods

**Challenge:** the retention clock may start at collection, last access, project closure or source expiry; backups, logs, exports and derived content may outlive the schedule.

**Required refinement:** specify per-object-class trigger, period, disposal method, responsible role, legal-hold path and backup/export lifecycle. The scheduler and dashboard must not rely solely on the same incomplete object inventory.

**Disposition:** RETENTION_SCHEDULE_AND_HOLD_AUTHORITY_REQUIRED.

### SYS-168 — Deletion propagation

**Challenge:** deleted data may reappear after backup restore, cache refresh, export re-import or processor recovery. An incomplete inventory cannot prove that all copies are gone.

**Required refinement:** define copy inventory, tombstone propagation, retries/escalation, processor evidence, backup expiry and restore suppression. Report exact technical/legal limitations and time bounds; do not claim immediate universal erasure.

**Disposition:** DELETION_MODEL_AND_PROCESSOR_EVIDENCE_REQUIRED.

### SYS-169 — License and provenance records

**Challenge:** extracted, translated, summarized or generated derivatives may lose source/license lineage. Unknown license metadata may be treated as permission.

**Required refinement:** define derivative provenance links, exact source/license revision, acquisition metadata, rights-holder/attribution fields and permitted-use decision. SPDX is a metadata vocabulary, not a legal opinion; model-generated license classification is not an authoritative rights oracle.

**Disposition:** PROVENANCE_SCHEMA_AND_IP_AUTHORITY_REQUIRED.

### SYS-170 — License compatibility and redistribution

**Challenge:** a transitive dependency may impose obligations incompatible with the intended distribution or linking model; notices, source obligations or attribution may be omitted.

**Required refinement:** define distribution model, exact direct/transitive inventory, license evidence, qualified legal/IP review authority and exception path. Machine scanners are triage tools, not final compatibility oracles.

**Disposition:** DISTRIBUTION_MODEL_AND_QUALIFIED_REVIEW_REQUIRED.

### SYS-171 — Data residency and processor obligations

**Challenge:** storage region may be mistaken for complete data residency while backups, logs, telemetry, support access, subprocessors or cross-border routes operate elsewhere.

**Required refinement:** map all storage and access paths, processors and subprocessors, data classes and transfer routes. Separate observed technical configuration from legal applicability conclusions; provider region metadata alone is insufficient.

**Disposition:** DEPLOYMENT_FACTS_AND_QUALIFIED_LEGAL_REVIEW_REQUIRED.

## 5. Cross-cutting findings

### FND-008 completeness is still open

The FND-008 pass criterion requires each of the 310 records to address atomicity, origin, accountable owner, priority, risk/criticality, applicability, verification method, measurable acceptance criterion, validation method where applicable, rationale and change-history disposition.

Live Register inspection for SYS-151–SYS-171 confirms:
- accountable owner role: `PENDING_OWNER_ASSIGNMENT` for 21/21;
- priority: `UNASSESSED` for 21/21;
- risk/criticality: `UNASSESSED` for 21/21;
- applicability: `UNASSESSED` for 21/21;
- acceptance criterion: `PENDING_DECOMPOSITION` for 21/21 in the source register;
- validation method: `PENDING_VALIDATION_PLAN` for 21/21;
- change-history reference: `PENDING_CHANGE_CONTROL_RECORD` for 21/21;
- attribute assessment: `INCOMPLETE_DRAFT` for 21/21;
- origin: separately tracked and remains `UNKNOWN / NOT ESTABLISHED` in the current origin-lineage work.

The new acceptance/oracle matrix is a research proposal. It does not fill or approve those source Register fields. Therefore the 21-row acceptance/oracle design alone cannot satisfy FND-008.

### Traceability is not semantic ownership

The pinned Register and Contract Traceability map every SYS-151–SYS-171 row to all six PH-11 work items and GATE-10 as `PROPOSED_CANDIDATE`, with a note that mappings were derived from section-level scope and WI titles and require semantic Owner/Auditor review. This uniform list is not proof that each WI implements or verifies each obligation.

The row-level Rev0.1.2 matrix is a more discriminating proposed analysis, but its assignments also remain unapproved. Dedicated WI gaps identified above must not be hidden by repeating the six-item candidate list.

### Oracle independence must be tested, not named

For each Oracle proposal, record:
- the authority for the expected result;
- who controls the expected-result source and fixture;
- whether the SUT, policy engine, scanner, inventory generator or report projector shares code/data with the Oracle;
- how independent read-back is obtained;
- what mutation or common-mode failure could fool both;
- the residual limit if no genuinely independent source exists.

An “independent reviewer” label does not by itself establish organizational or technical independence. A human reviewer may provide a separate judgment, but their competence, conflict-of-interest and source independence still need evidence.

### Scope and jurisdiction remain conditional

SYS-162, SYS-163, SYS-167–SYS-171 depend on deployment facts, contract terms, applicable jurisdictions and qualified privacy/IP/legal judgment. No universal legal result is inferred. Public accessibility does not establish permission to reuse, disclose or redistribute.

### Roadmap configuration discrepancy remains open

Mandate Rev0.6.0 selects Documents Roadmap Rev1.2.0 as the working sequence while the NCVES branch `ROADMAP.md` declares Rev1.0.0. This package records but does not resolve that discrepancy.

## 6. Required next engineering actions inside Batch007

1. Preserve this challenge ledger as a separate draft; do not overwrite Rev0.1.2.
2. Revise acceptance criteria only where the challenge demonstrates ambiguity, unbounded claims or missing lifecycle behavior. Keep Owner-controlled values as explicit inputs, not invented defaults.
3. For each SYS row, add an Oracle independence declaration and common-mode challenge. Where independence cannot be established, retain `ORACLE NOT ESTABLISHED / NOT VERIFIED`.
4. Continue the FND-008 attribute review: origin, owner, priority, risk/criticality, applicability, rationale and change history. Do not mark the row complete merely because acceptance criteria were drafted.
5. Reconcile the candidate WI/gate relations by relationship type; no Owner approval is implied.
6. Keep Batch007 open until all SYS-151–SYS-175 records in the group have completed the required quality dimensions. This package covers SYS-151–SYS-171 only; SYS-172–SYS-175 remain outstanding for Batch007.
7. Do not execute FND-008 or claim PH-11/GATE-10 completion. Execution requires the approved procedure, pinned fixtures, expected-result authority, environment and evidence bindings.

## 7. Status

| Item | Status |
|---|---|
| SYS-151–SYS-171 adversarial design challenge | ENGINEERING RESEARCH COMPLETED FOR THIS PACKAGE |
| Challenge matrix/report | DRAFT / PROPOSED ONLY |
| Acceptance/oracle criteria | NEEDS REVISION / OWNER INPUT |
| Oracle independence | NOT ESTABLISHED FOR EXECUTION |
| FND-008 test execution | NOT EXECUTED |
| Batch007 | OPEN / INCOMPLETE_DRAFT |
| PH-00 | ENGINEERING IN PROGRESS / NOT ACCEPTED |
| GATE-00 | OPEN |
| Independent audit | NOT STARTED |
| PH-01 | NOT AUTHORIZED |
| PH-11 / GATE-10 | NOT IMPLEMENTED / NOT VERIFIED / NOT ACCEPTED |

No Contract, Register, Traceability, Roadmap, Mandate or Owner Decision was modified. No test, CI, security scan, SBOM, legal review, independent audit or acceptance is claimed.

## 8. Provenance and synchronization

Source baseline and artifact identities are listed in §2. The challenge matrix and report are synchronized to the NCVES and Documents working branches; the session log and synchronization manifest record this package. Exact file content and Git blob SHA equality must be read back from both repositories before this package is reported as persisted.

---

**End of draft.**
