# PH-00 Proposed Success Metrics and Stopping Rules
**ID:** NCVES-PH00-METRICS-001 | **Rev:** 0.1.0 DRAFT | **Status:** OWNER REVIEW REQUIRED | **Normative effect:** NONE

Every metric must identify numerator, denominator, inclusion/exclusion, snapshot and drill-down IDs. Unknown, blocked, disputed and unexecuted items remain visible.

| Metric | Definition | Proposed target | Status |
|---|---|---|---|
| Scope accounting | Dispositioned in-scope items / all frozen-scope items | 100%, exclusions justified | Proposed |
| Requirement identity | Unique stable IDs / all requirement rows | 100%, zero duplicates/missing IDs | Retest pending |
| SYS-288 completeness | Rows with every required attribute evidenced/dispositioned / 310 | 100% before baseline approval | Current baseline fails |
| Origin substantiation | Rows with source/stakeholder origin evidence and locator / 310 | 100% or Owner-approved non-baseline disposition | Incomplete |
| Stakeholder validation | Validated needs / needs in approved scope | Target pending approved sample/method | None validated |
| Traceability | Claims/requirements with valid bidirectional links / in-scope items | 100% critical; gaps visible | Candidate only |
| Test specification readiness | Cases with fixture, procedure, expected authority, observation, environment, tool/version and evidence / applicable cases | 100% before execution | Not ready |
| Test execution coverage | Executed cases / applicable cases | Target pending strategy; never infer execution | NOT EXECUTED |
| Blocker visibility | Visible blockers / all blockers | 100% | Proposed |
| False completion | Tasks marked complete without exit evidence | 0 | Fail-closed invariant |
| Public-data violations | Unauthorized non-public/unknown data in public repo | 0 | Default deny |
| Owner-decision coverage | Required decisions with ID and explicit disposition / all required decisions | 100% represented; pending stays pending | Gap exists |
| Independent-review coverage | Items with Auditor verdict / items requiring review | 100% before phase acceptance | Not performed |

## Stopping rules
Stop and mark BLOCKED when source authority/revision is ambiguous; evidence is missing; classification is unknown/prohibited; scope/budget/time is exceeded; Owner decision, risk acceptance, legal/IP judgment or stakeholder validation is needed; dependency is unavailable; protected change lacks authorization; acceptance criterion is undefined/disputed; or apparent PASS depends on shared SUT/Oracle failure modes.

A stop is recorded with reason, affected IDs, preserved evidence, accountable role and restart condition. ODR-PH00-011 combines metric definitions and numeric target values; this catalogue proposes separating them but does not change the controlled register. No target is Owner-approved.
