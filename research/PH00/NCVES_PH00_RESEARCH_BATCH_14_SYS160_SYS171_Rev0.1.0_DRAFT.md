# NCVES PH-00 Research Batch 14 — SYS-160 through SYS-171

**Document ID:** NCVES-PH00-RESEARCH-B14-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group14-sys160-sys171-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-160 through NCVES-SYS-171 (12 requirements)

## 1. Executive conclusion

This group defines software supply-chain inventory, security testing, incident response, data classification, public disclosure controls, data minimization, retention/deletion, licensing/provenance and data residency/processor review.

Dependencies, extensions, parsers and connectors must be inventoried as part of the actual delivered system, not merely from declared package files. The inventory should include component identity, version, supplier, source, hash where available, direct/transitive dependency relationships, license, SBOM generation tool/context, vulnerability status, maintenance/EOL status, connector permissions and data flows. The inventory must be reconciled to the final build/package; a manifest generated from source metadata alone may omit bundled or runtime components.

Security testing must combine dependency analysis, static/dynamic checks where applicable, access-control testing and abuse-case testing proportionate to risk. A scanner result is not a security verdict by itself. Coverage, tool/version, target artifact, exclusions, false positives, unresolved findings and remediation status must be recorded.

Security incidents need predefined containment, evidence preservation, notification/escalation, recovery and post-incident review procedures. Notification duties depend on jurisdiction, contract, data category and incident type; the system should not invent a universal deadline. The response record must identify decision authority and affected scope.

Data classification must occur before ingestion and cover sensitivity, confidentiality, personal data, contractual restrictions and IP status. Public repositories may contain only material approved for public disclosure. Personal, confidential, customer, proprietary or restricted content must not be uploaded to a public repository or an unapproved model/service. Collection must be limited to what is necessary for the declared purpose.

Retention and deletion periods must be defined separately for source content, derived content, logs, backups and exports. Deletion must account for replicas, caches, exports, backups and connected processors where technically and legally applicable, and disclose limitations. A request to delete a primary record does not prove that copies in backups, processor systems or exported packages have been removed.

License and provenance records must cover source materials, datasets, dependencies and generated artifacts. License identifiers/expressions improve machine-readable inventory but do not decide compatibility or satisfy all obligations. Before release bundling, review the actual license text and applicable obligations, including notices, attribution, source-disclosure conditions, patent terms, redistribution, derivative-work rules, data terms and contractual restrictions. The project's existing no-GPL/AGPL constraint must remain an explicit license-policy exclusion unless the owner changes it through a recorded decision.

Data residency, cross-border transfers and processor obligations must be assessed when relevant. “Location” includes more than the primary server: storage, processing, backups, telemetry, support access, subprocessors and onward transfers may matter. Applicability depends on data categories, controller/processor roles, jurisdictions, contracts and deployment architecture.

**Requirement-level preliminary verdicts**
- SYS-160: CONDITIONAL
- SYS-161: CONDITIONAL
- SYS-162: CONDITIONAL
- SYS-163: CONDITIONAL
- SYS-164: CONDITIONAL
- SYS-165: CONDITIONAL
- SYS-166: CONDITIONAL
- SYS-167: CONDITIONAL
- SYS-168: CONDITIONAL
- SYS-169: CONDITIONAL
- SYS-170: CONDITIONAL
- SYS-171: CONDITIONAL

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §13.2–§13.3.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-160–SYS-171.
- Roadmap at Batch 13 intake, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, PH-11 work items.
- PH-00 research batches 01–13, retained in the source branch history.

### 2.2 Research questions

- RQ-01: What constitutes a complete inventory of dependencies, extensions, parsers and connectors?
- RQ-02: What security tests are required across components, access controls and abuse cases?
- RQ-03: What incident-response lifecycle and evidence records are required?
- RQ-04: What data classification and public-disclosure controls precede ingestion and publication?
- RQ-05: How should data minimization, retention, deletion and processor deletion be represented?
- RQ-06: What provenance/license records are needed for source materials, datasets, dependencies and generated artifacts?
- RQ-07: How should license compatibility and redistribution be approved before release?
- RQ-08: When are data residency, cross-border transfer and processor obligations relevant?

