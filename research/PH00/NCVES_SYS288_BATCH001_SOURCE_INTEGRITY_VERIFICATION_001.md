# NCVES PH-00 / FND-008 SYS-288 Batch001 — Source Integrity Verification 001

**Artifact ID:** NCVES-FND008-B001-SOURCE-INTEGRITY-001  
**Revision:** 0.1.0  
**Date:** 2026-12-29  
**Status:** ENGINEERING STATIC VERIFICATION / NOT ACCEPTED  
**Normative effect:** NONE  
**Scope:** SYS-001–SYS-025 only

## 1. Objective

Verify that the first ordered 25-row FND-008 group is internally consistent with the three preserved Contract revisions, the 310-row requirement register, 310-row origin/SYS-288 worksheet, 310-row traceability companion, and 38-row PH-00 origin matrix. Preserve the distinction between immediate documentary source and root origin.

## 2. Pinned input identities

| Input | Git blob SHA | Expected rows |
|---|---|---:|
| System Contract Rev0.1.0 | `120407d9cd749348f0de242bd045beba831f4d7b` | — |
| System Contract Rev0.2.0 | `8ad3d83dea15ead366177ce516c861ca3ce90764` | — |
| System Contract Rev0.3.0 | `e6a0bf2f11ac32467db93595202566b9e96cc575` | — |
| Requirements Register Rev0.1.0 | `48ba9c818ce27ba001fef303e790782f726b39fe` | 310 |
| Origin/SYS-288 Worksheet Rev0.1.0 | `f65bf6a862276eeeee594095f145db82c3320009` | 310 |
| Traceability Rev0.3.0 | `05ba18d3297d5ca7704c451868cb8a361de22b81` | 310 |
| Batch001 Two-Level Provenance/Quality Matrix Rev0.1.0 | `7e98628d661dd5e8f6e1834b13dce7b12f583472` | 25 |
| PH-00 Origin Matrix Rev0.1.0 | `f4009f37203241d41e892347ca88093f76d06453` | 38 |

## 3. Re-performance checks

The reusable Node.js validator parses quoted CSV, escaped quotes and embedded line breaks, rejects malformed row widths and duplicate headers, and checks:

1. Exact Git blob pins for all eight input artifacts using `git hash-object`.
2. 310 unique requirement IDs in each global source register/worksheet/traceability file.
3. Exactly 25 ordered Batch001 IDs, SYS-001 through SYS-025.
4. Exactly 38 rows in the PH-00 origin matrix.
5. Exact declaration parity for all 25 IDs across register, worksheet, traceability, Batch001 quality matrix and PH-00 origin matrix.
6. Exact declaration presence across preserved Contract Rev0.1.0, Rev0.2.0 and Rev0.3.0 texts. The 25 declarations are identical across these three revisions; Rev0.1.0 is the earliest preserved occurrence in the inspected repository set, not proof of original authorship/root origin.
7. Preservation of root-origin UNKNOWN, Owner-pending attributes, independent-review-not-started and Batch001 partial status.
8. Stakeholder-link disposition counts: 21 register candidates, 1 Auditor-accepted proposal not promoted, and 3 with no direct stakeholder need identified.

## 4. Interpretation

A PASS means the selected files are structurally consistent and preserve the recorded uncertainty states. It does not prove the actual historical/root origin, validate stakeholder intent, approve requirement wording, assign Owner attributes, establish acceptance criteria, execute FND-008 acceptance tests, establish an independent Oracle, or accept Batch001.

The immediate documentary source is recorded as verified for 25/25. All 25 exact declarations are present identically in Contract Rev0.1.0, Rev0.2.0 and Rev0.3.0; Rev0.1.0 is the earliest preserved repository occurrence inspected. This does not establish original authorship or root origin. Root origin remains UNKNOWN / NOT ESTABLISHED for 25/25. All 25 Owner-controlled attribute dispositions remain pending. Independent review remains NOT STARTED. Batch001 remains PARTIAL / OPEN.

## 5. CI integration and execution history

The validator is integrated into `.github/workflows/ncves-foundation-validation.yml` after the existing Batch007 consistency check.

- Run #119 / `52474307040`: SUCCESS at `378c257a68726180492091abe1aa6c495f461db4`; validated the first implementation before multi-revision source-pin expansion.
- Run #120 / `52474494985`: FAILED at `61cd1f83934ddb96c67d628a4a682465307e3745`; the validator update contained a JavaScript syntax error in the generated path-array declaration. Failure preserved; no PASS claimed for that attempt.
- Corrected validator adds explicit Git blob-pin verification for all eight inputs and exact declaration checks across the three preserved Contract revisions. Corrected validator evidence: Run #121 / `52474674884` completed SUCCESS at exact HEAD `8ca9f9c6f8ab67ffb6702515e4163c366471f5d5`. Validator blob: `39eaee64608f1f4406be39d78e3adf404ae181fc`. Output: `SYS288_B001_INPUT_INTEGRITY_PASS`. The run also passed the existing Foundation, NEG-006 and Batch007 consistency steps.

The workflow only verifies configured checks on its exact SHA.

## 6. Closure status

- Source/input integrity: CI VERIFIED on exact commit `8ca9f9c6f8ab67ffb6702515e4163c366471f5d5` (Run #121 / `52474674884`, SUCCESS).
- Batch001 engineering research: PARTIAL / OPEN.
- Root origin: UNKNOWN / NOT ESTABLISHED.
- Owner-controlled attributes: PENDING.
- Independent review: NOT STARTED.
- FND-008 acceptance-test execution: NOT EXECUTED.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.

**End of verification report.**
