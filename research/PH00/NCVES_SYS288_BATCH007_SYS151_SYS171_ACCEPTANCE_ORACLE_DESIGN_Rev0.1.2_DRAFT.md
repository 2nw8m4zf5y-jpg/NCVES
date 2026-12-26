# NCVES FND-008 Batch007 — SYS-151–SYS-171 Row-Level Acceptance and Oracle Design

**Artifact ID:** NCVES-FND008-B007-SYS151-171-ACCEPTANCE-ORACLE-001  
**Revision:** 0.1.2  
**Status:** DRAFT / ENGINEERING PROPOSAL / OWNER REVIEW REQUIRED  
**Scope:** NCVES-SYS-151 through NCVES-SYS-171 (21 proposed system requirements)  
**Baseline:** NCVES Universal System Contract Rev0.3.0; Requirements Register Rev0.1.0; Contract Traceability Rev0.3.0; Roadmap Rev1.2.0; Engineering Mandate Rev0.6.0 DRAFT  
**Working branch:** `engineering/ncves-ph00-layer00-rev050-20261226`  
**Prepared:** 2026-12-26

## 1. Executive result

This package advances Batch007 from broad typed traceability into row-level acceptance and oracle design for 21 requirements. It defines proposed measurable acceptance criteria, positive and negative scenarios, oracle independence expectations, evidence artifacts, prerequisites, typed work-item relationships and unresolved gaps.

**Result:** 21/21 rows received a row-level proposal. This is design work only. It is not test execution, implementation, legal review, Owner approval, independent audit, or requirement acceptance.

- 21 rows have proposed criteria and at least one positive and negative scenario.
- 21 rows have an identified oracle class and independence constraint.
- 21 rows have candidate evidence artifacts and prerequisite dependencies.
- Dedicated work-item gaps remain for several obligations; generic PH-11 coverage is not presumed.
- Every mapping remains PROPOSED ONLY / NOT OWNER APPROVED.
- No new PH-00 direct requirement classification is made.

## 2. Authority and scope boundaries

The Contract Rev0.3.0 is DRAFT / proposed only, not effective until Owner approval. The Requirements Register marks SYS-151–171 as PROPOSED, DRAFT_INPUT_ONLY, owner approval NOT_RECORDED, owner assignment PENDING, attributes UNASSESSED and INCOMPLETE_DRAFT. The uniform six-WI mapping and GATE-10 mapping are explicitly candidate-only and derived from section-level scope/WI titles pending semantic review.

Mandate Rev0.6.0 §45 separates:
- 38 phase-mapped direct PH-00 candidates; and
- 310 proposed SYS records reviewed globally under FND-008.

SYS-151–171 belong to the 310-record FND-008 global review, not the 38 direct PH-00 set. Roadmap Rev1.2.0 §19 makes security/privacy/safe-intake prerequisites cross-cutting from PH-00. This establishes pre-intake dependencies without reclassifying the 21 SYS records as direct PH-00 requirements.

PH-11 is the detailed future security assurance phase and GATE-10 is aggregate production readiness. Neither a proposed row mapping nor a PH-11 gate reference means implementation, test, or acceptance has occurred.

## 3. Method

For each SYS row:
1. Preserve the exact contract declaration.
2. Decompose the obligation into separately observable elements without changing its normative meaning.
3. Propose measurable acceptance criteria that require an approved policy where the contract leaves thresholds or authority undefined.
4. Define at least one positive and one negative/abuse scenario.
5. Identify the expected-result authority and a practical independence boundary.
6. Name evidence artifacts needed for reproducibility and exact-baseline binding.
7. Separate design coverage, implementation ownership, supporting dependencies, verification ownership and gate applicability.
8. Mark missing dedicated WIs and Owner-controlled attributes explicitly.