### 2.3 Research method and sources

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-11 dependency, security, privacy, licensing and incident-response work items;
- NIST SP 800-161 Rev.1 Cybersecurity Supply Chain Risk Management;
- NIST SP 800-218 Secure Software Development Framework;
- CISA 2026 Minimum Elements for a Software Bill of Materials, with the published 2025 CISA SBOM minimum-elements document used for detailed field definitions where available;
- CycloneDX SBOM guidance;
- SPDX 3.0.1 license-expression specification;
- SLSA build provenance v1.2;
- NIST Privacy Framework 1.1;
- GDPR Articles 5 and 44–49 as a jurisdiction-specific example, not a universal rule.

The 2026 CISA SBOM update is joint government guidance, not a universal legal obligation. NIST frameworks are guidance in their stated contexts. GDPR provisions apply only where the relevant territorial/material scope is met. SPDX expressions describe licensing terms; they do not replace legal compatibility review.

### 2.4 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/legal review.
- UNKNOWN: not established by the available source material.

No SBOM generation, vulnerability scan, security test, privacy assessment, license audit, data deletion or cross-border transfer assessment was executed in this research batch.

## 3. Supply-chain, privacy and licensing model

### 3.1 Component and connector inventory

Inventory at least:
- first-party and third-party components;
- direct and transitive dependencies;
- extensions/plugins;
- parsers and document-processing engines;
- connectors and external services;
- build-time and runtime dependencies;
- AI models/services and their tool integrations where in scope.

For each component, record name, supplier/producer, version, identifier, source, hash where available, license, dependency relationships, SBOM author/tool/time/generation context, vulnerability status, maintenance/EOL status and known unknowns. For connectors, additionally record permissions/scopes, data accessed, data transmitted, destination/service, processor/subprocessor and revocation path.

A component absent from an SBOM is not proof that it is absent from the delivered artifact. Reconcile inventory against the final package, binary/container analysis and runtime observations as appropriate.

### 3.2 Security testing

Security testing should be risk-proportionate and include:
- dependency/SBOM analysis and vulnerability review;
- static analysis where applicable;
- dynamic testing where applicable;
- access-control and privilege-boundary tests;
- abuse-case and misuse-case tests;
- connector/tool permission tests;
- secret scanning and output/log redaction checks;
- remediation and retest evidence.

Each result must bind to the exact component/build/configuration, tool version, ruleset, scan scope, exclusions, timestamp and finding disposition.

### 3.3 Incident response

An incident procedure should define:
- detection and triage;
- containment and isolation;
- preservation of relevant evidence and event history;
- severity and impact assessment;
- notification/escalation authority and applicable deadlines;
- eradication/remediation;
- recovery and validation;
- post-incident review and lessons learned;
- regulatory/contractual reporting where applicable.

The procedure must distinguish suspected event, confirmed incident, security defect and privacy breach; not every alert is a confirmed breach. Notification must follow the applicable legal and contractual context.

### 3.4 Data classification and disclosure

Classify before ingestion:
- sensitivity/confidentiality;
- personal or special-category data where applicable;
- customer/proprietary/contractual restrictions;
- IP/copyright/license status;
- security classification or export restrictions where applicable;
- permitted purpose and permitted processing locations/services.

Public-repository publication requires an explicit approval record for the exact artifact/revision. A repository being public does not make every uploaded file approved for public disclosure.

### 3.5 Data minimization

Collection must be necessary for a declared purpose. Record purpose, data fields collected, necessity rationale, source, minimization/redaction actions and retention. Avoid collecting data “just in case.” If a less intrusive or synthetic/anonymized source can meet the purpose, document why real personal data is still needed.

### 3.6 Retention and deletion

