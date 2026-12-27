# NCVES Batch007 Historical Source Recovery Addendum — Roadmap Precursor and Contract Lineage

**Artifact ID:** NCVES-FND008-B007-SOURCE-RECOVERY-ADDENDUM-001  
**Revision:** Rev0.2.0 DRAFT / ENGINEERING RESEARCH / NOT ACCEPTED  
**Date:** 2026-12-27  
**Scope:** NCVES-SYS-151–NCVES-SYS-175  
**Normative effect:** NONE  
**Supersedes for current research navigation:** Historical Source Recovery Addendum Rev0.1.0 (immutable predecessor).

## 1. Executive conclusion

**Primary verdict: INSUFFICIENT EVIDENCE** for root-origin attribution and accepted stakeholder-need mapping across SYS-151–SYS-175.

This pass establishes a more precise documentary lineage:

1. All 25 exact requirement declarations are present in System Contract Rev0.1.0.
2. All 25 declarations are byte-for-byte text-identical in Contract Rev0.2.0 and Rev0.3.0. The comparison covered 25/25 IDs in each revision.
3. Contract Rev0.1.0 was added as a new file by commit `4f27196a87be0ce74afdb3d901c71496809046d2` at 2026-12-24T07:22:22Z. Its parent commit `024dcf477a6681d2a554bcb8fad97b279aa735e9` does not contain that contract path. This is the earliest located contractual appearance, not proof that no earlier draft or authoring source exists.
4. The parent commit contains `ROADMAP.md` with blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, the same content now preserved as historical Roadmap Rev1.0.0. The first Contract says Roadmap Rev1.0.0 is its governing roadmap. The Roadmap provides a direct textual precursor for SYS-172, partial scope/design precursors for several security and architecture requirements, and no located clause-level predecessor for others.
5. The earlier Prompt 002 source is a different, non-approved NCVES mandate for a contract-verification/engineering system. It is not the same system scope as the universal research platform. Its exact content equals the archived EAX owner record 115, but that identity does not make it the origin of the later SYS-151–175 declarations.
6. The located 15-row PH-00 Owner Decision Register draft contains no decision scoped to SYS-151–175. Its 19-row reconciliation file adds only proposed ODR candidates 016–019; none is inserted into the controlled 15-row draft and no Owner disposition is recorded.
7. A separate non-PH-00 SYS-172–187 traceability proposal overlaps SYS-172–175. It is explicitly DRAFT / PROPOSAL ONLY / NOT OWNER APPROVED and does not authorize mappings or supersede Batch007.

Accordingly, **root origin remains UNKNOWN / NOT ESTABLISHED for 25/25; accepted DERIVES_FROM relations remain 0; accepted stakeholder links remain 0; scoped Owner decisions remain 0 in the located draft register**. The Roadmap precursor crosswalk is contextual evidence, not an accepted source-origin record.

## 2. Research charter and questions

**Research ID:** NCVES-RSCH-B007-SRC-038

**Objective:** recover the earliest located primary documentary lineage for SYS-151–175; distinguish exact source derivation from thematic predecessor coverage; check Owner-decision records; identify cross-context drafts that overlap the current Batch007 scope.

**Research questions**
- RQ-01: What is the earliest located contract revision containing the exact SYS-151–175 declarations?
- RQ-02: Were the declarations changed between Contract Rev0.1.0, Rev0.2.0 and Rev0.3.0?
- RQ-03: Which requirements have a direct or partial predecessor in the historical Roadmap Rev1.0.0?
- RQ-04: Does the earlier Prompt 002 establish the origin of the universal-system requirements?
- RQ-05: Does the located Owner Decision Register record any decision scoped to SYS-151–175?
- RQ-06: Does a separate non-PH-00 proposal overlap SYS-172–175, and what authority does it claim?

**Scope and exclusions**
- Included: current NCVES working branch tree and pinned blobs; Contract Rev0.1.0/0.2.0/0.3.0; historical Roadmap Rev1.0.0; Prompt 002 at its exact historical Documents commit; EAX owner record 115; the located PH-00 Owner Decision Register draft and its reconciliation proposal; the located non-PH-00 SYS-172–187 proposal; Batch007 rationale and current package artifacts.
- Excluded: exhaustive traversal of every historical branch, every EAX conversation stream, private or off-repository drafts, all external standards and all possible owner communications. No exhaustive-search claim is made.
- No normative source, Register, Worksheet, Contract, Roadmap, Owner Decision or Owner-controlled field was changed.

