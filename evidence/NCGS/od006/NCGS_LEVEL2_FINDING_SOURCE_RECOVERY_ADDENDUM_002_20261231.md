# NCGS Level 2 — Finding Source Recovery Addendum 002

Date: 2026-12-31
Status: HISTORICAL FINDING REGISTER SNAPSHOT RECOVERED / AUDIT-064 43-ROW REGISTER NOT REPLACED / ACCEPTANCE RUBRIC RESTORATION STILL OPEN.
Authority: Evidence recovery only. No Owner decision, Auditor finding disposition, normative amendment or closure is made here.

## 1. New source recovered

The prior addendum established that EAX issues #132, #134 and #136 preserve the stable finding identities. A further repository search located a historical copy of the NCGS Findings Register in the Documents PR #4 source snapshot:

- Repository: 2nw8m4zf5y-jpg/Documents
- Branch: contracts/120-functions-and-ai-copilot-20261213
- Branch HEAD: 6400f3a699eaf22bbdda492a0d254a5d7a7cc3de
- Path: contracts/NCGS/research/eax-snapshot/docs/ncgs/NCGS_FINDINGS_REGISTER.md
- Git blob: f9c58b571b55f22703c463cd6d7451e7e3d83e39
- Snapshot length: 72,921 characters.

This is a historical EAX research snapshot embedded in the PR #4 branch. It is not the active canonical path on Documents/main, is not the pinned Audit 064 43-row Findings Register, and is not authorized to replace or rewrite Auditor-owned records. It is additional source evidence for Researcher/Auditor restoration.

## 2. Source cross-checks

The snapshot contains the full finding headings and source excerpts for:
- NCGS-F-006 — HIGH, "Document-control fields conflict with immutable normative identity"; historical disposition CORRECTED IN PROPOSAL / SYNC_VERIFIED / OWNER APPROVAL PENDING.
- NCGS-F-008 — MEDIUM, "CI declared date/time formats without asserting them"; historical disposition CORRECTED IN PROPOSAL / SYNC_VERIFIED / OWNER APPROVAL PENDING.
- NCGS-F-010 — HIGH, "Relation schema cannot represent every normative dependency-edge field"; historical disposition DISCOVERED, later updated in the same snapshot to INTEGRATED CANDIDATE TESTS PASS / OWNER POLICY OPEN / NOT NORMATIVE.

The corresponding EAX issues independently preserve stable IDs and original issue bodies:
- #132: https://github.com/2nw8m4zf5y-jpg/NAGAPLAS-EAX/issues/132
- #134: https://github.com/2nw8m4zf5y-jpg/NAGAPLAS-EAX/issues/134
- #136: https://github.com/2nw8m4zf5y-jpg/NAGAPLAS-EAX/issues/136

The snapshot's issue index maps NCGS-F-006 to #132, NCGS-F-008 to #134 and NCGS-F-010 to #136. Issue bodies and the historical snapshot are mutually consistent on identity, title and severity. This cross-check does not establish that the current 43-row Audit 064 register has been authoritatively amended.

## 3. F-010 research detail recovered

The historical snapshot contains subsequent F-010 research updates beyond the initial issue body. They identify these policy questions as still underspecified:
1. whether dependency_type is required for every edge;
2. which relation types require reciprocal links;
3. whether exit_condition must be machine-evaluable or structured;
4. the authoritative source of requirement-ID inventories;
5. HARD_PREREQUISITE activation/bootstrap readiness;
6. integration with the separate F-007 nested-schema extension policy.

It also records EAX-only candidate schemas and graph-oracle tests, not a normative Documents patch. The snapshot's later update reports candidate tests passing on EAX-specific SHAs; those results do not prove execution on the current Documents Rev0.4.0 candidate.

## 4. Reconciliation against current Owner-approved OD-006

Owner Decision ENG-NCGS-OD-006 is now applied in the Documents engineering candidate:
- one unified edges[] collection;
- distinct required relation_type and dependency_type axes;
- required source/target contract, revision and requirement bindings;
- target_revision equal to target.revision;
- owner, version, rationale, exit_condition and relation-specific control fields;
- HARD_PREREQUISITE cycle resolution, forbidden SUPERSEDES cycles and reciprocal parent/child declarations.

The current five-entry index has no populated edges, so no populated-edge migration was needed. This is a bounded implementation response to the original F-010 schema gap.