Define separate schedules for source content, derived content, logs, backups and exports. Each schedule should state retention trigger, period, legal/contractual basis, hold conditions, responsible owner and deletion method.

Deletion tracking should include primary storage, replicas, caches, backups, exported copies and connected processors where technically and legally applicable. If deletion cannot be confirmed for a replica, backup or downstream recipient, disclose the limitation and the control applied. Do not claim global deletion based only on deleting one primary object.

### 3.7 License and provenance records

For each source, dataset, dependency and generated artifact, record:
- origin/author/publisher/supplier;
- exact version/revision and acquisition time;
- source locator and integrity reference;
- license identifier/expression and license-text reference;
- restrictions/terms and attribution obligations;
- transformations and derivative lineage;
- applicable permissions and approval status.

For software components, SBOM records should include component identity, version, supplier, hash where available, dependency relationships, license, SBOM author/tool/time/generation context and known unknowns. For datasets and documents, capture usage/redistribution terms, privacy constraints and source provenance.

### 3.8 License compatibility and release review

Before bundling third-party material into a release:
- identify actual component and artifact license(s);
- verify the license text and declared/concluded license;
- evaluate compatibility across combined/linked/distributed components;
- check attribution, notices, source-disclosure, patent, trademark, redistribution and derivative-work obligations;
- review dataset/content terms separately from software licenses;
- check model/provider and API terms where generated or hosted outputs are included;
- record legal/owner approval and release scope.

SPDX license expressions make obligations more machine-readable but do not determine compatibility automatically. The known no-GPL/AGPL project constraint should be represented as an explicit policy rule and checked against the concluded license, exceptions, transitive dependencies and bundled artifacts.

### 3.9 Data residency, transfers and processors

When relevant, map:
- data subject/source jurisdiction;
- controller/processor roles;
- primary storage and backup locations;
- processing and model-inference locations;
- telemetry/monitoring destinations;
- support and administrative access locations;
- subprocessors and onward transfers;
- contractual safeguards and transfer mechanisms;
- deletion and incident obligations.

A provider's marketing statement about a region is not sufficient proof that all processing, support access, telemetry and backups remain there. Applicability and transfer mechanisms require legal review for the actual deployment and data categories.

## 4. Requirement-by-requirement findings

### SYS-160 — Inventory and assess dependencies, extensions, parsers and connectors

**Declaration:** Dependencies, extensions, parsers and connectors must be inventoried and assessed for provenance, vulnerabilities, permissions and maintenance status.

**Evidence:** NIST SP 800-161 Rev.1 covers supply-chain risk; CISA SBOM minimum elements include component identity, supplier, version, hash, license, dependency relationships, SBOM tool and generation context; CycloneDX supports machine-readable component/dependency inventory.

**Analysis:** Source manifests alone may miss bundled, transitive, build-time or runtime components. Connectors require additional permission and data-flow inventory. Vulnerability status and maintenance status are time-sensitive and need periodic refresh.

**Failure modes:** undeclared transitive dependency; parser bundled but absent from package manifest; connector has excessive scopes; unmaintained extension remains active; SBOM does not match release artifact.

**Proposal:** Generate SBOMs per release and reconcile them with final artifacts; maintain connector/extension inventory with permissions, data flows, maintenance/EOL and vulnerability findings.

**Preliminary verdict:** CONDITIONAL. Required assessment domains are clear, but inventory coverage, refresh cadence and reconciliation criteria are not.

**Proposed verification:** Compare source manifests, final package/binary inventory and runtime dependency observations; verify discrepancies and unknowns are visible.

### SYS-161 — Risk-proportionate security testing

**Declaration:** Security testing must include dependency analysis, static/dynamic checks where applicable, access-control tests and abuse-case testing proportionate to risk.

**Evidence:** NIST SP 800-218 SSDF recommends secure development practices and vulnerability testing; NIST SP 800-161 addresses supply-chain risk; OWASP security guidance supports abuse-case testing.