The full 21-row matrix is the companion CSV: `research/PH00/NCVES_SYS288_BATCH007_SYS151_SYS171_ACCEPTANCE_ORACLE_MATRIX_Rev0.1.2_DRAFT.csv` (Rev0.1.2, Git blob `21fcea5913081ab96b8acf05cfac19e62c5ecfbd`). Rev0.1.2 refines the relation columns: implementation ownership, supporting dependencies and verification-WI candidates are separated row by row; WI-006 is assigned only where its stated scope partially supports a test, and no broad verification ownership is inferred. `research/PH00/NCVES_SYS288_BATCH007_SYS151_SYS171_ACCEPTANCE_ORACLE_MATRIX_Rev0.1.1_DRAFT.csv` (Rev0.1.1, Git blob `8406a3e83a6299c001f45ba3f2f52f8358f74b1e`). The initial Rev0.1.0 matrix is retained as a historical draft but superseded because its first-column identifier/field alignment failed structural validation. Rev0.1.1 was parsed and checked for 21 rows, 16 columns per row, and exact ordered IDs NCVES-SYS-151 through NCVES-SYS-171. Missing implementation/verification WI assignments are explicit. Criteria are candidate acceptance proposals; they must not be used as approved release gates until the Owner approves the relevant policies, thresholds, roles and work-item assignments.

## 4. Row-level findings and decisions

### 4.1 Risk and security governance (SYS-151–SYS-159)

- **SYS-151 — Risk gate:** The obligation is compound. It requires a severity/impact policy, affected-scope blocking, mitigation exit, Owner-only exception, exact-baseline binding and expiry/reopen behavior. PH-11-WI-001 and WI-003 are partial design/support candidates; no WI fully owns the risk gate. Owner threshold and acceptance authority remain unresolved.
- **SYS-152 — Incident/defect/CAPA/lessons:** Four record types and their lifecycle must remain distinguishable. A ticket closure is not proof of corrective-action effectiveness. WI-004 protects history only partially; no dedicated lifecycle WI exists.
- **SYS-153 — Threat model:** PH-11-WI-001 is a direct design candidate. Completeness must be reconciled against actual assets, actors, flows, entry points, connectors, model/tool boundaries and architecture changes.
- **SYS-154 — Security/privacy before sensitive data:** This is a pre-ingestion gate, not a later paper exercise. PH-00 §19 is a direct prerequisite; PH-11-WI-001 supports the baseline. A source-specific approval and an ingestion timestamp comparison are required.
- **SYS-155 — Least privilege/default deny:** PH-11-WI-002 is direct; WI-003 supports role separation. Undefined or ambiguous permissions must deny. Role taxonomy, service identities and revocation bounds require Owner approval.
- **SYS-156 — Secrets:** PH-11-WI-005 is direct for policy. Dedicated scanning, prompt/log redaction and rotation/revocation workflow are not separately owned. Use synthetic canary fixtures only; no live credentials belong in test evidence.
- **SYS-157 — Auth/session testing:** WI-006 covers only a subset of unauthorized-change/escalation tests. It does not by itself cover the complete authentication, authorization and session matrix. A dedicated verification work item is missing.
- **SYS-158 — Evidence/status/role/audit integrity:** WI-004 is direct design coverage and WI-006 is a partial verification candidate. Git history alone does not establish WORM, independent custody or a trusted root.
- **SYS-159 — Untrusted content:** Roadmap §19 explicitly requires untrusted-document and prompt-injection-as-data handling before real intake. PH-01 parser/source boundaries and PH-09 action authorization are supporting candidates; no dedicated untrusted-content isolation/action-screening WI exists.

### 4.2 Supply chain and security testing (SYS-160–SYS-162)

- **SYS-160 — Dependency/extension/parser/connector inventory:** The inventory must reconcile to the actual build/runtime and include transitive components, provenance, permissions, vulnerability state, license and maintenance. PH-07 and PH-14 compatibility WIs are supporting candidates; no single WI owns full inventory/SBOM assurance.
- **SYS-161 — Risk-proportionate security testing:** A risk-to-test matrix must cover dependency analysis, applicable static/dynamic checks, access control and abuse cases, with documented exclusions and retests. WI-006 is too narrow to claim full coverage.
- **SYS-162 — Incident response:** PH-14-WI-008 is the closest explicit operations candidate; WI-004/WI-005 support evidence and retention. It does not fully define incident response. Notification obligations and timelines are context-dependent and require qualified human review.

### 4.3 Privacy, confidentiality and IP (SYS-163–SYS-171)

