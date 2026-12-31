# NAGAPLAS-AI-INTEROP-001 v1.2.0 — Source identity reconciliation 001

Date: 2026-12-31
Status: ORIGINAL SOURCE PRESERVED / INDEX SOURCE POINTER CORRECTED / NON-BYTE-IDENTICAL REPOSITORY VARIANT OPEN

## 1. Owner-provided original Library source

- Library filename: `ai-copilot-contract-v1.2.json`
- Library file ID: `file_000000003e98821092c4f79dfb939074`
- Library modified_at: `2026-11-28T13:04:47.349660+00:00`
- Exact retrieved text length: 47,322 characters.
- JSON parse: PASS.
- `$id`: `https://nagaplas.dev`
- `title`: `NAGAPLAS AI Copilot & C++20 Core Interop Protocol`
- `version`: `1.2.0`
- `openai_tools`: 11 entries.

The exact retrieved Library source was restored without content edits to:
`contracts/canonical/sources/ai-copilot-contract-v1.2.json`

- Documents branch: `engineering/ncgs-level2-audit065-remediation-20261231`
- Git blob: `f741574358a746b576890db1592775abeaee55e1`
- Read-back: exact content match.

## 2. Bimob branch variant comparison

Repository: `2nw8m4zf5y-jpg/Bimob`
Branch: `feature/nagaplas-foundation-001`
Branch HEAD: `e11e41764d507f5f3593c89d817f6aa965ca0ed0`
Open Draft PR: #20, base `feature/d1-wall-topology-adapter`
File: `ai-copilot-contract-v1.2.json`
Git blob: `2c8390e7a37d542ef0f6d0a0ecee1da0d6e537a4`
Text length: 47,284 characters.

Both JSON files parse and have the same top-level keys, `$id`, title and declared version 1.2.0. A recursive JSON comparison found exactly one value difference:
- Library original: `performance_budgets_v1_2.status = "ЦЕЛЕВЫЕ ПОКАЗАТЕЛИ_НЕ ИЗМЕРЕННЫЕ ГАРАНТИИ"`
- Bimob branch variant: `performance_budgets_v1_2.status = "TARGETS_NOT_MEASURED_GUARANTEES"`

No other JSON value differences were found. The Bimob copy is not byte-identical to the Owner-provided Library source and is not silently treated as the original. Its authority/derivation and intended status are unresolved.

## 3. Documents Markdown wrapper

File: `contracts/canonical/AI_Copilot_CPP20_Interop_Protocol_v1.2.0.md`
Git blob: `0be8213fca3199f8e8efb743a64565b49f851e68`

This is a readable review wrapper, not the original JSON source. Its text says the original JSON is preserved under `sources/`; that exact source was not previously present in the inspected Documents Git tree. The missing exact source copy is now restored at the path in Section 1. The wrapper remains unchanged.

## 4. Index source binding correction

The NCGS engineering index entry `NAGAPLAS-AI-INTEROP-001` was corrected:
- revision: `1.2.0` (not the wrapper revision);
- canonical_source.path: `contracts/canonical/sources/ai-copilot-contract-v1.2.json`;
- canonical_source.exact_revision_identity: `git-blob:f741574358a746b576890db1592775abeaee55e1`;
- the Markdown wrapper is explicitly described as a separate review artifact;
- the Bimob branch variant is explicitly recorded as a non-byte-identical same-version variant and an open source-authority conflict.

Updated index blob: `fbeaf5b76546d830a5ac5326dbe840307ecfaa86`.
Read-back verified.

## 5. Historical v1.1 artifact and inventory consequence

The same Bimob feature branch contains `ai-copilot-contract-v1.1.json`:
- Git blob: `0ed919e2ab86cb318e8454555397550b55d6d0e7`;
- declared version: 1.1.0;
- same contract title.

Owner Decision OD-005 requires inclusion of superseded contract artifacts. However, the current contract-index validator rejects any repeated `contract_id`, even when revisions differ. The current index therefore cannot represent v1.1.0 and v1.2.0 as separate revision snapshots under `NAGAPLAS-AI-INTEROP-001`. This is a structural model limitation, not permission to invent a new external contract ID.

## 6. Status and limits

- Original Library v1.2.0 JSON: preserved exactly in Documents.
- Bimob v1.2.0 variant: preserved in Bimob; one field differs.
- Markdown review wrapper: preserved unchanged.
- Index canonical source pointer: corrected to original JSON.
- AI Interop lifecycle remains PROPOSED.
- Implementation authorization remains NOT_AUTHORIZED.
- Verification remains NOT_EXECUTED.
- v1.1 historical inclusion and multi-revision representation require Owner decision on the index model.
- No normative source text was changed and no implementation conformance is claimed.
