# FND-008 Batch 007 — SYS-151–SYS-171 Historical Origin and Predecessor-Lineage Search

**Document ID:** NCVES-RES-SYS288-B007-ORIGIN-151-171-001  
**Revision:** 0.1.0 DRAFT  
**Date:** 2026-12-26  
**Status:** ENGINEERING RESEARCH / PROVENANCE SEARCH / NOT ACCEPTED  
**Normative effect:** NONE  
**Primary verdict:** INSUFFICIENT EVIDENCE

## 1. Objective and search boundary

Search for primary source/origin evidence and plausible earlier antecedents for NCVES-SYS-151 through NCVES-SYS-171. The search examined the preserved NCVES Git history, Documents main and relevant contract sources, earlier NCVES mandates, the initial universal roadmap, and selected EAX records.

The search distinguishes:
- earliest preserved occurrence in the NCVES contract repository;
- earlier thematic or technical precedent in NAGAPLAS documents;
- a direct derivation record, named author, source citation or Owner decision.

These are not interchangeable. Similar wording or subject matter does not prove authorship, direct copying, approval, or legal applicability.

## 2. Primary NCVES occurrence

### 2.1 Contract Rev0.1.0

The earliest preserved NCVES contract containing SYS-151–SYS-171 is:

- File: `specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.1.0.md`
- Revision: Rev0.1.0, DRAFT / OWNER APPROVAL REQUIRED / NORMATIVE EFFECT PROPOSED ONLY
- Git blob: `120407d9cd749348f0de242bd045beba831f4d7b`
- Prepared date in header: 2026-12-24
- Relevant lines: §13.1–§13.3, lines 566–594 in the preserved file.

The Git history shows the file was introduced by commit `4f27196a87be0ce74afdb3d901c71496809046d2` (“docs(ncves): add universal system contract draft v0.1.0”). Its parent is `024dcf477a6681d2a554bcb8fad97b279aa735e9`. The parent tree contained only `ROADMAP.md`; no earlier NCVES requirement register or contract file was present in that parent snapshot.

The first preserved contract occurrence therefore establishes where the requirements entered the NCVES contract history. It does not establish who originally authored the ideas or which earlier NAGAPLAS sources were used.

### 2.2 Clause-level origin metadata absent

The Rev0.1.0 clauses SYS-151–171 do not carry individual source citations, predecessor IDs, author attribution, derivation notes or Owner Decision references. The later register's candidate mapping rationale says: “Derived from section-level scope and WI titles; semantic owner/auditor review required.” That is a phase/WI candidate rationale, not origin provenance.

The preserved Rev0.1.0, Rev0.2.0 and Rev0.3.0 declaration lineage is byte-identical for SYS-151–171. This establishes continuity after Rev0.1.0 only; it does not establish the root source before Rev0.1.0.

## 3. Earlier candidate antecedents examined

### 3.1 SEC-001 SHIELD Rev0.5

- File: `contracts/canonical/SEC-001_SHIELD_Rev0.5.md`
- Git blob: `78f3e9fa431518e325eee61635ffa729f47b60b5`
- Header date: 2026-12-13
- Status in header: PROPOSED / DRAFT FOR REVIEW
- Priority jurisdiction: Russian Federation; additional international/trans-border scope.

SEC-001 contains substantial earlier thematic material for security, privacy, IP, secrets, dependency inventory, SBOM, license compatibility, data classification, least privilege, data minimization, deletion, incident response, provenance and jurisdiction. The relevant sections include §§4.1, 6, 7, 8, 9, 11, 12 and 17.7.

Examples of earlier concepts:
- threat modeling (§4.1);
- secret categories and prohibited handling (§6.1–§6.2);
- SBOM and dependency/license checks (§7.2–§7.3);
- data classification before AI transfer and approved-service checks (§8.1–§8.3);
- least-necessary access and critical-action logging (§9);
- data minimization and deletion of local/cloud/server/log/backup/processor copies (§11);
- incident severity, Stop-the-Line, containment, evidence preservation and recovery (§12);
- static/dynamic/dependency/API/parser/security testing (§17.7).

These are NAGAPLAS-specific requirements. They are plausible antecedents for portions of SYS-153–171, but no source-to-SYS derivation table, change request, author statement or Owner Decision was found tying any particular SYS clause to SEC-001.

### 3.2 NCGS Rev0.3.2