The following remain unproven or policy-open:
- existence of each referenced requirement ID against an authoritative requirement catalogue;
- a complete reciprocity matrix for relation types beyond the explicit parent/child rule;
- structured/machine-evaluable semantics for exit_condition;
- lifecycle/bootstrap readiness semantics beyond the implemented hard-cycle guard;
- F-007 nested extension closure policy;
- compatibility with external consumers or previously populated edge datasets;
- Python, Draft 2020-12 runtime and CLI execution on the exact current candidate SHA.

OD-006 does not close F-010. The Auditor closeout's reference to remaining split-rubric issues is not itself a complete acceptance checklist. No exact split-rubric acceptance criteria were found in the recovered issue bodies or the located historical snapshot. Engineering will not invent them.

## 5. Pinned register status and required disposition

The pinned Audit 064 43-row Findings Register remains blob 5289dd9c22fd03ead5d1b20511e5665ff5b5eb9e. It still has no canonical rows for F-006, F-008 or F-010. The existing 19-occurrence mapping and its three RESTORE_REQUIRED dispositions remain unchanged.

New evidence makes the source-restoration task better grounded, but does not authorize Engineering to edit the Auditor-owned register. Required next action:
1. Researcher/Auditor compares this exact historical snapshot and EAX issues against the original Auditor finding artifacts.
2. Researcher/Auditor restores or formally dispositions each canonical row and supplies exact finding-specific acceptance criteria, especially the F-010 split-rubric.
3. Independent Auditor verifies those rows and criteria against original evidence.
4. Engineering then reconciles the 19 references and links accepted criteria to exact implementation/test evidence.

## 6. Non-claims

- This artifact is not a canonical Findings Register.
- No missing finding was silently inserted into the 43-row register.
- No issue was closed or severity/status changed.
- Historical EAX candidate CI is not current Documents CI.
- OD-006 implementation is not independent F-010 closure.
- NCGS Level 2 remains IN PROGRESS / NOT ACCEPTED / NOT VALIDATED.


## 5. Live EAX issue-source recheck — 2027-01-01

The three source issues remain OPEN in NAGAPLAS-EAX. Their exact issue bodies and Engineering acknowledgement comments were re-read.

| Finding | Source issue | Comment evidence | Current source disposition |
|---|---|---|---|
| NCGS-F-006 | https://github.com/2nw8m4zf5y-jpg/NAGAPLAS-EAX/issues/132 | Comment 7713921502, 2026-12-14T21:07:22Z | CORRECTED IN PROPOSAL / SYNC_VERIFIED / OWNER APPROVAL PENDING; acknowledgement is not closure. |
| NCGS-F-008 | https://github.com/2nw8m4zf5y-jpg/NAGAPLAS-EAX/issues/134 | Comment 7713924625, 2026-12-14T21:07:29Z | CORRECTED IN PROPOSAL / SYNC_VERIFIED / OWNER APPROVAL PENDING; acknowledgement is not closure. |
| NCGS-F-010 | https://github.com/2nw8m4zf5y-jpg/NAGAPLAS-EAX/issues/136 | Comment 7713927870, 2026-12-14T21:07:36Z | INTEGRATED CANDIDATE TESTS PASS / OWNER POLICY OPEN / NOT NORMATIVE; acknowledgement is not closure. |

Technical distinction:
- F-006 issue source concerns separating immutable revision identity from mutable document-control metadata. The Rev0.4.0 candidate contains §29.1 wording directing replacement of §9 item 1, but §9 still displays the original wording. This is a DRAFT proposal correction, not Owner-approved normative closure.
- F-008 issue source concerns actual assertion of all 12 declared date/date-time schema fields. The current engineering candidate did not previously include the seven core schema files or a FormatChecker-backed test. A focused candidate implementation is now added in commit 0c20682e3c871078f1d8a30359c8bb4fa2dc2513; CI run #102 is pending at this addendum's creation.
- F-010 issue source requires relation edges to carry source_requirement_id, target_requirement_id and exit_condition, with tests. The current candidate index schema and validator implement typed edges and graph checks; CI run #101 passed 48 tests. The issue body does not provide the full Auditor split/merge rubric; canonical finding row and Owner policy remain unresolved.

The current 43-row canonical Auditor Findings Register snapshot does not contain F-006, F-008 or F-010. No Auditor-owned canonical register was edited. Researcher/EAX issue bodies are preserved as source evidence, not substituted for the missing canonical Auditor records.
