# NCGS-F-006 / F-008 / F-010 — Live Source Recheck and Engineering Disposition

Date: 2027-01-01
Scope: evidence-only recheck of NAGAPLAS-EAX source issues and current Engineering candidate.
Authority: NCGS mandate; existing Owner decisions OD-005/OD-006. No normative contract or Auditor-owned register change is made.

## 1. F-006 — immutable identity vs mutable document-control metadata

Source: https://github.com/2nw8m4zf5y-jpg/NAGAPLAS-EAX/issues/132
Issue state: OPEN.
Engineering acknowledgement: comment 7713921502 (2026-12-14T21:07:22Z), disposition CORRECTED IN PROPOSAL / SYNC_VERIFIED / OWNER APPROVAL PENDING.

The issue requires immutable revision identity to be separated from mutable status/reviewer/date metadata, with history preserved. The current Rev0.4.0 candidate includes §29.1 text instructing replacement of §9 item 1; the original §9 item 1 text remains in the draft. This is a proposal-level correction only. No Owner approval or normative closure is evidenced.

Required external action: Researcher/Auditor restore the canonical finding row or record formal disposition; Owner approval is required before normative effect.

## 2. F-008 — JSON Schema date/date-time format assertion

Source: https://github.com/2nw8m4zf5y-jpg/NAGAPLAS-EAX/issues/134
Issue state: OPEN.
Engineering acknowledgement: comment 7713924625 (2026-12-14T21:07:29Z), disposition CORRECTED IN PROPOSAL / SYNC_VERIFIED / OWNER APPROVAL PENDING.

The issue identifies that format keywords were declared but not asserted because Draft202012Validator was used without FormatChecker. The Rev0.3.2 proposal evidence on PR #4 is not equivalent to current Rev0.4.0 candidate verification. The current candidate previously had no seven-core-schema FormatChecker regression test. A new focused test and dependency change were added in commit 0c20682e3c871078f1d8a30359c8bb4fa2dc2513:
- jsonschema[format]==4.23.0;
- seven core schema files restored as candidate support files;
- FormatChecker-backed assertions for all 12 declared date/date-time fields;
- valid and invalid samples tested for each field.

CI run #102 passed 50 tests on exact candidate SHA 0c20682e3c871078f1d8a30359c8bb4fa2dc2513; all 12 declared date/date-time fields were asserted with FormatChecker. F-008 must not be marked CI-verified until that run succeeds and its logs are read back.

## 3. F-010 — typed relation edges and split/merge criteria

Source: https://github.com/2nw8m4zf5y-jpg/NAGAPLAS-EAX/issues/136
Issue state: OPEN.
Engineering acknowledgement: comment 7713927870 (2026-12-14T21:07:36Z), disposition INTEGRATED CANDIDATE TESTS PASS / OWNER POLICY OPEN / NOT NORMATIVE.

The issue specifically requires source_requirement_id, target_requirement_id and exit_condition in relation edges. The current candidate schema/validator implement typed edges, exact target revisions, dependency/relation types, cycle detection and negative tests. CI run #101 passed 48 tests. The issue body does not establish the full Auditor split/merge rubric or Owner policy. Those remain external gates.

Required external action: restore the canonical finding row or formal disposition, define/approve the split/merge rubric, and independently audit the exact 758-ID candidate.

## 4. Register and authority boundary

The current 43-row canonical Auditor Findings Register snapshot lacks F-006, F-008 and F-010. The EAX issue bodies and comments are preserved as source evidence but do not replace the missing canonical Auditor rows. Engineering must not edit Auditor-owned registers or mark these findings closed. The 2027-01-01 evidence recheck is a handoff aid, not acceptance.
