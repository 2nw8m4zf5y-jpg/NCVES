# NCVES PH-00 / FND-008 Batch007 — Requirement-to-Roadmap Traceability Re-performance

**Artifact ID:** NCVES-FND008-B007-TRACEABILITY-REPERFORMANCE-001  
**Revision:** Rev0.1.1 DRAFT / ENGINEERING RESEARCH / NOT ACCEPTED  
**Session:** 049 (correction to Session048 count summary)  
**Date:** 2026-12-27  
**Scope:** Current System Contract Rev0.3.0, SYS-151–SYS-175; candidate phase/WI/GATE mapping only.  
**Mandate:** NCVES Engineering Mandate Rev0.6.1, APPROVED / ACTIVE; blob `b85f43ef4b7309ddee9ceac15febebb325727b12`.  
**Contract:** System Contract Rev0.3.0, DRAFT / OWNER APPROVAL REQUIRED; blob `e6a0bf2f11ac32467db93595202566b9e96cc575`.  
**Roadmap:** Rev1.2.0, DRAFT / OWNER REVIEW REQUIRED; blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`.  
**Traceability source:** Rev0.3.0 companion CSV; blob `05ba18d3297d5ca7704c451868cb8a361de22b81`.  
**Companion matrix:** `research/PH00/NCVES_SYS288_BATCH007_REQUIREMENT_TRACEABILITY_REPERFORMANCE_Rev0.1.0_DRAFT.csv`; blob `b95c1171783d36a86294f3f0c22314d47211dd74`.  
**Supersedes:** Rev0.1.0 for current navigation; prior snapshot preserved.  
**Normative effect:** NONE.

## 1. Correction notice

Rev0.1.0's disposition summary transposed the counts for DIRECT_CANDIDATE and PARTIAL_CANDIDATE. Recounting the 25 rows in the companion matrix establishes the correct distribution:

| Mapping disposition | Correct count |
|---|---:|
| DIRECT_CANDIDATE | 7 |
| PARTIAL_CANDIDATE | 6 |
| PARTIAL_CROSS_PHASE_CANDIDATE | 7 |
| NO_DIRECT_WI | 5 |
| **Total** | **25** |

The per-requirement matrix rows and their mappings were not changed. This successor corrects the summary only and preserves Rev0.1.0 unchanged.

## 2. Executive conclusion

**Primary verdict: INSUFFICIENT EVIDENCE to accept the current Batch007 traceability mapping as requirement-specific.**

The current traceability companion has 25 Batch007 rows, all marked `PROPOSED_CANDIDATE`. The current mapping pattern assigns all six PH-11 work items to each of SYS-151–SYS-171 and assigns the full PH-07 work-item set plus PH-09-WI-001 to SYS-172–SYS-175. The mapping note is generic and derived from section-level scope and WI titles; it does not explain the obligation-to-WI relationship for each requirement.

This re-performance proposes narrower candidate links and explicitly marks requirements for which the current Roadmap Rev1.2.0 has no direct WI. It is not a canonical traceability change. No WI is invented or added, and no proposed mapping is accepted.

## 3. Scope and method

- Used only System Contract Rev0.3.0 as the current requirement declaration baseline.
- Used Roadmap Rev1.2.0 as the selected working phase/WI/GATE sequence.
- Re-read the 25 existing traceability rows for SYS-151–SYS-175.
- Compared each obligation with the actual stated objective of the candidate WI, not merely the phase heading.
- Distinguished direct candidate coverage, partial candidate coverage, cross-phase candidate coverage and no direct WI.
- Preserved downstream phase boundaries: this is PH-00/FND-008 research, not PH-07/PH-09/PH-11 implementation or closure.

## 4. Corrected re-performance result

| Mapping disposition | Count | Meaning |
|---|---:|---|
| DIRECT_CANDIDATE | 7 | A Roadmap WI explicitly covers the principal obligation, but approval and verification remain pending. |
| PARTIAL_CANDIDATE | 6 | A WI covers only part of the obligation; additional criteria or ownership remain absent. |
| PARTIAL_CROSS_PHASE_CANDIDATE | 7 | Related work is distributed across more than one phase; the mapping remains a candidate. |
| NO_DIRECT_WI | 5 | No current Roadmap WI directly owns the requirement's material obligation. |
| **Total** | **25** | Every Batch007 ID assessed. |

## 5. Material mapping observations

### SYS-151–SYS-162: risk, security and incident controls

- SYS-151 has no direct WI for high-impact release/acceptance blocking, authorized risk acceptance, waiver scope or expiry. PH-11-WI-001 is only a partial risk/threat-model relation.
- SYS-152 has no direct incident/defect/CAPA/lessons-learned lifecycle WI. Security testing is not a substitute for incident lifecycle ownership.
- SYS-153 maps directly to PH-11-WI-001 (threat model and data classification).
- SYS-154 spans the PH-00 security prerequisite, PH-01 connector boundary and PH-11 classification/security work; no single WI defines the exact pre-processing authorization gate.
- SYS-155 maps directly to PH-11-WI-002 (least privilege).
- SYS-156 maps directly to PH-11-WI-005 (secret handling).
- SYS-157 maps to PH-11-WI-002/003/006 for access control, role separation and tests, but coverage denominator and session lifecycle remain open.
- SYS-158 maps to PH-11-WI-003/004/006 for role separation, evidence/status integrity and abuse tests; external custody and trust-root requirements remain distinct.
- SYS-159 requires untrusted-data/prompt-injection handling across PH-00, PH-01 and PH-11. Roadmap §19 states the prerequisite, but the listed WIs do not explicitly own all transformation and side-effect controls.
- SYS-160 spans connector, parser and extension inventories; PH-01/PH-07/PH-11 WIs cover adjacent parts, but no WI owns the complete inventory and freshness requirement.
- SYS-161 maps partially to PH-11-WI-006 and PH-07-WI-005; dependency analysis, static/dynamic scope and coverage denominator are not explicitly owned.
- SYS-162 has no direct WI for containment, notification/escalation, recovery and post-incident review.

### SYS-163–SYS-171: privacy, confidentiality and IP

- SYS-163 maps directly to PH-11-WI-001 for classification; taxonomy and qualified legal/IP escalation remain unresolved.
- SYS-164 has no direct public-disclosure approval WI binding approval to the exact public artifact/commit.
- SYS-165 has no direct approved-service registry or outbound egress-control WI.
- SYS-166 has no direct purpose/necessity matrix or data-minimization reconciliation WI.
- SYS-167 maps directly to PH-11-WI-005 for retention/deletion controls.
- SYS-168 maps partially to PH-11-WI-005; replica/cache/export/backup/processor propagation and restore behavior are not explicit.
- SYS-169 spans PH-06 provenance and PH-07 extension/dependency governance; license taxonomy and legal rights review are not directly owned.
- SYS-170 has no direct WI for license compatibility and redistribution approval before release bundling.
- SYS-171 has no direct WI for data residency, cross-border transfer and controller/processor obligations.

### SYS-172–SYS-175: architecture

- SYS-172 maps partially to PH-09-WI-001 (core boundaries/APIs). No WI owns the measured workload/NFR profile, alternative comparison, architecture decision authority and reconsideration triggers.
- SYS-173 maps partially to PH-07-WI-001/003 and PH-09-WI-001. No WI owns the full five-field module descriptor and approved module-population/hierarchy reconciliation.
- SYS-174 maps partially to PH-07 interface/compatibility/conformance work and PH-09-WI-001. PH-09-WI-008 is limited to executable-function registration/dispatch and MUST NOT be generalized to all module edges.
- SYS-175 maps partially to domain-model and core-boundary work. No WI owns the module-to-authoritative-entity/field map, write permissions, transaction boundaries, conflict semantics and reconciliation.

## 6. Required interpretation

1. A phase-level relationship is not a WI-level traceability proof.
2. A WI that covers one part of a compound requirement cannot be represented as full coverage.
3. An empty/direct-WI gap must remain visible; it must not be hidden by assigning every WI in a phase to every requirement.
4. Adding or changing Roadmap WIs is a normative/Owner-controlled change and is not authorized by this research.
5. The current traceability CSV remains unchanged. This re-performance is a separate proposed companion pending review.

## 7. Findings and next action

This re-performance refines the evidence behind the existing Batch007 traceability findings. No new finding ID is created. Existing F-B007-TM-001 through F-B007-TM-007 and F-B007-ARC-001 through F-B007-ARC-009 remain OPEN.

Next bounded action: prepare an Owner-decision-neutral gap package listing the five no-direct-WI requirements and the partial-coverage obligations, with candidate decision questions. Do not write new WIs into Roadmap Rev1.2.0 or populate Owner-controlled fields.

## 8. Status

- Current Contract Rev0.3.0 used as sole active requirement baseline: VERIFIED.
- Batch007 traceability rows assessed: 25/25.
- Existing generic candidate mappings accepted: 0/25.
- Re-performed mapping: proposed only; no canonical changes.
- Roadmap WI gaps: 5 no-direct-WI requirements; additional partial-coverage gaps recorded.
- FND-008 execution: NOT EXECUTED.
- Batch007: OPEN / INCOMPLETE_DRAFT.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN.
- Independent Audit: NOT STARTED.
- PH-01: NOT AUTHORIZED.

**End of Rev0.1.1 DRAFT.**