- **SYS-163 — Classification:** PH-11-WI-001 is direct design coverage; PH-00 §19 requires classification before intake. Public availability is not proof of unrestricted personal-data, contractual or IP status.
- **SYS-164 — Public disclosure:** No explicit WI owns public-disclosure approval. PH-10-WI-006 export and PH-11-WI-005 are only supporting candidates. Approval must bind the exact commit/tree or artifact digest.
- **SYS-165 — Approved destinations:** No dedicated approved-service/egress WI exists. Data class, purpose, destination, provider terms, subprocessors and material provider changes must be considered before transfer.
- **SYS-166 — Data minimization:** Purpose-to-field necessity mapping is needed. No dedicated purpose-limitation WI is identified. Minimization must be assessed before collection where technically feasible.
- **SYS-167 — Retention:** PH-11-WI-005 is direct. A schedule must cover source, derived data, logs, backups and exports, with triggers, disposal, exceptions and legal holds. Periods are not inferred by Engineering.
- **SYS-168 — Deletion propagation:** WI-005 is direct policy coverage, but no dedicated end-to-end deletion propagation/processor confirmation WI exists. Backup expiry, restore behavior and residual copies must be disclosed.
- **SYS-169 — License/provenance:** No dedicated PH-11 WI exists. PH-01 provenance and PH-07/PH-14 dependency/extension work are supporting candidates. SPDX/CycloneDX can structure metadata but cannot decide legal rights.
- **SYS-170 — License compatibility/redistribution:** No WI explicitly owns license compatibility and redistribution approval. PH-14-WI-004 is partial support only. Exact license terms and intended distribution facts require qualified IP/legal review.
- **SYS-171 — Residency/processor obligations:** WI-001/WI-005 and PH-14 operations are partial support only. A deployment-context map and qualified legal/privacy review are required; region labels alone do not prove absence of cross-border access or processing.

## 5. Oracle independence rules

The matrix proposes oracle classes, not appointed reviewers. The following safeguards apply:

1. The expected-result policy or source must be separately versioned and governed; do not derive expected results from the implementation under test.
2. The implementer must not be the sole verifier of its own privilege, evidence-integrity or gate behavior.
3. Owner-only decisions (risk acceptance, disclosure authority, scope, exception approval) remain human decisions and must be bound to exact baseline and scope.
4. Legal/IP/privacy interpretation must be routed to a qualified human role when the deployment facts require it. A model, scanner or license parser is triage evidence, not a legal oracle.
5. Independent review is not claimed merely because a different tool or plugin name is used. Actual role, access boundary, source baseline and evidence must be established.
6. Missing or conflicting policy/oracle means BLOCKED or INCONCLUSIVE, not PASS.

## 6. Cross-requirement dependency graph

- SYS-151 depends on risk classification and Owner authority; SYS-152 provides the incident/CAPA history that feeds risk reassessment.
- SYS-153 governs the threat inventory for SYS-155–SYS-162 and the data flows relevant to SYS-165/SYS-171.
- SYS-154 and SYS-163 are pre-ingestion gates; SYS-165 determines allowed destination after classification.
- SYS-155 defines permissions; SYS-157 tests them; SYS-158 protects the evidence and status records those tests rely on.
- SYS-156 secret exposure is an incident input for SYS-152/SYS-162 and can compromise SYS-158.
- SYS-159 protects all source, connector, model and tool boundaries; it is not replaceable by a single classifier.
- SYS-160 supplies the component inventory for SYS-161 and license/provenance work under SYS-169/SYS-170.
- SYS-161 findings feed SYS-152 corrective actions and SYS-162 incident handling.
- SYS-166 determines collection scope; SYS-167 retention rules apply to all resulting object classes; SYS-168 propagates deletion across their copies.
- SYS-169 provides the metadata needed for SYS-170 compatibility and redistribution review.
- SYS-163/SYS-165/SYS-171 jointly determine whether a data class may be sent to a provider in a given deployment context.

## 7. Standards applicability and limits

The following public sources inform the proposals:
- NIST SP 800-53 Rev. 5, Release 5.2.0 update: security/privacy control families including access control, audit/accountability, incident response, privacy processing, risk assessment and supply-chain risk management. It is a control catalogue, not an automatic NCVES conformance declaration.
- NIST SP 800-61 Rev. 3 (April 2025): incident response integrated across cybersecurity risk management; relevant to SYS-152/SYS-162.
- NIST Privacy Framework 1.1 (published 2026-12-08): voluntary privacy-risk outcomes and organizational profiles; relevant to SYS-154 and SYS-163–SYS-168/SYS-171.
- OWASP ASVS 5.0.0 (published 2025-05-30): application-security verification requirements; candidate reference for authentication, access control, session and validation tests.
- OWASP LLM01:2025 and OWASP LLM Top 10: prompt injection, insecure output handling, excessive agency and sensitive-information disclosure; relevant to SYS-159.
- SPDX 3.0 and CycloneDX SBOM: structured software-component, license, provenance and dependency metadata; relevant to SYS-160/SYS-169/SYS-170.
- SLSA Provenance v1.2: structured build provenance and input/build identity; useful for artifact supply-chain traceability, not a substitute for complete dependency, license or runtime inventory.