**Analysis:** Not every test type applies to every component, but exclusions require rationale. Scanner output must be tied to the tested artifact and ruleset; false positives and unresolved findings remain visible.

**Failure modes:** dependency scan only; no access-control tests; static/dynamic checks excluded without reason; abuse cases omit connectors; findings closed without retest.

**Proposal:** Maintain a risk-based security test plan mapping component/threat to method, tool/ruleset, coverage, findings and retest evidence.

**Preliminary verdict:** CONDITIONAL. Test categories are explicit, but risk scale, applicability rules and closure criteria need definition.

**Proposed verification:** Apply a component/security test matrix and verify excluded methods have justified non-applicability records.

### SYS-162 — Incident containment, evidence preservation, notification/escalation, recovery and post-incident review

**Declaration:** Security incidents must have containment, evidence preservation, notification/escalation, recovery and post-incident review procedures.

**Evidence:** NIST SP 800-61 incident handling guidance; NIST SP 800-86 forensic evidence handling; NIST SP 800-37 continuous monitoring and remediation.

**Analysis:** Response procedures must be prepared before incidents. Notification deadlines and recipients depend on jurisdiction, contract, data category and severity; they must be mapped rather than assumed. Evidence preservation must not delay necessary containment where urgent harm is occurring, but the decision and preserved artifacts should be documented.

**Failure modes:** containment destroys evidence; notification authority unclear; recovery begins before scope is known; post-incident review omitted; incident closed without corrective action.

**Proposal:** Define incident playbooks by severity/type, with decision authority, evidence-preservation steps, notification matrix, recovery validation and post-incident review.

**Preliminary verdict:** CONDITIONAL. Lifecycle stages are clear, but severity levels, notification matrix and recovery acceptance criteria are missing.

**Proposed verification:** Simulate credential exposure, data disclosure and service compromise; verify containment, evidence, escalation, recovery and review records.

### SYS-163 — Classify data before ingestion

**Declaration:** Data must be classified before ingestion according to sensitivity, confidentiality, personal data, contractual restrictions and IP status.

**Evidence:** NIST Privacy Framework 1.1; GDPR Article 5 and Chapter V as a jurisdiction-specific example; NIST SP 800-53 privacy/access controls.

**Analysis:** Classification is a pre-ingestion gate. It must include more than “public/private”; personal data, contractual restrictions, copyright/license, customer data and security classification can overlap. A data item may have multiple classifications.

**Failure modes:** source ingested before classification; public data has restrictive license; personal data treated as harmless because public; contractually restricted material uploaded to unapproved service.

**Proposal:** Define a multi-axis data classification schema and require classification/processing decision before ingestion.

**Preliminary verdict:** CONDITIONAL. Required dimensions are clear, but classification levels, combination rules and approval authority need definition.

**Proposed verification:** Present data with overlapping personal/confidential/IP restrictions; verify ingestion is blocked until each dimension is assessed.

### SYS-164 — Public repositories contain only approved public material

**Declaration:** Public repositories must contain only material approved for public disclosure.

**Evidence:** NIST SP 800-53 access/media controls; NIST SSDF secure release practices; data classification and disclosure control principles.

**Analysis:** Public availability is a release decision. A file being useful for research or already present in a public upstream source does not automatically authorize redistribution. Approval must apply to the exact artifact/revision and include license, privacy, confidentiality and security review.

**Failure modes:** internal logs or prompts committed; personal/customer data included in issue attachments; secrets in commit history; third-party source copied without redistribution permission.

**Proposal:** Require pre-publication classification and disclosure approval; scan files and history for secrets/restricted content; keep approval linked to exact commit/artifact digest.

**Preliminary verdict:** CONDITIONAL. The prohibition is clear, but approval roles, scan scope and exception rules need definition.

**Proposed verification:** Attempt publication of approved, unapproved and mixed-content artifacts; verify blocked items cannot reach public branch/release.

### SYS-165 — Restricted content not uploaded to public repositories or unapproved model/services