- File: `contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.3.2.md`
- Git blob: `2eab2b84e087d60aba96e736aa000d7ae119d95d`
- Relevant sections: §7.2, §§16–18, and associated lifecycle/evidence controls.

NCGS contains earlier cross-cutting governance for blocking affected implementation/release scope when material conflicts remain, bounded waivers with risk/impact/owner/expiry, provenance, secret protection, license compliance, separation of authority, and append-only decision/evidence history. These are thematic predecessors to parts of SYS-151, SYS-155–158, SYS-164–170. They do not prove the exact origin of those universal NCVES clauses.

### 3.3 NCVES Architecture Mandate v2.2

- File: `ncves/NCVES_Architecture_Mandate_v2.2.md` in the preserved EAX bootstrap branch
- Git blob: `ca403eef0038da3d074d17f020893925d98ba2b2`
- Status in header: RESEARCH / BOOTSTRAP / NOT APPROVED.

This earlier NCVES bootstrap mandate covers least privilege, authority separation, untrusted pull-request content/artifacts, workflow permission boundaries, security/threat exposure and security self-conformance. It is a conceptual predecessor for parts of SYS-155, SYS-158, SYS-159 and SYS-161. It does not contain the full privacy/IP/retention/residency requirement set in SYS-151–171.

### 3.4 Earlier NCVES prompt and universal Roadmap Rev1.0

- Documents `Prompts/002_NCVES.md`, Git blob `cdd575404e3501025fb6ebb32f206177e1c6e140`, introduced by commit `ecbdbd8784aa63882b3ae900c39596fce8a330b3` on 2026-12-16.
- NCVES `ROADMAP.md` / Universal Roadmap Rev1.0.0, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, created in commit `024dcf477a6681d2a554bcb8fad97b279aa735e9` immediately before the Rev0.1.0 contract addition.

The prompt sets the broad NCVES architecture, security, permission, risk, provenance and evidence-research objectives, but does not state the full SYS-151–171 clauses. Roadmap Rev1.0 contains PH-11 threat-model/data-classification, least-privilege, role-separation, evidence-integrity, secret/retention/export/deletion and unauthorized-change work items, plus a public-repository warning. It supplies phase structure and broad scope, not the detailed origin of each clause.

### 3.5 Other earlier technical source

The AI Copilot C++20 Interop Protocol v1.2.0, Git blob `0be8213fca3199f8e8efb743a64565b49f851e68`, states that the LLM is an untrusted request proposer and cannot bypass Core validation. This is a limited conceptual antecedent for SYS-159, not evidence that the universal external-content rule was derived from that protocol.

## 4. Row-level predecessor crosswalk

The companion CSV maps all 21 SYS clauses to the earliest candidate antecedents found in the examined sources. Each row is explicitly classified as a thematic precedent or partial precedent. No row is marked as a proven direct derivation.

High-level pattern:
- SYS-151–152: NCGS conflict/waiver governance and SEC-001 incident response are partial antecedents; the full universal risk gate and linked incident/defect/CAPA/lessons lifecycle are not established in the earlier sources.
- SYS-153–158: SEC-001 threat model, secrets, access and evidence/log controls plus NCGS authority/provenance are strong or partial thematic antecedents.
- SYS-159: NCVES v2.2 and the AI Copilot protocol provide limited untrusted-input/LLM-boundary precedent; the full embedded-instruction non-override rule is not found verbatim.
- SYS-160–162: SEC-001 SBOM/dependency inventory, security-testing and incident-response sections are strong thematic antecedents.
- SYS-163–168: SEC-001 classification, privacy, minimization, retention and deletion rules are strong or partial thematic antecedents.
- SYS-169–171: SEC-001 and NCGS license/provenance and jurisdiction/processor controls are strong thematic antecedents, but SEC-001's Russian-law scope must not be silently promoted into universal legal requirements.

## 5. Provenance limitations and competing explanations

### Established facts

1. SYS-151–171 first appear in the earliest preserved NCVES contract Rev0.1.0.
2. The contract file was introduced as a new file in commit `4f27196a87be0ce74afdb3d901c71496809046d2`.
3. Its parent snapshot contains only the universal `ROADMAP.md`, not a prior NCVES requirement register.
4. Earlier NAGAPLAS SEC-001, NCGS and NCVES bootstrap documents contain overlapping security/privacy/IP/governance concepts.
5. The initial NCVES prompt and Roadmap Rev1.0 provide broad security/phase context but not the complete SYS-151–171 wording.
6. No clause-level source/author/Owner Decision lineage is recorded in the inspected Rev0.1.0 contract or current requirement register.

