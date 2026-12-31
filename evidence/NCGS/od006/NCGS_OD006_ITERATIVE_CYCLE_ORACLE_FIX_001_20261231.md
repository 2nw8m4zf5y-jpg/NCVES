# OD-006 — Iterative graph-cycle oracle correction 001

Date: 2026-12-31
Status: SOURCE FIXED / REGRESSION TESTS ADDED / RUNTIME NOT EXECUTED

## Exact source identity
- Repository: 2nw8m4zf5y-jpg/Documents
- Branch: engineering/ncgs-level2-audit065-remediation-20261231
- Validator commit: f79a239a63c8371d44e2451da45b9df0954ce066
- Validator blob: a99dbfbb7fb7d2e17224bf52140575106354b10e
- Final regression-test commit: fd99ce0c4d7c27406f50217fb7abd2cdb48b8f6f
- Final test blob: f14b87ebe94bbcbd5ba412ece1bafc6757b57e6f

## Defect/risk found

The previous `_edge_cycles()` used recursive depth-first traversal and enumerated simple cycles. A long acyclic prerequisite chain could exceed Python's recursion limit despite containing no cycle. Dense or highly connected graphs could also cause unnecessary repeated simple-cycle traversal. The earlier EAX research snapshot had independently documented this recursion-depth risk and a 1,200-node chain oracle.

## Correction

Replaced recursive simple-cycle enumeration with iterative Kosaraju strongly connected component (SCC) detection:
- iterative first-pass DFS computes finish order;
- iterative reverse-graph traversal computes SCCs;
- every edge internal to a cyclic SCC is retained as a cycle edge, including self-loops;
- a deterministic witness path is retained for diagnostics;
- staged-bootstrap resolution is evaluated across every edge participating in a cycle;
- HARD_PREREQUISITE and SUPERSEDES filters remain separate.

This preserves the downstream guard's ability to reject cycle_resolution on edges that are not in an actual HARD_PREREQUISITE cycle and to require STAGED_BOOTSTRAP on every edge participating in such a cycle.

## Regression tests added

The test source now has 25 methods. Added:
- unresolved parent warning in PARTIAL index;
- unresolved child warning in PARTIAL index;
- 1,200-node HARD_PREREQUISITE chain does not overflow recursion;
- cycle_resolution on an acyclic HARD_PREREQUISITE edge is rejected;
- every edge in a HARD_PREREQUISITE cycle must carry valid STAGED_BOOTSTRAP resolution.

The original cycle tests for unresolved and fully resolved staged-bootstrap cycles remain.

## Static source review

- Recursive `visit()` cycle traversal is absent.
- Iterative finish-order and reverse-graph SCC passes are present.
- The cycle result retains exact internal edge objects for the resolution guard.
- Test source contains all five added regressions and 25 methods.
- Validator and test files were read back with exact blob SHA.

No Python syntax check, unittest run, Draft 2020-12 runtime validation or CLI execution is established.

## CI observations

- Run #94: ID 53028041269, source SHA f79a239a63c8371d44e2451da45b9df0954ce066, job 164197316538, FAILURE, steps=null, logs_url=null, artifacts=0.
- Run #95: ID 53028060141, source SHA 6f17c3917fb1f28421f31c10e32db0004b7ea184, job 164197379192, FAILURE, steps=null, logs_url=null, artifacts=0.
- Run #95 did not include the final two cycle-guard tests added in commit fd99ce0c4d7c27406f50217fb7abd2cdb48b8f6f. A subsequent workflow attempt is expected from that test-source commit, but no test execution can be claimed until steps/logs/artifacts exist.

## Boundaries

Within Owner-approved OD-006 validator/test scope. No normative NCGS source, main branch, PR merge, release or deployment changed. Independent Auditor retest remains required.