## 3. Pinned source inventory

| Source | Exact identity | Use and limitation |
|---|---|---|
| Contract Rev0.1.0 | `2nw8m4zf5y-jpg/NCVES`; `specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.1.0.md`; blob `120407d9cd749348f0de242bd045beba831f4d7b` | Earliest located contract containing all 25 declarations. |
| Initial contract commit | `4f27196a87be0ce74afdb3d901c71496809046d2`; 2026-12-24T07:22:22Z | Adds Rev0.1.0 as a new file. GitHub signature verification reports unsigned; commit attribution is not cryptographic authorship proof. |
| Parent of initial contract commit | `024dcf477a6681d2a554bcb8fad97b279aa735e9` | Contract path absent; `ROADMAP.md` exists with the historical Roadmap blob below. |
| Roadmap Rev1.0.0 | `ROADMAP.md` in the parent tree; current preserved path `specifications/historical/NCVES_UNIVERSAL_ROADMAP_Rev1.0.0_HISTORICAL.md`; blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab` | Historical predecessor and context. Status DRAFT / OWNER REVIEW REQUIRED / normative effect NONE. |
| Contract Rev0.2.0 | blob `8ad3d83dea15ead366177ce516c861ca3ce90764` | Declaration comparison. |
| Contract Rev0.3.0 | blob `e6a0bf2f11ac32467db93595202566b9e96cc575` | Declaration comparison; selected working Contract remains DRAFT. |
| Prompt 002 | Documents commit `ecbdbd8784aa63882b3ae900c39596fce8a330b3`; `Prompts/002_NCVES.md`; blob `cdd575404e3501025fb6ebb32f206177e1c6e140`; 1,444 lines | Earlier owner-authored but non-approved NCVES engineering mandate; distinct system scope. |
| Prompt 002 EAX owner record | Stream `conv-20261213-sec001-docs-6c8f2a91`; record 115; blob `f730206d27893c4e765ff4326b9ecffd4bc65957` | Exact content equality with Prompt 002 was rechecked: 40,168 characters on each side. |
| Owner Decision Register draft | `specifications/governance/NCVES_PH00_OWNER_DECISION_REGISTER_Rev0.1.0_DRAFT.csv`; blob `62b984a8d950c4e67fbe8ae4ff39af6be4614fda` | 15 existing PH-00 decision rows; no SYS-151–175 reference. Draft, not an approved decision register. |
| Owner Decision reconciliation | `specifications/governance/NCVES_PH00_OWNER_DECISION_RECONCILIATION_Rev0.2.0_DRAFT.csv`; blob `ff69069ec67f8850df6bf90cbdee3ef09c22923e` | 19 rows: 15 existing records plus 4 proposed candidates; no SYS-151–175 reference; proposed candidates remain unapproved. |
| Non-PH-00 traceability matrix | `research/non-PH00/NCVES_NONPH00_SYS172_187_TRACEABILITY_RECONCILIATION_MATRIX_Rev0.1.1_DRAFT.csv`; blob `b638a1d0ff91ef910956308b7dca7a06c9b51f61` | 16-row proposal, including SYS-172–175; owner approval pending. |
| Non-PH-00 reconciliation report | `research/non-PH00/NCVES_NONPH00_SYS172_187_TRACEABILITY_RECONCILIATION_Rev0.1.0_DRAFT.md`; blob `0e175306f976de0a31e9d2736c2c72092e6ad592` | Desk reconciliation explicitly marked proposal-only and non-normative. |
| Current rationale matrix | `research/PH00/NCVES_SYS288_BATCH007_RATIONALE_VALIDATION_EVIDENCE_MATRIX_Rev0.2.0_DRAFT.csv`; blob `8a9f2ead8b50fdf98646b82e7cfc62da4b40040c` | 25/25 rows remain inference-only from requirement declarations; owner/source fields remain pending. |

## 4. Contract declaration lineage

The exact declaration text for each ID from NCVES-SYS-151 through NCVES-SYS-175 was extracted from Contract Rev0.1.0, Rev0.2.0 and Rev0.3.0 and compared by exact string equality.

**Observed result:** 25/25 IDs exist in all three revisions; all 25 declaration strings match Rev0.1.0 exactly in Rev0.2.0 and Rev0.3.0.

The declarations first appear in the located Rev0.1.0 contract file. Its initial Git commit adds the file; the parent does not contain the path. This pins the earliest located contract appearance but does not establish who first conceived each clause, whether earlier working drafts existed outside the inspected history, or whether the owner explicitly approved the clauses. Contract status remains DRAFT / OWNER APPROVAL REQUIRED.

## 5. Roadmap Rev1.0.0 predecessor analysis

The Roadmap Rev1.0.0 is the strongest located earlier universal-system design source. The requirement-by-requirement analysis is recorded in the companion **Roadmap Precursor Crosswalk Rev0.1.0 DRAFT** (25 rows).

Key observations:
- **SYS-172:** direct textual predecessor. Roadmap §7 recommends starting as a modular monolith unless evidence demonstrates a need for separate processes; §13 repeats the modular-monolith starting hypothesis. This is a source-context link, not proof of a measured architecture decision or Owner acceptance.
- **SYS-153, SYS-155, SYS-156, SYS-158, SYS-163, SYS-164 and SYS-167:** partial direct-scope predecessors in PH-11 and/or §14. The Roadmap identifies threat model/data classification, least-privilege access, secret handling, evidence/status integrity, unauthorized-change testing, public-repository restrictions and retention/deletion policies. It does not contain the full detail later present in the Contract declarations.
- **SYS-154, SYS-157, SYS-160, SYS-161, SYS-169, SYS-173 and SYS-174:** partial or related predecessors only. The Roadmap provides adjacent data-classification, access, extension, adapter, provenance, module and interface concepts, but not the complete requirement obligations.
- **SYS-151, SYS-175:** related themes only; the Roadmap does not state the later high-impact risk acceptance rule or authoritative-data ownership/conflict-prevention requirement.
- **SYS-152, SYS-159, SYS-162, SYS-166, SYS-168, SYS-170 and SYS-171:** no clause-level predecessor located in the reviewed Roadmap text. No semantic derivation is inferred from generic governance, source management or privacy themes.

These classifications do not create accepted `DERIVES_FROM` relations. They record only the observed content of one pinned historical Roadmap.

## 6. Prompt 002 scope distinction

Prompt 002 is an earlier NCVES engineering mandate for a unified contract-verification and engineering system. It is marked RESEARCH AND ARCHITECTURE DEVELOPMENT MANDATE / NOT APPROVED. The later universal research platform has a different product mission and roadmap.

The historical lexical probe in Addendum Rev0.1.0 tested selected requirement-specific phrases against the exact Prompt 002 source. It found no literal matches for the selected detailed risk, incident/CAPA, threat-model, least-privilege, data-lifecycle and modular-architecture terms. The single `secrets` match concerns a restriction on changing repository settings/secrets, not the later SYS-156 storage rule. Generic `conflicting` matches do not establish clause-level derivation.

**Disposition:** Prompt 002 is a historical NCVES predecessor in a different scope. It is not accepted origin evidence for SYS-151–175. The exact equality between its file and EAX record 115 establishes content identity only.

## 7. Owner Decision review

The located 15-row Owner Decision Register draft contains PH-00 decisions ODR-PH00-001 through ODR-PH00-015. None references SYS-151–SYS-175. The 19-row reconciliation artifact adds proposed candidates ODR-PH00-016 through ODR-PH00-019, but those rows are explicitly proposals and are not inserted into the 15-row draft register. No owner disposition is recorded for them.

This is a bounded result for the located draft artifacts, not proof that no relevant owner communication exists in any uninspected branch, conversation or external record.

**Disposition:** no scoped Owner decision is established by the inspected register artifacts. Do not populate Owner-controlled fields or infer decisions from the Contract or Roadmap.

## 8. Cross-context non-PH-00 overlap

A separate non-PH-00 desk reconciliation examines SYS-172–SYS-187 and proposes typed traceability relationships for design coverage, implementation ownership, supporting dependencies and verification ownership. Its report explicitly states SOURCE-BASED DESK RECONCILIATION COMPLETE / PROPOSAL ONLY, normative effect NONE, Owner Decisions 0, and Auditor review NOT EXECUTED.

SYS-172–SYS-175 therefore appear in two distinct draft contexts:
1. FND-008 Group 07 / Batch007, where they are four of the 25 current requirements under PH-00 research; and
2. the separate non-PH-00 SYS-172–187 traceability proposal.

This overlap is not an Owner-approved mapping, phase transition, sequence waiver or authority to continue Batch008. Preserve both artifacts. A later reconciliation must identify the relationship and disposition without silently importing the non-PH-00 proposal into Batch007 or PH-00.

**New package finding:** `NCVES-B007-REC-F005` records this cross-context overlap as an open reconciliation item.

## 9. Updated evidence and status

| Claim | Result |
|---|---|
| Exact declaration present in Contract Rev0.1.0 | VERIFIED — 25/25 |
| Exact declaration unchanged in Rev0.2.0 and Rev0.3.0 | VERIFIED — 25/25 |
| Earliest located contract appearance | VERIFIED — Rev0.1.0 file added in commit `4f27196a87be0ce74afdb3d901c71496809046d2` |
| Earlier Roadmap precursor | OBSERVED — direct for SYS-172; partial/related for selected others; none located for several IDs |
| Prompt 002 exact content equality with EAX record 115 | VERIFIED — 40,168 characters |
| Prompt 002 as origin of universal SYS-151–175 | NOT ESTABLISHED |
| Scoped Owner decisions in located draft register | NOT LOCATED — 0/25 |
| Accepted stakeholder needs | NOT ESTABLISHED — 0 accepted |
| Accepted `DERIVES_FROM` relations | 0 |
| Non-PH-00 SYS-172–187 proposal | OBSERVED — draft/proposal only; Owner approval pending |
| Root origin | UNKNOWN / NOT ESTABLISHED — 25/25 |

The existing Rationale/Validation Matrix Rev0.2.0 remains unchanged. Its 25/25 `INFERENCE_FROM_REQUIREMENT_DECLARATION_ONLY` classification describes the absence of primary/stakeholder rationale in the source Register/Worksheet fields. The new Roadmap crosswalk adds historical design context but does not upgrade those fields or establish stakeholder need.

## 10. Limitations and adversarial checks

- The initial Contract commit is unsigned; the GitHub commit author field is not a cryptographic signature or proof of original authorship.
- A file's first appearance in the inspected repository history is not proof that no earlier local, private, external or unsearched branch draft existed.
- The current-branch tree search for decision-register paths is not a search of every historical branch or every owner conversation.
- Roadmap work-item coverage is not the same as requirement origin, stakeholder need, approved phase mapping, implementation ownership or verification ownership.
- Similar wording is not sufficient for a `DERIVES_FROM` relation without a controlled source lineage.
- The non-PH-00 proposal is not independent confirmation of the PH-00 Batch007 mapping; it shares the same project sources and is explicitly proposal-only.

## 11. Next bounded work

1. Continue primary-source recovery across selected historical NCVES branches and archived owner records, recording exact branch/path/commit/blob and search boundary.
2. Inspect the remaining relevant architecture/model artifacts for SYS-172–175 and reconcile the non-PH-00 proposal with Batch007 as a cross-context draft only.
3. Continue row-level rationale/validation review for SYS-151–175. Do not promote Roadmap themes to accepted stakeholder need or Owner rationale.
4. Preserve UNKNOWN wherever no primary source, stakeholder record or Owner decision is located.
5. Keep Batch007 OPEN / INCOMPLETE_DRAFT; do not start Batch008/Batch009 or PH-01.

No tests, CI, security scan, SUT verification, Oracle execution, Independent Audit, Owner acceptance, implementation, merge or release occurred in this research package.

**End of Rev0.2.0 DRAFT.**
