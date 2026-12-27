# NCGS-AUD-2026-003 / F-005 — Full 757 preview reconciliation and observed marker grammar

**Disposition:** 275 PREVIEW CORRECTIONS REPRODUCED / 757 OF 757 RECONSTRUCTED / ZERO POST-CORRECTION MISMATCHES / OWNER NORMATIVE DECISION AND AUDITOR RETEST PENDING  
**Candidate contract blob:** `5a3544cf3f10610918408ff9a04a1eabfc525657`  
**Original candidate registry blob:** `5e25f7b774d7ae68e5522a0fa1c7cbaa2a6d6c1b`  
**Engineering corrected registry blob:** `cb4e63da7cd4f0790b0bb0198d29d6959cd45535`  
**Original baseline preview fixture blob:** `54a9e9f57cbeb2bc3c974054b4b733f2fd8425aa`  
**Auditor 275-preview expectation CSV blob:** `e121f7dd35d298a2ea4c7bb4b76560adea15563b`  
**Pinned candidate:** `90f59b5c32bd91c0be9d9affc705083af056160e`

## 1. Independent engineering reproduction

The exact candidate contract and original 757-entry registry were re-fetched by pinned branch. A separate session-level reconstruction was performed against the source text and each registry record, preserving all non-line-ending code points and whitespace.

| Check | Result |
|---|---:|
| Original registry entries | 757 |
| Unique IDs | 757 |
| Exactly one marker per ID | 757 |
| Original preview mismatches | 275 |
| Corrected registry entries | 757 |
| Post-correction preview mismatches | 0 |
| Registry values changed | 275 |
| Registry values unchanged | 482 |
| Missing IDs / duplicate IDs / marker anomalies | 0 |

All 275 mismatches are `LIST_ITEM` records. The 275 affected IDs and reconstructed preview values match the Independent Auditor's 275-row expectation CSV exactly: **275/275 exact**. No non-Auditor-listed registry preview was changed. The 482 unaffected values remain byte-for-byte unchanged relative to the captured pre-correction baseline.

The Auditor's 386 Researcher-reported total is not used. The pinned Auditor reconciliation is 275 unique preview mismatches; this engineering reproduction independently reproduces that exact count and set.

## 2. Observed marker-form distribution across all 757 entries

| Kind | Marker form | Count | Observed location |
|---|---|---:|---|
| DOCUMENT | bracket suffix | 1 | source_line, one ASCII-space delimiter before suffix |
| HEADING | bracket suffix | 102 | source_line, one ASCII-space delimiter before suffix |
| CODE_TREE_NODE | bracket suffix | 56 | source_line, one ASCII-space delimiter before suffix |
| PARAGRAPH | HTML comment | 181 | source_line; 180 standalone marker lines, 1 inline marker |
| LIST_ITEM | HTML comment | 278 | source_line, inline |
| TABLE_ROW | HTML comment | 137 | source_line, inline |
| CODE_BLOCK | HTML comment | 2 | standalone marker immediately before opening-fence source_line |
| **Total** | | **757** | |

The independent scan found:
- 757 unique IDs;
- exactly one marker occurrence per ID;
- zero unsupported kind/form combinations;
- zero marker/source_line offset anomalies;
- zero same-kind/same-marker placement inconsistencies.

## 3. Proposed normative marker grammar — Owner decision required

The following is an evidence-backed proposal, not an adopted normative rule:

1. Every registry ID MUST have exactly one identity marker in the pinned source contract.
2. DOCUMENT, HEADING and CODE_TREE_NODE use a bracket suffix `[NCGS-ID]` at the end of source_line. The suffix is preceded by exactly one ASCII space; preview reconstruction removes the suffix and that single delimiter only.
3. LIST_ITEM and TABLE_ROW use an inline HTML comment marker `<!-- NCGS-ID: ... -->` on source_line. Preview reconstruction removes only the marker token and preserves all adjacent whitespace.
4. PARAGRAPH uses an HTML comment marker on source_line. The marker may occupy the whole line (observed 180 times) or be inline in the paragraph (observed once). A standalone marker line is excluded from the preview; an inline marker is removed without trimming. Paragraph preview continues to the next blank line.
5. CODE_BLOCK uses a standalone HTML comment marker on the line immediately preceding source_line; source_line identifies the opening Markdown fence. The preview is the opening-fence line.
6. Line-ending normalization may convert CRLF/CR to LF. No other trimming, whitespace normalization, marker inference or content rewriting is permitted.
7. A missing, duplicate, misplaced or unsupported marker MUST fail closed.

The Owner must approve, reject or amend this grammar before it is treated as normative. The engineering validator currently implements the observed encoding only and explicitly does not claim normative authority.

## 4. Verification boundary

- This session-level reproduction is not a GitHub Actions run and does not establish CI PASS.
- All existing test files remain NOT EXECUTED in CI because the 11 workflow jobs had runner_id=0 and zero steps.
- The corrected registry and preview fixtures are Engineering-owned candidate artifacts; no normative contract text was edited.
- No Researcher or Auditor source artifact was modified.
- F-005 / NCGS-AUD-2026-003 remains OPEN pending Owner decision on the marker grammar and Independent Auditor exact-SHA retest.

**Status:** ENGINEERING REPRODUCTION VERIFIED IN SESSION / CI NOT EXECUTED / NORMATIVE GRAMMAR NOT APPROVED / AUDITOR CLOSURE NOT CLAIMED.