Sources:
1. NIST SP 800-53 Rev. 5: https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
2. NIST SP 800-61 Rev. 3: https://csrc.nist.gov/pubs/sp/800/61/r3/final
3. NIST Privacy Framework 1.1: https://csrc.nist.gov/pubs/cswp/40/nist-privacy-framework-11/final
4. OWASP ASVS: https://asvs.owasp.org/
5. OWASP LLM Top 10: https://owasp.org/projects/top-10-for-large-language-model-applications
6. OWASP LLM01:2025: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
7. SPDX specifications: https://spdx.dev/use/specifications/
8. CycloneDX SBOM: https://cyclonedx.org/capabilities/sbom/
9. SLSA Provenance v1.2: https://slsa.dev/spec/v1.2/build-provenance

External frameworks are informative inputs. Their scope, version, license, jurisdiction and suitability must be checked before adoption. No legal interpretation or normative incorporation is made here.

## 8. Unresolved blockers and Owner decisions

1. Approve risk taxonomy, high-impact threshold, acceptance authority, exact-baseline binding and exception expiry/reopen rules (SYS-151).
2. Assign accountable roles and approve incident/defect/CAPA/lessons lifecycle and effectiveness criteria (SYS-152/SYS-162).
3. Approve threat-model and data-classification schemas, review triggers and sensitive-data gate (SYS-153/SYS-154/SYS-163).
4. Approve identity/role/permission/session model, default-deny semantics and revocation bounds (SYS-155/SYS-157).
5. Approve secret exception/rotation policy and scanner/redaction coverage (SYS-156).
6. Define evidence custody/trust model and tamper-evident persistence expectations (SYS-158).
7. Define untrusted-source trust labels and action authorization boundaries (SYS-159).
8. Define SBOM scope, vulnerability freshness, dependency inventory and security-test acceptance thresholds (SYS-160/SYS-161).
9. Assign public-disclosure and approved-service authorities and define exact-artifact approval and egress policy (SYS-164/SYS-165).
10. Approve purpose/field minimization and object-class retention/deletion schedules, including backup and processor limitations (SYS-166–SYS-168).
11. Assign qualified IP/legal review and define license/provenance metadata and redistribution workflow (SYS-169/SYS-170).
12. Define deployment-context and processor inventory plus legal review path for residency/transfers (SYS-171).

These are decision requests, not assumed approvals. No source contract, register, traceability source, roadmap, mandate or Owner Decision is changed by this package.

## 9. Status and next bounded work

- SYS-151–SYS-171 row-level acceptance/oracle design: **PROPOSED / DRAFT**.
- Semantic WI mappings: **PROPOSED ONLY / NOT OWNER APPROVED**.
- Dedicated WI gaps: **OPEN**.
- FND-008 execution: **NOT EXECUTED**.
- Batch007: **OPEN / INCOMPLETE_DRAFT**.
- PH-00: **ENGINEERING IN PROGRESS / NOT ACCEPTED**.
- GATE-00: **OPEN**.
- Independent Audit: **NOT STARTED**.
- PH-01: **NOT AUTHORIZED**.
- PH-11/GATE-10: **NOT IMPLEMENTED / NOT VERIFIED / NOT ACCEPTED**.

Next bounded Batch007 activity: conduct row-by-row adversarial challenge of these proposed criteria and oracle independence assumptions, then reconcile the remaining 310-record global matrix without changing the 38-record direct PH-00 denominator. No test execution or independent audit is initiated by this proposal.


## 10. Rev0.1.2 traceability correction

Rev0.1.1 provided a structural placeholder for the verification-WI column. This revision replaces generic placeholders with row-specific verification candidates or explicit gaps and separates supporting dependencies from verification work. In particular, WI-006 is only a partial verification candidate for the rows whose stated obligation intersects its scope (unauthorized changes, privilege escalation and evidence substitution); it is not treated as a universal security-test owner. This is a refinement of proposed relationship typing, not a change to any source requirement or Owner decision.
