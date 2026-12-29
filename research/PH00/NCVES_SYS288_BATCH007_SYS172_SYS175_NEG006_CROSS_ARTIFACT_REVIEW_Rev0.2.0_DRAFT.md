# NEG-006 Static Check and Fixture Parser Cross-Artifact Verification

**Artifact ID:** NCVES-RES-SYS288-B007-NEG006-CROSS-ARTIFACT-REVIEW-001  
**Revision:** Rev0.2.0 DRAFT  
**Date:** 2026-12-29  
**Status:** ENGINEERING STATIC REVIEW / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Objective and bounded scope

Verify consistency among:
- Authority-Claim Static Check Specification Rev0.3.0 (blob `b02ff570f4f7858819a167a343c8c44975673417`);
- Static Check Test Vectors Rev0.4.0 (blob `1d58164f37460f97ea155d6567338891e3be8a0c`);
- Fixture Parser Validation Matrix Rev0.2.0 (blob `60a98a59cc7937999fdf8abb53ebc64ed80d9aeb`);
- the predecessor Parser Matrix Review Rev0.1.0 (blob `ad44cc53f71e884dea6abbde78f157392eff9a99`).

This is a document-level static cross-artifact review. No parser, checker, synthetic vector, runtime path, independent Oracle or benchmark was executed.

## 2. Structural observations

| Check | Observed result |
|---|---|
| Static-check specification revision | Rev0.3.0 DRAFT |
| Companion vector set | 19 data rows; 9 columns |
| Vector IDs | Unique; DAC-V01…DAC-V19 |
| Vector required cells | All 9 cells populated |
| Claim tuple grammar | Every non-ABSENT claim tuple has six non-empty fields |
| Parser matrix | 25 data rows; 11 columns |
| Parser case IDs | Unique; PFM-001…PFM-025 |
| Parser matrix required cells | All 11 cells populated |
| Related vector references | Every non-NONE reference resolves to an existing vector |
| Execution status | All parser cases remain NOT_EXECUTED |

These are structural observations only. They do not prove semantic correctness or independent expected-result validity.

## 3. Findings

### XA-01 — Stale specification revision references

**Severity:** MEDIUM  
**Status:** CORRECTED IN SUCCESSOR

Seventeen parser-matrix rule-basis cells referenced Static Check Specification Rev0.1.0 or Rev0.2.0 even though the current cross-artifact source is Rev0.3.0:

- PFM-001…PFM-008;
- PFM-010…PFM-017;
- PFM-021.

The cited rule concepts remain represented in Rev0.3.0, but the matrix's source-version traceability was stale. Successor matrix Rev0.3.0 updates the applicable references to Rev0.3.0. PFM-021 is separately classified as a proposed parser-row integrity check rather than a rule established by §5.3.

### XA-02 — Stale companion-vector revision reference

**Severity:** LOW  
**Status:** CORRECTED IN SUCCESSOR

PFM-022 cited the nine-column header of Test Vectors Rev0.3.0 while the current companion fixture set is Rev0.4.0. Successor matrix Rev0.3.0 pins Rev0.4.0.

### XA-03 — PFM-013 title did not match its linked vector

**Severity:** MEDIUM  
**Status:** CORRECTED IN SUCCESSOR

PFM-013 was titled “Accepted token without precondition declaration” and linked to DAC-V09. DAC-V09 does contain a non-empty precondition declaration: it explicitly states that decision evidence is absent and acceptance remains UNKNOWN. The case is about an accepted label without decision evidence, not an absent precondition declaration.

Successor matrix Rev0.3.0 renames PFM-013 to “Accepted token without decision evidence” and retains DAC-V09. PFM-025 remains the separate case for the explicit NO_PRECONDITION_DECLARED sentinel linked to DAC-V19.

### XA-04 — PFM-021 linked an unrelated fixture

**Severity:** MEDIUM  
**Status:** CORRECTED IN SUCCESSOR

PFM-021's input fragment describes the same six-field tuple repeated twice. Its related vector DAC-V05 instead contains two distinct claim IDs (C1@R1 and C2@R1) from the same logical authority. These are not the same fixture condition.

Successor matrix Rev0.3.0 removes the incorrect DAC-V05 link (sets related_vector_id=NONE) and clarifies that PFM-021 is a proposed parser-row identity/duplicate-preservation check. It does not silently deduplicate or discard rows. This case is not represented as a requirement of the production authority model.

### XA-05 — CSV quoting cases lack a pinned dialect and byte-exact input

**Severity:** MEDIUM  
**Status:** PRESERVED AS UNDERSPECIFIED IN SUCCESSOR

PFM-018 and PFM-023 assert outcomes for quoted commas and unterminated quoted fields, but Specification Rev0.3.0 does not pin a CSV dialect, quoting standard or byte-exact serialized input for these parser cases. The matrix's prose fragments are not sufficient to establish exact lexical input.

Successor matrix Rev0.3.0 changes both expected parse outcomes to `UNDERSPECIFIED; CSV_DIALECT_NOT_PINNED`, semantic results to `NOT_EVALUATED`, and prohibits execution until an authorized fixture-format source pins the dialect and exact bytes. No dialect is invented in this review.

### XA-06 — Predecessor parser review is stale

**Severity:** LOW  
**Status:** SUPERSEDED BY THIS REVIEW

Parser Matrix Review Rev0.1.0 describes 24 cases and leaves PFM-009 and PFM-024 as unresolved gaps. The current matrix Rev0.2.0 contains 25 cases: PFM-009 is governed by the six-non-empty-token rule in Specification Rev0.3.0 §4.2; PFM-024 is governed by the all-nine-cells-required rule; PFM-025 adds the explicit NO_PRECONDITION_DECLARED sentinel. The predecessor review remains immutable historical evidence and is not the current review verdict.

## 4. Successor correction

Created Fixture Parser Validation Matrix Rev0.3.0 DRAFT with:
- current source pins to Specification Rev0.3.0;
- current companion vector pin to Rev0.4.0;
- PFM-013 title aligned with DAC-V09;
- PFM-021's incorrect DAC-V05 link removed and its proposed-only nature clarified;
- PFM-018 and PFM-023 retained as NOT_EVALUATED pending a pinned CSV dialect and byte-exact fixture.

No test case is marked executed. No production parser contract or production authority schema is created.

## 5. Residual status and boundaries

- Static-check specification: Rev0.3.0 DRAFT / NOT ACCEPTED.
- Synthetic vectors: Rev0.4.0 DRAFT / NOT EXECUTED.
- Parser matrix: Rev0.3.0 DRAFT / NOT EXECUTED.
- PFM-018/PFM-023: UNDERSPECIFIED pending CSV dialect and exact fixture.
- Real authority-map validation: BLOCKED / MAP NOT ESTABLISHED.
- Owner decisions ODQ-NEG006-01…07: OPEN / NOT DECIDED.
- Independent Oracle: NOT ESTABLISHED.
- Independent Audit: NOT STARTED.
- F-B007-ARC-004: OPEN.
- Batch007: OPEN / INCOMPLETE_DRAFT.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN; PH-01 NOT AUTHORIZED.
- No normative changes, owner assignments, module IDs, WIs, Gates, ODR decisions, implementation, runtime tests or protected-branch changes.

**Verdict:** DOCUMENT-LEVEL CROSS-ARTIFACT CORRECTIONS PREPARED; REAL AUTHORITY VALIDATION AND ALL EXECUTION REMAIN BLOCKED/NOT EXECUTED.

**End of review.**