**Declaration:** Personal, confidential, customer, proprietary or restricted content must not be uploaded to a public repository or unapproved model/service.

**Evidence:** NIST Privacy Framework 1.1; NIST SP 800-53; GDPR Article 5/28/44 where applicable; NIST AI/third-party provider risk guidance.

**Analysis:** The approval decision must consider the actual provider, data processing, retention, training use, subprocessors, region, access and contractual terms. “Approved model” is not a generic brand list; approval is scoped to data class, purpose, service configuration and contract.

**Failure modes:** confidential content pasted into public issue; personal data sent to unapproved model; provider subprocessor not assessed; model/service changes after approval; data retention/training terms misunderstood.

**Proposal:** Maintain an approved-service matrix by data classification, purpose, configuration, contract and jurisdiction. Enforce data egress controls at upload/tool boundaries.

**Preliminary verdict:** CONDITIONAL. The restriction is explicit, but approval criteria and service/data-class matrix are missing.

**Proposed verification:** Attempt upload of test-classified data to public repo and unapproved service; verify prevention and audit event.

### SYS-166 — Data collection limited to declared research purpose

**Declaration:** Data collection must be limited to what is necessary for the declared research purpose.

**Evidence:** NIST Privacy Framework 1.1; GDPR Article 5(1)(b) purpose limitation and 5(1)(c) data minimization where applicable.

**Analysis:** Necessity should be recorded per data field/category. Collection should not expand silently as the research evolves; a changed purpose requires reassessment and, where required, a new lawful basis/approval.

**Failure modes:** overcollection; collection without declared purpose; unrelated data retained “just in case”; research scope expands without data review.

**Proposal:** Record purpose, necessary fields, minimization rationale, source and approval; review any material purpose change.

**Preliminary verdict:** CONDITIONAL. The rule is clear, but necessity assessment and change-control criteria are unspecified.

**Proposed verification:** Compare a purpose statement to collected fields and verify unnecessary fields are rejected or justified.

### SYS-167 — Retention/deletion periods for source, derived, logs, backups and exports

**Declaration:** Retention and deletion periods must be defined for source content, derived content, logs, backups and exports.

**Evidence:** GDPR Article 5(1)(e) storage limitation where applicable; NIST Privacy Framework 1.1; NIST SP 800-53 media protection and audit retention controls.

**Analysis:** One retention period is unlikely to suit every class. Research evidence may have preservation obligations while personal data may require minimization or deletion. Logs, backups and exports often have separate lifecycles.

**Failure modes:** derived files outlive source rights; logs retain secrets/personal data indefinitely; backup retention is undefined; exports have no owner; legal hold not modeled.

**Proposal:** Create a retention schedule per data class and object type with trigger, period, authority, owner, legal-hold and deletion method.

**Preliminary verdict:** CONDITIONAL. Object classes are explicit, but periods, triggers, legal-hold exceptions and authority are missing.

**Proposed verification:** Apply retention rules to each object class and verify expiry/deletion and hold behavior.

### SYS-168 — Deletion accounts for replicas/caches/exports/backups/processors and discloses limits

**Declaration:** Deletion must account for replicas, caches, exports, backups and connected processors where technically and legally applicable; limitations must be disclosed.

**Evidence:** GDPR Articles 17, 28 and 44–49 where applicable; NIST Privacy Framework 1.1; NIST SP 800-53 media protection and system/component controls.

**Analysis:** Deleting the primary object is not proof of end-to-end deletion. The system needs an inventory of copies and processors, deletion propagation, verification and exception reporting. Some backup media may be removed on a cycle rather than immediately; this limitation must be stated and controlled.

**Failure modes:** cache or export remains; processor receives no deletion request; backup copy persists beyond schedule; deletion claimed without verification; technical impossibility hidden.

**Proposal:** Use deletion workflows with copy/processor inventory, request/acknowledgement records, verification status, backup expiry and explicit residual-copy limitations.

