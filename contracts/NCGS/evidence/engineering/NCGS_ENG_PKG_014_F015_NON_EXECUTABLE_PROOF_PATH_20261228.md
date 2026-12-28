# NCGS-ENG-PKG-014 — F-015 non-executable verification path

**Date:** 2026-12-28  
**Mode:** Authorized, non-normative Engineering remediation  
**Status:** IMPLEMENTED / READ-BACK PENDING / 23 TEST METHODS / TESTS NOT EXECUTED / CI BLOCKED / F-015 OPEN

## 1. Exact baseline and governing source

- Repository: `2nw8m4zf5y-jpg/Documents`
- Branch: `engineering/ncgs-rev040-audit064-remediation-20261227`
- Source baseline before this package: `b01381ab4aedd57c43f42eec47fc9685f2591408`
- Intervening Owner commit preserved: `a8d18a1b42e0fb167ac797ed87c5af0300258e32` (adds an unknown edge-property regression test).
- Candidate contract blob: `5a3544cf3f10610918408ff9a04a1eabfc525657`
- Normative source: NCGS §11.1, IDs NCGS-000262–000265.

## 2. Adversarial finding

The existing edge schema admitted only code-bearing verification transitions around the proof stage. However, §11.1 ID NCGS-000265 explicitly says not every requirement requires executable code and permits review, inspection, formal analysis or other suitable evidence. The semantic validator's `required_paths` policy already listed PROOF as an allowed stage after CONTRACT, but the edge schema made the direct `CONTRACT → PROOF` edge impossible. A valid non-executable verification path therefore could not be represented.

This is an implementation/schema mismatch, not a request to change normative text.

## 3. Bounded correction

- Added `CONTRACT → PROOF` to the non-normative Draft 2020-12 edge schema.
- Added a positive graph fixture with no IMPLEMENTATION or TEST nodes, using `CONTRACT → PROOF → EVIDENCE`.
- Added two regression tests: the complete non-executable path is accepted by the semantic validator; omission of the PROOF → EVIDENCE link is rejected.
- Preserved the Owner's intervening unknown-edge-property test and its README update.
- Updated the test README to document the code-bearing and non-executable proof paths and the 23-method inventory.
- Existing code-bearing full-chain fixture and its tests remain unchanged.

No direct `CONTRACT → EVIDENCE` shortcut was added. The explicit TEST/PROOF verification node is preserved.

## 4. Impact and boundaries

Changed:
- `contracts/NCGS/schemas/traceability-edge.schema.json`
- `contracts/NCGS/tests/test_traceability_graph.py`
- `contracts/NCGS/tests/fixtures/traceability-graph/valid-non-executable-proof-path.json`
- `contracts/NCGS/tests/README.md`

The production graph, normative-requirement scope inventory, source authenticity, evidence truth, Owner authority and actual applicability decisions remain outside this package. The synthetic fixture is not production evidence.

## 5. Verification

- Source comparison against exact §11.1: OBSERVED.
- Static schema/test/fixture construction: IMPLEMENTED; read-back pending.
- Test method inventory expected: 23; actual execution: **NOT EXECUTED**.
- GitHub Actions workflow includes unittest discovery. No workflow-dispatch action is exposed in this session. Push-triggered CI has historically failed before runner allocation; any new run must be inspected on the exact new SHA.
- Independent Auditor retest: PENDING.

## 6. Finding disposition

F-015 remains **OPEN / IMPLEMENTED / TEST NOT EXECUTED / PRODUCTION SCOPE AND GRAPH ABSENT / INDEPENDENT RETEST PENDING**.

**Package verdict:** IMPLEMENTED / NOT VERIFIED / NOT ACCEPTED.
