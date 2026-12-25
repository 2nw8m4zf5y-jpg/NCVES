# NCVES ID Universe — Stage 0 Discovery Addendum 003

**Document ID:** NCVES-ID-STAGE0-ADD-003  
**Revision:** 0.1.0  
**Status:** DRAFT / ENGINEERING OBSERVATIONS / NO NORMATIVE EFFECT  
**Prepared:** 2026-12-25  
**Target branch:** engineering/ncves-id-universe-layered-20261225  
**Parent plan:** NCVES-PLAN-ID-001 Rev0.1.0  
**Purpose:** Record the next source-coverage increment and establish a provisional family taxonomy. This addendum does not freeze the baseline, approve any namespace, allocate production IDs, or close an audit finding.

## 1. Executive result

Stage 0 continued against the exact source branches, not merely the nine-file ID-universe work branch. The current inspected trees contain:

| Repository | Exact source ref | Commit | Tree entries | Blob files | Truncated |
|---|---|---|---:|---:|---|
| NCVES | engineering/ncves-audit031-remediation-20261225-v2 | 85883a9d79e9cb0f62354aae2eba9a64f1d6ddcb | 222 | 204 | No |
| Documents | engineering/ncves-audit031-remediation-20261225-v2 | 6e447a08a9ea2c4ef19d9964a2a385812e0a5be8 | 287 | 272 | No |
| NAGAPLAS-EAX | conversation-archive/bootstrap | ae61d15c22d34dd0fd2b6fd8e8ec406ced4605bf | 1,029 | 1,009 | No |

These are file-tree coverage counts, not counts of identifiers or logical objects. They do not prove every historical branch, Git object, external system or deleted artifact was inventoried.

The prior addendum's 512 registered-record subtotal remains a provisional Rev1.2-aligned subtotal only. It must not be added to document IDs, references, aliases, examples, reports or archive-record counts without classification and de-duplication.

## 2. Source recovery and roadmap status

The EAX conversation stream `conv-20261222-uits-integration-001` was recovered through records EAX-NCVES-117 through EAX-NCVES-121. The latest verified archive head before this work was `ae61d15c22d34dd0fd2b6fd8e8ec406ced4605bf`; records 117–121 were read back, including the corrected 512 subtotal and the unresolved Stage 0 actions.

Roadmap source reconciliation is refined, not closed:
- NCVES source branch `engineering/ncves-audit031-remediation-20261225-v2` contains `ROADMAP.md` Rev1.0.0 (blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`).
- Documents branch `docs/ncves-universal-roadmap-rev1.2.0-20261224` contains `ncves отчеты/дорожные карты/NCVES_UNIVERSAL_ROADMAP_Rev1.2.0.md` (blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`).
- NCVES reference catalogue Rev1.2.0 is blob `fca850ea86d2925b52462286c36350ec3cd8db66`.
- NCVES Universal System Contract Rev0.3.0 identifies Rev1.2.0 as its alignment target (blob `e6a0bf2f11ac32467db93595202566b9e96cc575`).
- Both roadmap files remain DRAFT / OWNER REVIEW REQUIRED and no owner acceptance was observed.

Therefore Rev1.2.0 is the better-supported *technical alignment candidate* for the Rev0.3.0 contract and matching catalogue, but it is not an owner-approved governing baseline. IDU-001 / IDU-008 remain OPEN pending explicit owner selection. Do not silently rewrite the NCVES source branch's ROADMAP.md or normalize the six differing Work Item IDs.

## 3. Additional native/document-control families observed

The following document-control identifiers were read directly from the NCVES source documents:
- `NCVES-RM-UNIVERSAL-001` — roadmap.
- `NCVES-CON-SYS-001` — universal system contract.
- `NCVES-STD-ID-001` — identity and traceability standard.
- `NCVES-ARCH-DM-001` — conceptual data model.
- `NCVES-STD-LC-001` — lifecycle/state-machine specification.
- `NCVES-STD-EVD-001` — source/evidence provenance specification.
- `NCVES-STD-WP-001` — work-package and roadmap model.
- `NCVES-ORC-REG-001` — Oracle registry instantiation plan.
- `NCVES-REQ-STK-001` — stakeholder needs register.

These nine values are document-control IDs. They are not additional rows in the 512 registered-record subtotal. The inventory is not yet a full count of all document-control IDs across the repository.

## 4. Provisional family taxonomy

The new candidate family catalogue distinguishes:
1. Existing native register objects: NCVES-SYS, PHASE, WORK_ITEM, GATE, FND acceptance tests, ODR, SN.
2. Document-control identities: NCVES-* IDs embedded in document metadata.
3. Audit/report identities: NCVES-AUDIT-* report-series identifiers and audit finding/defect identifiers. Report filenames alone are not proof that each identifier denotes a distinct domain object.
4. Research and execution identities: session, source, revision, location, item, requirement, question, assumption, hypothesis, scenario, evaluation, Oracle, evidence, review, work-package activation and run identities proposed by the draft standard/model. Their proposal is not evidence of allocated instances.
5. UITS implementation namespace catalogue: 13 proposed namespace entries, distinct from the 31 proposed prefix tokens. Neither is approved.
6. EAX archive records: the recovered stream has 121 numbered records through EAX-NCVES-121, with earlier EAX-UITS records also present. These are archive records, not NCVES product objects.
7. External and legacy identities: ADR-006, NAGAPLAS function IDs, R-/F-/AUD-/DEP-style legacy identifiers, Git commit/blob/tree IDs, workflow/run/job/artifact IDs and external references. These must be kept in separate typed classes and must not be converted into native NCVES object counts by string matching.

