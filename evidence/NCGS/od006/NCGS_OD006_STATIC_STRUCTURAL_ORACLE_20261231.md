# OD-006 Static Structural Oracle — 2026-12-31

**Mode:** bounded source-structure inspection using parsed JSON and exact source text checks.  
**Status:** PASS WITH LIMITATIONS. This is not Python execution, JSON Schema Draft 2020-12 runtime validation, CLI execution, CI verification or Independent Auditor acceptance.

## Exact source identities

- Entry schema blob: `dc5a08eb0dc9bf5d3a8d29ba3920d023b265fd68`.
- Validator blob: `3d51a31ffca75274cc21f3a304bc06625301515c`.
- Test source blob: `b5edf73cc99b89cc9041bb7134b76fb08e5b08e6`.
- Five-entry index blob: `e40b203ca8c9a990e3de92449213cdfa4ceb0b48`.
- Documents Engineering branch commit observed after evidence synchronization: recorded separately by the live branch ref.

## Structural checks executed

| Check | Result |
|---|---|
| Entry schema JSON parses | PASS |
| Index JSON parses | PASS |
| `edges` is required at entry level | PASS |
| Legacy `relationships` and `dependencies` properties removed | PASS |
| Edge requires relation_id, source, target, target_revision, relation_type, dependency_type, owner, version, rationale, exit_condition and control | PASS |
| Edge source and target require requirement_id | PASS |
| relation_type and dependency_type remain distinct schema enums | PASS |
| DEPRECATED appears in lifecycle projection enum | PASS |
| Index contains five entries; each has edges[] and no legacy arrays | PASS |
| Validator source contains HARD_PREREQUISITE cycle, SUPERSEDES cycle, reciprocity, PARTIAL-target warning and cycle-resolution scope checks | PASS |
| Contract-index Python test source contains 20 test methods | PASS |

All five current index entries have empty `edges[]`. No populated edge data was migrated or dropped.

## Limitations and pending execution

- The structural oracle inspected source text and parsed JSON; it did not run Python.
- The Draft 2020-12 runtime did not validate the modified schema or instance.
- The 20 contract-index tests and 10 registry-preview tests remain NOT EXECUTED.
- The preview-validator CLI remains NOT EXECUTED.
- CI runs #89 and #90 failed without observable steps, logs or artifacts. They do not prove source failure or test execution.
- Requirement-ID existence remains UNKNOWN until a canonical requirement catalogue is located.
- No relation graph data exists in the current five-entry index, so graph behavior is exercised only by unexecuted regression fixtures.
- Independent Auditor verification and Owner acceptance remain pending.

**Verdict:** source-shape checks PASS WITH LIMITATIONS; runtime/test/CI verification NOT EXECUTED / NOT VERIFIED. OD-006 implementation is published on the Engineering branch only. NCGS Level 2 remains IN PROGRESS / NOT ACCEPTED / NOT VALIDATED.
