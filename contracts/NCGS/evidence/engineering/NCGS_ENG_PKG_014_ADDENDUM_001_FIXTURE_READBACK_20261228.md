# NCGS-ENG-PKG-014 Addendum 001 — fixture consumption and exact read-back

**Date:** 2026-12-28  
**Baseline package:** PKG-014, initial implementation commit `eee89623fd74da5da6c7c54fc0f67d786a557215`  
**Corrective test commit:** `af94f020b4db87ce7296b907818d648bdcdcd6fc`  
**Branch:** `engineering/ncgs-rev040-audit064-remediation-20261227`

## 1. Correction discovered during final review

The initial PKG-014 test methods generated an equivalent non-executable graph in a helper, while the newly committed positive fixture was not itself loaded by the test suite. This was a test-evidence wiring defect: the fixture existed, but its direct consumption was not demonstrated.

## 2. Correction

The test class now loads `valid-non-executable-proof-path.json` in `setUpClass`. The positive test passes that exact fixture to `validate_traceability_graph`; the negative test deep-copies the same fixture and removes the PROOF → EVIDENCE edge. The test inventory remains 23 methods. The Owner-added unknown-edge-property test is preserved.

## 3. Exact read-back

- Validator: blob `68d08fdff2d75f7a2de1b6afd36ca31e2ac1d56aa` (unchanged from PKG-013).
- Edge schema: blob `adc24e9ef68f8f4600f2717a8ca4902467f2d9b6`.
- Test file: blob `dfee1a14fe5fefd582e4c0818845bdf2e37f3835`.
- Non-executable fixture: blob `99fcbf14bfff8234320b7a9afe368fbc25001b70`.
- README: blob `4da367e4989e344e416f1663e8a2414231ecb2fd`.
- Test-method inventory: 23, directly counted from the read-back test source.
- The fixture path is directly loaded by the test source after this correction.

## 4. Execution status

- Static source/fixture/read-back inspection: VERIFIED.
- Python test execution: **NOT EXECUTED**.
- CI run #23: `52303610383`, exact SHA `af94f020b4db87ce7296b907818d648bdcdcd6fc`; job `161756320511` ended before runner allocation (`runner_id=0`, empty runner name, zero steps).
- Independent Auditor retest: PENDING.

The initial PKG-014 report's `READ-BACK PENDING` status is superseded by this addendum only for artifact read-back and fixture wiring. It does not change test execution or acceptance status.

F-015 remains OPEN / TEST NOT EXECUTED / PRODUCTION SCOPE AND GRAPH ABSENT / INDEPENDENT RETEST PENDING.