The companion CSV is a candidate taxonomy and evidence index, not a complete occurrence ledger. A family with UNKNOWN count remains open and is not assigned an invented total.

## 5. Confirmed design-level identity distinctions

The inspected draft Identity Standard Rev0.1.0 and Conceptual Data Model Rev0.1.0 distinguish:
- ResearchProject, ResearchSession, SourceArtifact, SourceRevision, SourceLocation, SourceItem and ResearchItem.
- Requirement, Question, Assumption, Hypothesis, Finding and Decision.
- Roadmap, Phase, WorkItem and WorkPackageActivation.
- Scenario, EvaluationMethod, Oracle and OracleBinding.
- EvidenceRecord/EvidenceBundle, Review and Report.
- Defect and ChangeEvent.
- Actor/Role, Capability, Function, FunctionInvocation, Extension and MethodPack.
- Typed relationship records with their own identity and provenance.

These are modeled entity classes, not proof of populated ID instances. The Oracle registry schema contains fields but the prior source plan states zero Oracle instance rows; no Oracle population count is inferred.

## 6. Namespace collision and mapping risks remain open

- IDU-002: the 13 proposed UITS namespaces do not explicitly cover every existing native register family.
- IDU-005: the 31 proposed prefix tokens have no approved crosswalk to the 13 catalogue entries.
- IDU-007: FND is overloaded between Finding in the draft standard and Foundation Acceptance Test in the existing native register. Preserve FND-001…055 as existing test IDs; do not rename or re-interpret them.
- Document-control IDs and EAX archive IDs must not be mapped to product object namespaces merely because their strings share a prefix.

## 7. Layer 1 implications

The first Layer 1 batch L1-B001 remains source-occurrence observed only. This addendum does not classify all its references or complete its per-ID occurrence search.

Before freezing the Layer 1 baseline:
1. complete a deterministic candidate-ID occurrence scan over the pinned 204 NCVES files, 272 Documents files and 1,009 EAX files, or explicitly record exclusions and unavailable historical sources;
2. preserve each occurrence's repository, ref, commit, path, blob, location and surrounding context;
3. classify each occurrence as CANONICAL_OBJECT, DOCUMENT_ID, REFERENCE, ALIAS, EXAMPLE, TEMPLATE, EXTERNAL_ID, GIT_OBJECT, ARCHIVE_RECORD or UNKNOWN;
4. deduplicate logical objects without deleting occurrence evidence;
5. separate exact object count from occurrence count and source-file count;
6. include source coverage gaps and unindexed/private/deleted history in the uncertainty register;
7. expand Layer 1 batches in deterministic groups of 25 only after the baseline membership rules are stable.

## 8. Updated Stage 0 findings

- IDU-001 / HIGH — OPEN: Rev1.0 vs Rev1.2 authority and owner baseline selection unresolved.
- IDU-002 / HIGH — OPEN: 13 UITS namespaces lack explicit coverage for all native families.
- IDU-003 / HIGH — OPEN: production registries remain empty/inactive in the previously pinned UITS snapshot; refresh exact pins before relying on them.
- IDU-004 / MEDIUM — OPEN: source snapshot registry requires fresh source pins before any pilot.
- IDU-005 / MEDIUM — OPEN: no approved 31-token to 13-namespace crosswalk.
- IDU-006 / MEDIUM — OPEN: Engineering CI is not independent Auditor retest.
- IDU-007 / HIGH — OPEN: FND semantic collision.
- IDU-008 / HIGH — OPEN: six Work Item additions between Rev1.0 and Rev1.2 change candidate membership.
- IDU-009 / HIGH — OPEN: source corpus is split across repository branches.
- IDU-010 / HIGH — NEW: repository tree coverage is now quantified, but identifier occurrence extraction and object/reference classification have not yet been executed across every file. Tree enumeration must not be represented as a completed ID scan.

## 9. Decision and status

**Verdict: CONDITIONAL.** Continue Stage 0 and Layer 1 engineering discovery. Do not freeze the baseline, start the Auditor review, advance to Layer 2, approve namespaces, migrate native IDs or activate production allocation.

Stage 0: IN PROGRESS.  
Layer 1: IN PROGRESS.  
L1-B001: SOURCE OCCURRENCES OBSERVED; NOT CLOSED.  
Auditor: NOT STARTED.  
Production UITS allocation: DISABLED.  
Owner baseline decision: PENDING.

No protected branch, accepted normative document, owner decision register or production registry was modified by this addendum.
