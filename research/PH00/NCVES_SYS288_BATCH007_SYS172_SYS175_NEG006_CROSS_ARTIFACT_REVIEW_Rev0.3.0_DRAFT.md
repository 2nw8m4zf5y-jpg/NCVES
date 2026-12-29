# NEG-006 Fixture Parser Matrix — Semantic Alignment Review

**Artifact ID:** NCVES-RES-SYS288-B007-NEG006-CROSS-ARTIFACT-REVIEW-001  
**Revision:** Rev0.3.0 DRAFT  
**Date:** 2026-12-29  
**Status:** ENGINEERING STATIC REVIEW / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Scope and recovered baseline

This bounded follow-up reviews semantic alignment of the current parser matrix against:
- Static Check Specification Rev0.3.0, blob `b02ff570f4f7858819a167a343c8c44975673417`;
- Synthetic Test Vectors Rev0.4.0, blob `1d58164f37460f97ea155d6567338891e3be8a0c`;
- Fixture Parser Validation Matrix Rev0.3.0, original blob `4741c84b17a36c8b909ef5e07289209e7b5fd524`;
- Parser Matrix Review Rev0.2.0, blob `37a543ff89ba022a57611cd792ba195f55fad01b`;
- Session Log 031, original blob `05cb5fa67311151ae52955f971f43bdb6fec76a3`.

The earlier Cross-Artifact Review Rev0.2.0 was prepared against the historical parser matrix Rev0.2.0 and did not account for the already-existing Rev0.3.0 baseline or the current parser review Rev0.2.0. It is retained as immutable history but is superseded by this review. The original Rev0.3.0 matrix, Session Log 031 and Sync Manifest 031 have been restored byte-for-byte.

## 2. Structural baseline

- Vector set Rev0.4.0: 19 rows, 9 columns, unique IDs, all cells populated, six-field claim tuples.
- Parser matrix Rev0.3.0: 25 rows, 11 columns, unique IDs, all cells populated.
- Every non-NONE related vector reference resolves.
- All parser cases remain NOT_EXECUTED.
- Current source revision references in original matrix Rev0.3.0 correctly identify Specification Rev0.3.0 and Vector Rev0.4.0.

These checks establish document structure and reference existence, not executable behavior or independent expected-result validity.

## 3. Findings

### XA-07 — PFM-013 title does not describe its linked vector

**Severity:** MEDIUM  
**Status:** CORRECTED IN SUCCESSOR

PFM-013 is linked to DAC-V09. DAC-V09 declares a non-empty precondition stating that decision evidence is absent and acceptance remains UNKNOWN. The parser case is therefore about an ACCEPTED label without decision evidence, not the absence of a precondition declaration.

Successor Parser Matrix Rev0.4.0 renames the case to **“Accepted token without decision evidence”** and retains DAC-V09. PFM-025 remains the distinct no-precondition-declaration sentinel case linked to DAC-V19.

### XA-08 — PFM-021 related vector does not match the input fixture

**Severity:** MEDIUM  
**Status:** CORRECTED IN SUCCESSOR

PFM-021 describes the same six-field tuple repeated twice. Its previous related-vector reference DAC-V05 contains two different claim IDs (C1@R1 and C2@R1) under the same logical authority. An exact repeated tuple is not the same fixture as two distinct same-authority claims.

Successor Parser Matrix Rev0.4.0 removes the incorrect DAC-V05 link (related_vector_id=NONE) and clarifies that PFM-021 is a proposed parser-row identity/duplicate-preservation check. Specification Rev0.3.0 does not define automatic handling of byte-identical repeated rows; no automatic deduplication is assumed.

### XA-09 — CSV quoting cases lack an authoritative dialect and exact bytes

**Severity:** MEDIUM  
**Status:** PRESERVED AS UNDERSPECIFIED IN SUCCESSOR

PFM-018 and PFM-023 describe quoted-comma and unterminated-quote cases, but the current specification does not pin a CSV dialect or provide byte-exact serialized inputs for these cases. Their prior expected parse outcomes depended on unstated lexical conventions.

Successor Parser Matrix Rev0.4.0 marks both cases `UNDERSPECIFIED; CSV_DIALECT_NOT_PINNED`, sets semantic result to `NOT_EVALUATED`, and prohibits execution until an authorized fixture-format source pins the dialect and exact input bytes. No external CSV dialect is selected by inference.

## 4. Corrected successor

Created Fixture Parser Validation Matrix Rev0.4.0 DRAFT. It preserves all 25 parser case IDs and row order, corrects the two semantic cross-links/descriptions, and preserves PFM-018/PFM-023 as unresolved rather than asserting unsupported outcomes.

No production parser schema, production authority schema, new Owner decision or runtime guarantee is created.

## 5. Queue and authority boundaries

- PFM-018/PFM-023: WAITING_OWNER / UNDERSPECIFIED for CSV dialect and exact fixture authorization.
- Real authority-map validation: BLOCKED / MAP_NOT_VERIFIABLE / OWNER_ASSIGNMENTS_UNKNOWN.
- ODQ-NEG006-01…07: OPEN / NOT DECIDED.
- Independent Oracle: NOT ESTABLISHED.
- Independent Audit: NOT STARTED.
- F-B007-ARC-004: OPEN.
- Batch007: OPEN / INCOMPLETE_DRAFT.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN; PH-01 NOT AUTHORIZED.

No System Contract, Roadmap, ODR, Gate, phase/batch status, protected branch, release, deployment, implementation or Owner decision changed.

**Verdict:** DOCUMENT-LEVEL SEMANTIC ALIGNMENT CORRECTIONS PREPARED; PARSER AND VECTORS REMAIN NOT EXECUTED.

**End of review.**