**Preliminary verdict:** CONDITIONAL. Scope is clear, but deletion verification levels and acceptable residual-copy policy are unspecified.

**Proposed verification:** Create replicas, cache, export and processor test records; execute deletion and verify each destination's outcome or disclosed limitation.

### SYS-169 — Record applicable licenses and provenance for source materials, datasets, dependencies and generated artifacts

**Declaration:** The platform must record applicable licenses and provenance for source materials, datasets, dependencies and generated artifacts.

**Evidence:** SPDX 3.0.1 licensing profile and expressions; CISA SBOM minimum elements; CycloneDX; SLSA provenance v1.2.

**Analysis:** License/provenance metadata must be attached to each artifact and derivative. A software component license, dataset license, document copyright and model/API terms are different rights regimes. Generated output may have its own terms and may still contain third-party material; provenance must not be dropped.

**Failure modes:** dependency has no license; dataset terms omitted; generated artifact loses source attribution; SBOM license marked unknown as if permissive; source provenance points only to mutable URL.

**Proposal:** Use typed provenance/license records by artifact class, exact source revision, declared/concluded license, terms, restrictions and transformation lineage. Mark unknown explicitly.

**Preliminary verdict:** CONDITIONAL. Required asset classes are explicit, but license schema, unknown handling and review responsibilities need definition.

**Proposed verification:** Ingest source, dataset, dependency and generated artifact with known/unknown licenses; verify correct type-specific records and lineage.

### SYS-170 — Review license compatibility and redistribution before bundling third-party material

**Declaration:** License compatibility and redistribution permissions must be reviewed before bundling third-party materials into releases.

**Evidence:** SPDX license expressions represent combinations of licenses and exceptions; CISA SBOM guidance includes license metadata; CycloneDX supports license/vulnerability inventory.

**Analysis:** A machine-readable license expression is an input to legal review, not the conclusion. Compatibility depends on distribution mode, linking/combination, modifications, notices, source obligations, patents, trademarks, data terms and contract restrictions. Unknown license status must block release until resolved or explicitly excluded.

**Failure modes:** transitive dependency omitted; declared license differs from concluded license; redistribution rights assumed from public availability; notice/source obligations missed; incompatible license included in bundle.

**Proposal:** Establish a release license gate with SBOM/license inventory, obligation analysis, compatibility decision, notice package, exception record and authorized approval.

**Preliminary verdict:** CONDITIONAL. Review-before-bundling is clear, but policy rules, compatibility oracle and approval authority need definition.

**Proposed verification:** Bundle components with compatible, conditional, unknown and prohibited license statuses; verify release gate blocks unresolved/prohibited cases and records obligations.

### SYS-171 — Assess data residency, cross-border transfers and processor obligations when relevant

**Declaration:** Data residency, cross-border transfer and processor obligations must be assessed when relevant to the deployment context.

**Evidence:** NIST Privacy Framework 1.1 describes the data-processing ecosystem; GDPR Articles 28 and 44–49 govern processors and international transfers where applicable; NIST SP 800-161 addresses supplier/service risks.

**Analysis:** “Where relevant” depends on data category, jurisdiction, controller/processor roles, provider/subprocessor, support access, telemetry, storage, processing and onward transfer. A region selector does not prove all data paths remain in-region.

**Failure modes:** backups or support access cross borders; subprocessor not inventoried; processor agreement absent; provider changes data location after approval; legal applicability assumed from server location alone.

**Proposal:** Maintain a deployment data-flow/location map and processor register; perform jurisdictional assessment before enabling a service or transfer and after material provider/architecture changes.

**Preliminary verdict:** CONDITIONAL. The assessment requirement is clear, but relevance triggers, processor inventory and legal approval criteria are unspecified.

**Proposed verification:** Model multi-region storage, support access, telemetry and subprocessor paths; verify assessment identifies all locations and applicable obligations.

## 5. Cross-requirement risks and interactions

