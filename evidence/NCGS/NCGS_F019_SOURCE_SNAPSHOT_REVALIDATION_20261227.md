# NCGS-F-019 — Exact source snapshot manifest revalidation

**Disposition:** 101 OF 101 SOURCE LOCATORS REVERIFIED AGAINST EXACT CANDIDATE TREE / AUDITOR RETEST PENDING  
**Candidate commit:** `90f59b5c32bd91c0be9d9affc705083af056160e`  
**Candidate tree:** `2da40b162456e81f3e7d347d2a0d88c44abb917a`  
**Manifest blob:** `344be201f1579b61ffb0aecd8c057eda2dac5e37`  
**Original snapshot report blob:** `0d17e7d63176aea53bc7352a7cdea32b88e610b5`

## Revalidation

The exact recursive Git tree was fetched again by pinned tree SHA. GitHub returned a complete, non-truncated tree containing 101 blob entries. The immutable Engineering snapshot manifest was read from the Engineering branch and all 101 manifest entries were compared against the exact tree by path.

| Check | Result |
|---|---:|
| Manifest blob entries | 101 |
| Exact source tree blob entries | 101 |
| Paths present in both | 101 |
| Git blob SHA matches | 101/101 |
| File size matches | 101/101 |
| Missing paths | 0 |
| Blob SHA mismatches | 0 |
| Size mismatches | 0 |
| Tree response truncated | NO |

This independently reproduces the exact path/blob/size inventory for the pinned candidate tree. The manifest's repository, branch, exact commit SHA, tree SHA and per-file Git blob SHAs all resolve consistently.

## Scope and limits

- This proves the 101 manifest locators against the exact historical candidate commit/tree only.
- It does not prove that the branch is current, that the candidate is approved, or that files outside this pinned tree do not exist.
- Git blob SHA is the Git object identity; separate file-content SHA-256 digests were not computed.
- The manifest's absence claims remain bounded to the exact pinned tree and enumerated path checks. No global or cross-repository absence claim is made.
- The source candidate and Researcher branch were not modified.

## Acceptance boundary

The exact source locator evidence is now independently re-reproduced in this session. The remaining question is whether the Independent Auditor requires additional content SHA-256 digests or further bounded searches beyond the exact tree inventory. F-019 remains OPEN until Independent Auditor retest and explicit acceptance.

**Status:** ENGINEERING REVALIDATION VERIFIED IN SESSION / NO CI TEST CLAIM / AUDITOR CLOSURE NOT CLAIMED.
