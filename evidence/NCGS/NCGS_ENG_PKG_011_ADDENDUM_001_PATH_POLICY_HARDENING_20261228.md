# NCGS-ENG-PKG-011 — Addendum 001: required-path policy hardening

**Date:** 2026-12-28  
**Parent package:** NCGS-ENG-PKG-011_F015_TRACEABILITY_GRAPH_VALIDATOR_20261228.md  
**Status:** IMPLEMENTED / READ-BACK VERIFIED / TESTS NOT EXECUTED.

A final static review identified that an explicitly declared applicable path could omit the CONTRACT stage while a separate disconnected REQUIREMENT → CONTRACT edge satisfied the baseline link check. This would allow a declared path to bypass the contract node even though §11.1 places CONTRACT immediately after REQUIREMENT.

Correction:
- A declared `required_paths[requirement_id]` must now begin with `SOURCE_OR_OWNER_DECISION → REQUIREMENT → CONTRACT`.
- Later stages remain explicitly declared and are checked in sequence.
- Added a negative test that rejects a declared path omitting CONTRACT.

Updated exact file identities:
- `contracts/NCGS/tests/validators/traceability_graph_validator.py` blob `48ef9ffe26f3f7a2de1b6afd36ca31e2ac1d56aa`
- `contracts/NCGS/tests/test_traceability_graph.py` blob `13a92a895795ba41f466486e27a8323f1de3762a`

The synthetic boundary test count is now **11**, not 10 as stated in the parent report. The parent report is preserved unchanged; this addendum is the append-only correction.

**Execution:** NOT EXECUTED. This is static review and code correction only. It does not establish Python test success or production graph completeness. F-015 remains OPEN pending test execution, an authoritative 757-requirement graph, and Independent Auditor retest.