1. **SYS-160 / SYS-161:** Dependency inventory is an input to dependency analysis and security testing.
2. **SYS-160 / SYS-169:** SBOM inventory must carry license and provenance, not only component names.
3. **SYS-161 / SYS-162:** Security findings and incidents must connect to containment, remediation and retesting.
4. **SYS-163 / SYS-164 / SYS-165:** Classification determines whether an artifact can enter a public repository or approved model/service.
5. **SYS-166 / SYS-167:** Purpose and necessity determine collection scope and retention period.
6. **SYS-167 / SYS-168:** Retention schedules must include replicas, caches, backups, exports and processors.
7. **SYS-169 / SYS-170:** Provenance/license inventory is required before compatibility and redistribution decisions.
8. **SYS-160 / SYS-171:** Third-party dependencies and connectors can introduce processors, telemetry and cross-border data flows.
9. **SYS-165 / SYS-171:** Approved model/service status depends on data class, processing location, subprocessors and transfer obligations.
10. **SYS-162 / SYS-168:** Incident evidence preservation may temporarily affect deletion timing; legal hold and exception must be explicit.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Component inventory | SYS-160 | SBOM reconciles to final artifact and connector inventory | Undeclared/transitive/runtime component omitted |
| Security testing | SYS-161 | Risk-based dependency/static/dynamic/access/abuse tests | Scanner output treated as full security pass |
| Incident response | SYS-162 | Containment/evidence/notification/recovery/review chain | Evidence lost or escalation skipped |
| Data classification | SYS-163 | Multi-axis classification before ingestion | Ingest before IP/personal/contract review |
| Public disclosure | SYS-164 | Exact artifact approved before public publication | Unapproved logs/secrets/third-party content published |
| Approved services | SYS-165 | Approved data-class/service combination allowed | Restricted data uploaded to public/unapproved destination |
| Data minimization | SYS-166 | Only necessary fields collected for declared purpose | Unnecessary fields collected without rationale |
| Retention schedule | SYS-167 | Separate periods for each object class | Backup/export/log has no retention rule |
| Deletion propagation | SYS-168 | Replicas/caches/exports/processors tracked | Primary deletion claimed as global deletion |
| License/provenance | SYS-169 | Source/dataset/dependency/generated artifact metadata retained | License/provenance silently unknown or lost |
| Release license gate | SYS-170 | Compatibility and redistribution approval before bundle | Unknown/incompatible component bundled |
| Residency/processor assessment | SYS-171 | All storage/processing/support/subprocessor paths mapped | Region label hides cross-border support/telemetry |

A complete acceptance plan must add exact fixtures, data classes, provider contracts, SBOM format/tool, license policy, jurisdiction and evidence-retention rules before execution.

## 7. Research limitations and unresolved decisions

- No frozen component/connector inventory schema or SBOM completeness threshold was found.
- No security-test risk scale, scanner policy or remediation/closure SLA was approved.
- No incident severity, notification matrix or post-incident review schema was frozen.
- No data classification levels, combination rules or public-disclosure approval authority were approved.
- No approved-service matrix by data class/provider/purpose/jurisdiction was found.
- No data minimization rubric or purpose-change control was frozen.
- No retention periods, triggers, legal-hold policy or deletion verification level were approved.
- No processor/subprocessor deletion evidence standard was approved.
- No complete license/provenance schema across software, datasets, documents and generated artifacts was frozen.
- No release license compatibility decision procedure or exception authority was approved.
- No residency/transfer relevance triggers or processor register schema were approved.
- The 2026 CISA SBOM update is guidance, not a universal legal mandate.
- SPDX and CycloneDX are formats; they do not determine legal compatibility.
- GDPR applies only when its legal scope is met; other jurisdictions require their own analysis.
- No SBOM, security scan, license audit, privacy assessment, deletion or transfer assessment was executed.

## 8. Decision record

