# NCGS-ENG-PKG-013 — F-015 malformed-input fail-closed correction

**Date:** 2026-12-28  
**Mode:** Authorized, non-normative Engineering remediation  
**Status:** IMPLEMENTED / READ-BACK VERIFIED / 20 TEST METHODS / TESTS NOT EXECUTED / CI BLOCKED / F-015 OPEN

## 1. Baseline

- Repository: `2nw8m4zf5y-jpg/Documents`
- Branch: `engineering/ncgs-rev040-audit064-remediation-20261227`
- Code commit: `fd5a84bd487158dad49b8c274c657c71e5a9eb43`
- Candidate contract blob: `5a3544cf3f10610918408ff9a04a1eabfc525657`
- Normative source: §11.1, NCGS-000262–000265.

## 2. Adversarial defects

Static adversarial review of PKG-012 found two malformed-input cases that could raise an uncaught Python exception instead of returning validation errors:

1. A non-string object in a declared `required_paths` sequence could reach set membership / `set(declared_path)` and raise `TypeError`.
2. An edge endpoint with an unhashable `node_id` (for example, a JSON array) could be processed after a schema error and reach dictionary-key lookup, raising `TypeError`.

These are fail-closed robustness defects. The validator must return a structured invalid result for malformed JSON-compatible input, not crash.

## 3. Correction

Updated `traceability_graph_validator.py`:
- Validate all declared path elements as strings before enum membership and uniqueness operations.
- Collect edge-schema errors and skip semantic endpoint processing for any schema-invalid edge. The schema error remains in the result; malformed endpoint values cannot reach hash-based lookup.

Added two negative regression tests:
- `test_non_string_required_path_item_is_rejected`
- `test_malformed_edge_endpoint_type_is_rejected_without_exception`

The committed test file now contains **20 test methods**. The README count and boundary description were updated.

## 4. Exact identities

- Validator blob: `68d08fdff2d75d7029460f4e5357837c1b8b17df`
- Test file blob: `f4717dbfa7a20ff942daedb13b4a142ad36be8f9`
- README blob: `adba36742db853b0c353d4e2d174951b968b4e2c`

All three files were read back from the target branch with exact content and blob SHA equality.

## 5. Verification

- Static adversarial source inspection: COMPLETED.
- Test-method inventory: 20 methods, OBSERVED from exact test file.
- Python unittest execution: **NOT EXECUTED**.
- CI run #20, ID `52297529407`, exact head SHA `fd5a84bd487158dad49b8c274c657c71e5a9eb43`.
- Attempt 1 job `161735964424`: `runner_id=0`, empty runner name, zero steps, FAILURE before execution.
- Targeted retry accepted by GitHub.
- Attempt 2 job `161736184415`: `runner_id=0`, empty runner name, zero steps, FAILURE before execution.
- No tests, schema validation or graph validation executed in either attempt.
- Independent Auditor retest: PENDING.

## 6. Scope and residual risk

The external expected-ID inventory still must be authoritative and separately pinned. The validator checks exact set equality but does not authenticate the authority of the supplied list. The candidate registry's 757 objects are not automatically treated as 757 normative requirements. No production graph or normative scope classification was fabricated.

F-015 remains **OPEN / IMPLEMENTED / TEST NOT EXECUTED / PRODUCTION GRAPH ABSENT / INDEPENDENT RETEST PENDING**.

**Package verdict:** IMPLEMENTED / READ-BACK VERIFIED / TEST NOT EXECUTED / CI BLOCKED / NOT ACCEPTED.
