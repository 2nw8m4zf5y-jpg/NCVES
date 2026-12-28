# NEG-006 Synthetic Fixture Parser Validation Matrix — Design Review

**Artifact ID:** NCVES-RES-SYS288-B007-NEG006-PARSER-MATRIX-001  
**Revision:** Rev0.1.0 DRAFT  
**Status:** ENGINEERING DESIGN / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Workstream:** PH-00 / Layer00 / FND-008 / Batch007 / SYS-175  
**Source:** Static Check Specification Rev0.2.0, blob 8cedf855ce6922be3d5fc5857fd1abd7bd8bc912  
**Fixture set:** Synthetic Vectors Rev0.3.0, blob 11fe5d6470d6f99714c9c3978a514d29c8837b75

## 1. Objective

Define a bounded parser/fixture-format validation matrix for the synthetic NEG-006 CSV grammar. The matrix separates lexical/structural parsing from semantic authority evaluation. It does not implement a parser, approve a production schema, or execute tests.

## 2. Coverage

The 24 candidate cases cover:
- six-field tuple arity: valid, missing and extra fields;
- reserved pipe/semicolon delimiters and no-escape behavior;
- scope and claim list parsing;
- explicit ABSENT, NO_DECISION, NO_SNAPSHOT and UNKNOWN sentinels;
- accepted labels without precondition evidence;
- wrong claim revision, unknown decision authority and non-common snapshots;
- physical-writer field separation and CSV quoting;
- duplicate vector IDs and duplicate claim identities;
- wrong CSV column count and malformed quoting;
- blank-cell requiredness.

## 3. Important separation

A parser success is not an acceptance result. DAC-V02/V03/V05/V06/V12/V13 require separately verified fixture preconditions. The fixture declaration is not an independent oracle. All semantic cases remain NOT_EXECUTED.

## 4. Open parser-contract gaps

Two cases intentionally remain unresolved by Specification Rev0.2.0:
- PFM-009: empty tuple token handling.
- PFM-024: whether fixture_precondition_declaration may be blank, and what explicit sentinel represents no declaration.

The matrix records these as PARSE_CONTRACT_GAP / UNKNOWN and blocks semantic evaluation. It does not invent a default. A bounded fixture-format successor can resolve these without affecting production data authority.

## 5. Status and non-interference

- Matrix: 24 cases, 11 columns; unique case IDs.
- Matrix structure was validated with a quote-aware parser in the authoring environment; this validates the matrix file only.
- All 24 cases: NOT_EXECUTED.
- No production parser or executable checker exists or was run.
- Independent Oracle: NOT ESTABLISHED; Independent Audit: NOT STARTED.
- ODQ-NEG006-01…07 remain OPEN / NOT DECIDED.
- F-B007-ARC-004 remains OPEN.
- System Contract Rev0.3.0, Roadmap Rev1.2.0, ODR, gates, phase status, implementation and protected branches unchanged.

## 6. Recommended next bounded action

Resolve only the synthetic fixture-format gaps PFM-009 and PFM-024: define required tuple tokens, blank-cell handling and an explicit no-precondition sentinel in a successor to the test-fixture specification. Do not generalize those rules to the production authority schema. Then update the parser matrix with the exact rule references and keep all cases NOT_EXECUTED until a parser and independent oracle are authorized.

**End of review.**