### Competing explanations

- **H1 — Adaptation from NAGAPLAS SEC-001/NCGS:** plausible because of substantial thematic overlap and chronology. Not proven without a derivation record or author evidence.
- **H2 — Synthesis from several NAGAPLAS documents plus the NCVES v2.2 mandate and Roadmap:** also plausible; the clauses cover more than any single predecessor.
- **H3 — Independently authored universal requirements informed by general engineering/security practice:** cannot be excluded from the available record.

No explanation can responsibly be promoted to FACT.

### Important scope warning

SEC-001 is a NAGAPLAS-specific engineering/legal contract with a stated Russian Federation priority jurisdiction and international/trans-border scope. Its requirements, thresholds, legal interpretations, provider assumptions and approval roles are not automatically universal NCVES requirements. SYS-171 is explicitly conditional on deployment context. Any use of SEC-001 as a method reference requires a separate applicability decision and qualified legal review where relevant.

## 6. Findings

- **F-B007-ORIGIN-001 — No clause-level origin metadata:** SYS-151–171 have no individual source citations, predecessor IDs, authoring rationale or Owner Decision links in the earliest preserved contract.
- **F-B007-ORIGIN-002 — Plausible NAGAPLAS antecedents exist:** SEC-001 and NCGS contain substantial thematic overlap, but overlap is not proof of derivation or authorship.
- **F-B007-ORIGIN-003 — NCVES bootstrap mandate is only a partial antecedent:** it contains security, permission, evidence and untrusted-input concepts but not the full privacy/IP/retention/residency set.
- **F-B007-ORIGIN-004 — Register mapping is not origin provenance:** current phase/WI links remain PROPOSED_CANDIDATE and were derived from section-level scope/WI titles; they cannot establish source authorship.
- **F-B007-ORIGIN-005 — Domain/legal scope contamination risk:** NAGAPLAS-specific legal/security rules must not become universal NCVES rules without explicit applicability, jurisdiction and Owner review.

## 7. Decision verdict

**Primary verdict: INSUFFICIENT EVIDENCE.**

The strongest defensible conclusion is that SYS-151–171 were first preserved in NCVES Contract Rev0.1.0 and have plausible thematic antecedents in earlier NAGAPLAS SEC-001/NCGS documents and the NCVES bootstrap mandate. The evidence does not establish direct derivation, original author, source owner, stakeholder need, or approval authority.

To resolve root origin, the missing discriminating evidence is one or more of:
- original authoring notes or source draft predating Contract Rev0.1.0;
- a clause-by-clause derivation/crosswalk prepared by the original author;
- a contemporaneous EAX decision or source-selection record identifying the source for each clause;
- a recorded Owner Decision confirming source lineage and applicability;
- stakeholder-origin evidence for the universal NCVES use cases.

Until such evidence is recovered, retain:
- `origin_class_disposition=UNASSESSED`;
- `origin_source_reference=NOT_RECORDED`;
- `origin_evidence_status=NOT_ESTABLISHED`;
- Owner, stakeholder, priority, risk, applicability and acceptance fields unresolved;
- overall assessment `INCOMPLETE_DRAFT`.

No origin class or Owner-controlled attribute is inferred from thematic overlap.

## 8. Status and non-claims

- Batch007: **OPEN / INCOMPLETE_DRAFT**.
- SYS-151–171 root origin: **UNKNOWN / NOT ESTABLISHED**.
- Earlier thematic antecedents: **OBSERVED / NOT PROVEN AS DIRECT DERIVATION**.
- FND-008 execution: **NOT EXECUTED**.
- Independent Audit: **NOT STARTED**.
- Owner source-lineage decision: **NOT RECORDED**.
- PH-00: **ENGINEERING IN PROGRESS / NOT ACCEPTED**.
- GATE-00: **OPEN**.
- PH-01: **NOT AUTHORIZED**.

No source contract, register, traceability CSV, roadmap, SEC-001, NCGS, Owner Decision or mandate was modified. No legal opinion, stakeholder validation, security test, CI, independent audit, retest, merge, release or deployment was performed.