**Decision:** Is SYS-160–SYS-171 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-11 roadmap work items; NIST SP 800-161 Rev.1; NIST SP 800-218; CISA 2026 SBOM update and minimum-elements guidance; CycloneDX; SPDX 3.0.1; SLSA provenance v1.2; NIST Privacy Framework 1.1; GDPR Articles 5 and 44–49 where applicable.

**Assumptions:** NCVES will use third-party dependencies, parsers, connectors, public/private repositories, model/services and data from potentially different jurisdictions. This is the intended platform scope, not a claim that every service or data category is currently in use.

**Material risks:** incomplete dependency inventory; untested supply-chain components; weak incident response; data misclassification; accidental public disclosure; unauthorized model/service uploads; overcollection; indefinite retention; incomplete deletion; unknown licenses; incompatible redistribution; unassessed cross-border processing and processors.

**Counterevidence considered:** A full SBOM or privacy framework can be disproportionate for a small project, but minimum inventories and classification decisions are still necessary for release and sensitive data. A declared license identifier does not prove compatibility. A selected storage region does not establish that support, telemetry, backups or subprocessors remain there.

**Alternative:** Begin with an exact component/connector inventory, risk-based security test plan, incident playbooks, multi-axis data classification, data minimization/retention schedule, license/provenance registry and deployment data-flow/processor map. Add automation as the inventory grows.

**Conditions to change verdict:** Owner-approved SBOM and security test schema; incident response policy; data classification and approved-service matrix; public-disclosure gate; minimization and retention/deletion policy; license compatibility rules; data residency/processor review; representative adversarial tests; legal review where required.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary institutional and technical sources

- **S-01 — NIST SP 800-161 Rev.1, Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations.** https://csrc.nist.gov/pubs/sp/800/161/r1/final  
  Guidance for identifying, assessing and mitigating supply-chain risks across organizations and products/services.
- **S-02 — NIST SP 800-218, Secure Software Development Framework (SSDF) 1.1.** https://csrc.nist.gov/pubs/sp/800/218/final  
  Secure-development practices and vulnerability prevention/remediation.
- **S-03 — CISA/NSA/FBI and international partners, 2026 Minimum Elements for a Software Bill of Materials announcement, July 29, 2026.** https://content.govdelivery.com/accounts/USDHSCISA/bulletins/422a7eb  
  Announces updated SBOM minimum elements, including component hash, license, SBOM tool name and generation context.
- **S-04 — CISA, Minimum Elements for a Software Bill of Materials (SBOM), 2025 publication.** https://www.cisa.gov/sites/default/files/2025-08/2025_CISA_SBOM_Minimum_Elements.pdf  
  Detailed field descriptions for component identity/version/hash/license, dependency relationship, tool and generation context.
- **S-05 — CycloneDX SBOM capability overview.** https://cyclonedx.org/capabilities/sbom/  
  Machine-readable inventory of software components, services and dependency relationships.
- **S-06 — SPDX Specification 3.0.1, License Expressions.** https://spdx.github.io/spdx-spec/v3.0/annexes/SPDX-license-expressions/  
  Machine-readable expression syntax for multiple licenses and exceptions; does not decide legal compatibility.
- **S-07 — SLSA Provenance v1.2.** https://slsa.dev/spec/v1.2/provenance  
  Verifiable information describing where, when and how software artifacts were produced.
- **S-08 — NIST Privacy Framework 1.1, December 8, 2026.** https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.40.pdf  
  Voluntary, jurisdiction-agnostic privacy risk-management framework for data-processing ecosystems.
- **S-09 — Regulation (EU) 2016/679 (GDPR), Articles 5, 28 and 44–49.** https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/  
  Data minimization, purpose/storage limitation, processor obligations and international transfer rules where GDPR applies.

### Applicability note

NIST and CISA materials are guidance in their stated contexts. SPDX/CycloneDX/SLSA are technical specifications. GDPR is jurisdiction-specific and only applies when its legal scope is met. No source substitutes for legal review of the actual data, contracts, jurisdictions, licenses and deployment architecture.
