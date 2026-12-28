# NCGS-ENG-PKG-012 — F-015 graph scope and node-boundary hardening

**Date:** 2026-12-28  
**Mode:** Authorized, non-normative Engineering remediation  
**Status:** IMPLEMENTED / READ-BACK VERIFIED / TESTS NOT EXECUTED / CI BLOCKED / F-015 OPEN

## 1. Baseline and authority

- Repository: `2nw8m4zf5y-jpg/Documents`
- Branch: `engineering/ncgs-rev040-audit064-remediation-20261227`
- Code commit: `12ae5654c8760d265e337bedc228666f42582714`
- Governing candidate: NCGS Rev0.4.0 draft, exact contract blob `5a3544cf3f10610918408ff9a04a1eabfc525657`
- Normative source: §11.1, NCGS-000262–000265
- Protected boundaries: no normative contract changes, no ID allocations, no changes to main, Rev0.3.2, frozen F001–F120, Researcher or Auditor source artifacts.

## 2. Defect discovered by adversarial inspection

The prior validator could accept a vacuous graph when all graph inventories and `in_scope_requirements` were empty. It also did not reject unknown top-level graph properties, unknown node properties, unknown node types, or duplicate evidence IDs.

This creates a false-PASS risk: the validator could report a structurally empty graph as valid without an independently supplied scope baseline. A graph's own `in_scope_requirements` list cannot, by itself, prove that it includes the complete expected scope.

## 3. Implemented correction

Updated `contracts/NCGS/tests/validators/traceability_graph_validator.py`:

- Rejects unknown top-level graph properties.
- Validates each node's allowed property set, node type enum, required non-empty node ID, and optional revision/source_identity field types.
- Rejects duplicate evidence IDs.
- Requires an external expected requirement-ID array.
- Rejects a missing, invalid, empty, or duplicate expected-ID set.
- Requires exact set equality between externally supplied expected IDs and graph `in_scope_requirements`.
- Adds mandatory CLI argument `--expected-requirements`, which accepts a JSON array from a separately pinned authoritative requirement inventory.

Updated `contracts/NCGS/tests/test_traceability_graph.py` with seven additional negative-boundary tests. The file now contains **18 test methods**: the prior 11 plus seven new cases.

Updated `contracts/NCGS/tests/README.md` to correct the stale test count and document the external scope-baseline requirement.

## 4. Important scope limitation

The current 757-entry registry is an object registry, not an approved list of 757 normative requirements. It contains document, heading, paragraph, list, table and code-tree objects. §11.1 applies to every *in-scope normative requirement*, not indiscriminately to every registry object.

Therefore this package does **not** invent a 757-item normative scope list. The externally supplied expected-ID file must be derived from an authoritative classification, with exact source path, revision, repository, commit/blob identity and content digest recorded by the caller. The validator checks set equality; it does not authenticate the authority or provenance of that file.

No production graph, applicability declarations, or requirement classifications were fabricated. The authoritative normative requirement subset and the production 757-object traceability graph remain absent/UNKNOWN.

## 5. Verification

- Exact code/test/README files were committed and read back from the target branch.
- Validator blob: `1abb7759027d39727962609815fc205bdaaac8e1`
- Test file blob: `aa79115b80fbfaef3426e07f647c387b908c17a1`
- README blob: `b1d9260272e1df01c718a9ad756e936670661c86`
- Static test-method inventory: 18 methods, OBSERVED from exact test file.
- Python unittest execution: **NOT EXECUTED**.
- CI run #19, ID `52297061282`, attempt 1: completed FAILURE before runner allocation; raw job `161734382358`, `runner_id=0`, empty runner name, zero steps.
- CI run #19, attempt 2: retry action succeeded in scheduling, then completed FAILURE before runner allocation; raw job `161734782993`, `runner_id=0`, empty runner name, zero steps.
- No test command, schema validation or graph validation executed in either attempt.
- Independent Auditor retest: PENDING.

## 6. Finding disposition

F-015 remains **OPEN / IMPLEMENTED / TEST NOT EXECUTED / PRODUCTION GRAPH ABSENT / INDEPENDENT RETEST PENDING**.

F-015 closure still requires:
1. an authoritative, separately pinned in-scope normative requirement-ID inventory;
2. complete source/requirement/contract and applicable downstream graph records;
3. exact source/revision identities and resolvable evidence references;
4. execution of all committed tests and the validator on an exact candidate SHA;
5. Independent Auditor retest and Auditor-owned closure.

**Package verdict:** IMPLEMENTED / READ-BACK VERIFIED / TEST NOT EXECUTED / CI BLOCKED / NOT ACCEPTED.
