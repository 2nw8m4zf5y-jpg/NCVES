# NEG-006 Synthetic Fixture CSV Dialect and Executable Parser — Engineering Addendum 001

**Artifact ID:** NCVES-RES-SYS288-B007-NEG006-CSV-DIALECT-ADD-001  
**Revision:** 0.1.0 DRAFT  
**Status:** ENGINEERING PROPOSAL / NOT ACCEPTED  
**Date:** 2026-12-29  
**Normative effect:** NONE  
**Applies to:** Synthetic fixture vectors DAC-V01…DAC-V19 and parser cases PFM-001…PFM-025  
**Authority:** Engineering Mandate Rev0.7.1; System Contract Rev0.3.0 remains DRAFT

## 1. Purpose and boundary

Resolve the serialization ambiguity recorded by PFM-018 and PFM-023 so that the synthetic fixture CSV can be parsed deterministically and tested in CI. This addendum proposes a fixture-file dialect only. It does not define a production authority register, claim schema, identity grammar, claim lifecycle, Owner authority, or runtime write/conflict behavior.

## 2. Candidate CSV dialect

For this synthetic fixture set, use UTF-8 CSV with the following explicit rules:

1. A single optional UTF-8 BOM may appear only at the beginning of the file.
2. Records may be separated by LF or CRLF. A bare CR outside a quoted field is invalid.
3. A field containing a comma, quote, CR or LF is enclosed in double quotes.
4. A quote inside a quoted field is represented by two consecutive double quotes.
5. After a closing quote, only a comma, record ending or end-of-file is permitted.
6. A quote inside an unquoted field is invalid.
7. Each record in the authority-vector file has exactly nine columns in the declared header order.
8. Every data cell is required and non-empty. Absence/unknown states use the explicit sentinels in Static Check Specification Rev0.3.0 §4.2.
9. CSV quoting is resolved before the inner semicolon/pipe fixture grammar is parsed. The reserved semicolon and pipe delimiters inside claim tuples have no escape syntax.

This is a deliberately bounded RFC-4180-compatible subset with LF record-ending tolerance for repository text files. It is a candidate authoring rule pending independent review, not an approved platform-wide CSV standard.

## 3. Parser behavior and test boundaries

The executable validator:

- preserves commas and doubled quotes inside quoted cells;
- rejects unterminated quoted fields, quotes in unquoted fields, characters after a closing quote and bare CR record endings;
- verifies the nine-column vector header, all 19 stable vector IDs, non-empty cells and six-field claim tuple arity;
- verifies that the parser matrix contains 25 unique cases and that PFM-018/023 carry the revised lexical expectations;
- keeps all authored parser-matrix execution-status cells at NOT_EXECUTED. The CI harness execution is evidence for the validator itself, not a retroactive change to those authored case-status fields.

PFM-018 is a positive lexical case: a quoted comma remains inside one cell. PFM-023 is a negative lexical case: an unterminated quoted field is rejected. Neither case evaluates authority-claim semantics.

## 4. Non-goals and explicit unknowns

The validator does not:
- verify that a real data-scope denominator is complete;
- establish acceptance authority or exact decision-to-claim binding;
- determine simultaneous effectiveness or scope inheritance;
- decide whether claims conflict semantically;
- inspect physical write paths or count physical writers;
- test transactions, concurrency, runtime enforcement or recovery;
- establish an independent Oracle or independent audit verdict.

The 19 authority vectors remain design fixtures. Their semantic expected outcomes require a separately controlled oracle and independently verified preconditions.

## 5. Required review

Independent review must challenge the dialect selection, parser implementation, malformed-input rejection, fixture-set coverage and common-mode risks. Owner approval is required before this candidate dialect is treated as an accepted controlled fixture specification. No normative baseline or controlled register is changed by this addendum.

## 6. Current disposition

- PFM-018 / PFM-023 design ambiguity: candidate resolution prepared.
- Executable parser validator: implemented in a separate script.
- CI execution: pending exact-branch workflow run.
- Real authority map: BLOCKED / MAP_NOT_VERIFIABLE / OWNER_ASSIGNMENTS_UNKNOWN.
- Independent Oracle: NOT ESTABLISHED.
- Independent Audit: NOT STARTED.
- F-B007-ARC-004: OPEN.
- Batch007: OPEN / INCOMPLETE_DRAFT.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN.
- PH-01: NOT AUTHORIZED.
