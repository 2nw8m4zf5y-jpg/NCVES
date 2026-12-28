# NCGS Engineering Research 001 — F-040 normative keyword case treatment

**Date:** 2026-12-28  
**Status:** RESEARCH COMPLETE / BCP 14 PROPOSAL PREPARED / OWNER DECISION REQUIRED / NO NORMATIVE CHANGE  
**Branch:** `engineering/ncgs-rev040-audit064-remediation-20261227`  
**Baseline HEAD:** `2d959190fb9110da4fe51e12ed7cc0ff6eec455d`

## 1. Finding and objective

F-040 states that NCGS does not explicitly define whether requirement-strength keywords are case-sensitive. The objective is to identify an authoritative, applicable interpretation model and prepare an Owner decision without silently amending the contract.

## 2. Primary-source inspection

### NCGS Rev0.4.0 draft candidate

- Path: `contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md`
- Exact blob: `5a3544cf3f10610918408ff9a04a1eabfc525657`
- §2, lines 79–85, IDs `NCGS-000045..000049`, lists MUST, MUST NOT, REQUIRED, SHALL, SHALL NOT, SHOULD, SHOULD NOT, MAY and OPTIONAL as requirement-strength keywords.
- The clause assigns meanings to the keywords but does not state whether those meanings apply only to all-uppercase forms.
- The same omission exists in the accepted Rev0.3.2 source §2, blob `2eab2b84e087d60aba96e736aa000d7ae119d95d`.

### External authoritative source

**RFC 8174 — “Ambiguity of Uppercase vs Lowercase in RFC 2119 Key Words”**
- Publisher: Internet Engineering Task Force / RFC Editor.
- Author: B. Leiba.
- Published: May 2017.
- Status: Best Current Practice, BCP 14.
- Updates: RFC 2119.
- Official source: https://www.rfc-editor.org/info/rfc8174/
- Relevant sections: §1 and §2.
- Accessed: 2026-12-28.

RFC 8174 clarifies that the defined special meanings apply only when the listed terms appear in all capitals; lowercase forms retain their ordinary English meanings. It also notes that normative text can exist without using these keywords. This prevents a false inference that every lowercase modal makes a sentence non-normative.

**RFC 2119 — “Key words for use in RFCs to Indicate Requirement Levels”**
- Publisher: Internet Engineering Task Force / RFC Editor.
- Author: S. Bradner.
- Published: March 1997.
- Status: Best Current Practice, BCP 14.
- Updated by: RFC 8174.
- Official source: https://www.rfc-editor.org/info/rfc2119/
- Relevant sections: §1–§6.
- Accessed: 2026-12-28.

RFC 2119 defines the requirement-strength meanings for MUST/MUST NOT, SHOULD/SHOULD NOT and MAY. RFC 8174 supplies the later capitalization clarification.

**Applicability limitation:** BCP 14 is an IETF Best Current Practice. It does not automatically govern NCGS merely because it is authoritative in IETF specifications. NCGS must explicitly adopt it through the Owner-controlled normative process.

## 3. NCGS lexical observations

A case-sensitive scan of the exact Rev0.4.0 candidate found:
- two lowercase `must not` occurrences (lines 22 and 715);
- ten lowercase `may` occurrences;
- additional lowercase uses of words such as `required` and `recommended`, including headings and ordinary descriptive prose.

The scan is lexical, not a normative classification. It does not claim that all 43 broader keyword-family hits are normative clauses.

Notable cases:
- Line 22: “It must not duplicate or silently replace…” appears in the purpose section and may have been intended as a prohibition.
- Line 715: “Adoption MUST be incremental and must not silently change…” mixes uppercase and lowercase forms in one sentence.
- Line 728: “No migration step may mark…” uses lowercase `may` in a sentence that may be intended as a prohibition.
- Lines 144, 664, 689 and 878 contain lowercase `may` in ordinary possibility/permission phrasing; these must not be mechanically converted to uppercase.

This evidence demonstrates why a global case conversion would be unsafe. Each occurrence requires contextual classification.

## 4. Alternatives and trade-offs

### Option A — Adopt BCP 14 (recommended)

- Only the complete listed keywords in all capitals carry the defined requirement-strength meanings.
- Lowercase forms retain ordinary English meanings.
- Include the full BCP 14 list, including RECOMMENDED and NOT RECOMMENDED.
- Audit existing lowercase occurrences and convert only those that the Owner confirms were intended as formal requirement-strength keywords.
- Preserve other lowercase uses as ordinary language.

**Benefits:** established public interpretation model, deterministic editorial rule, better interoperability with standards practice, and a clear basis for future static checks.

**Costs:** requires an Owner-approved normative amendment and clause-by-clause review of existing text. It does not automatically classify every normative statement.

### Option B — Define NCGS-specific case-insensitive meanings

**Rejected as the preferred direction:** it can be designed, but ordinary English uses of “may”, “should” and “required” would become harder to distinguish from formal keywords. It also diverges from the established BCP 14 convention and complicates automated review.

### Option C — Remove requirement-strength keywords

Use explicit statement classes and structured requirement metadata instead.

**Not recommended as the immediate remediation:** it would be a broad migration and would not eliminate the need to classify normative statements. It is disproportionate to F-040.

## 5. Engineering recommendation

**Primary verdict: RECOMMEND** Option A, conditional on explicit Owner approval.

Suggested policy, paraphrased rather than copied from the RFC: the defined requirement-strength meanings apply only to the complete listed keywords written in all capitals; lowercase forms retain ordinary English meanings. NCGS should reference BCP 14 [RFC 2119] [RFC 8174] explicitly.

Do not globally uppercase every lexical occurrence. First classify each affected sentence as normative, informative, assumption, hypothesis, example or unresolved; then uppercase or rephrase only those clauses whose intended formal force is confirmed.

## 6. Owner decision ODR-034

The Owner must approve, reject or amend:
1. adoption of BCP 14 [RFC 2119] [RFC 8174] for NCGS;
2. inclusion of the complete BCP 14 keyword list, including RECOMMENDED and NOT RECOMMENDED;
3. the rule for classifying and correcting existing lowercase modal occurrences;
4. whether the adopted rule applies prospectively only or also governs interpretation of existing revisions.

No normative contract text was changed. No lowercase occurrence was automatically rewritten. No code or test status is advanced by this research report.

## 7. Disposition

- F-040: RESEARCH COMPLETE / OWNER DECISION REQUIRED / OPEN.
- Rev0.3.2 canonical source: unchanged.
- Rev0.4.0 candidate: unchanged.
- Implementation: NOT APPLICABLE pending Owner decision.
- Tests: NOT EXECUTED; no code change.
- Independent Auditor retest: PENDING after any approved normative amendment.
