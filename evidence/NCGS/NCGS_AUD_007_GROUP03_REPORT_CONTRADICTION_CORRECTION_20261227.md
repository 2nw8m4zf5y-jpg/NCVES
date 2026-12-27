# NCGS-AUD-2026-007 — Group03 report contradiction correction addendum

**Disposition:** ENGINEER-OWNED CORRECTION ADDENDUM CREATED / SOURCE REPRODUCED / INDEPENDENT AUDITOR RETEST PENDING  
**Original Researcher report:** `ncves отчеты/исследователь/reports/NCGS-RESEARCH-036_GROUP03_IDS051_075_DEEP_RESEARCH.md`  
**Original report blob:** `b7aa25c818a1e3c76893f616729be788e74716c0`  
**Original evidence ledger:** `ncves отчеты/исследователь/evidence/NCGS-RESEARCH-036_GROUP03_EVIDENCE_LEDGER.md`  
**Ledger blob:** `b749a7cce80611194dc06de32cf61daa9911278e`  
**Corrected active group register:** `ncves отчеты/исследователь/registers/NCGS-RESEARCH-036_GROUP03_25_ID_REGISTER_CORR-001.csv`  
**Register blob:** `8b2a14b4eaff9db558b71242a5850618d94c97ae`  
**Candidate:** `90f59b5c32bd91c0be9d9affc705083af056160e`

## Contradiction reproduced

The original Group03 report contains two mutually incompatible claims:
- §3 states that **25/25 excerpt values reproduce** under the declared policy.
- The immediately following §3 bullet states that IDs `000061–000065` have five trailing-space preview mismatches and that only the other 20 excerpts reproduce exactly.

The Group03 evidence ledger E-123 independently records **20/25 excerpts reproduce**, with five trailing-space preview mismatches in IDs `000061–000065`.

The report's own per-ID assessments for IDs `000061–000065` also identify trailing-space preview mismatches. The corrected Group03 register retains those five records as F-005 preview mismatches.

## Authoritative correction for interpretation

The first sentence of original report §3 claiming “25/25 excerpt values reproduce” is erroneous and must not be relied upon.

Correct statement:
- 25/25 registry entries exist and are contiguous for the batch.
- 25/25 source-line identities verified.
- 25/25 parent references resolve.
- **20/25 excerpt previews reproduce exactly.**
- **5/25 excerpt previews mismatch** because marker removal leaves one trailing U+0020 in the source while the stored preview omits it: IDs `NCGS-000061` through `NCGS-000065`.
- The five mismatches are preview-policy defects, not evidence that the underlying source objects are absent or semantically invalid.

## Scope and preservation

- This is an engineer-owned correction addendum; the original Researcher report, evidence ledger and register remain unchanged.
- The original report blob is preserved as historical evidence.
- No new finding ID is allocated. The contradiction is tracked under NCGS-AUD-2026-007.
- No Researcher or Auditor branch, `main`, Rev0.3.2, or Frozen Master Test Register files were modified.
- The addendum does not change any Researcher verdict or establish Owner acceptance.

## Acceptance

The correction is supported by three mutually reinforcing source artifacts: the original report, its E-123 evidence ledger, and the corrected Group03 register. Independent Auditor must read back the addendum and verify the exact-SHA reconciliation before closing NCGS-AUD-2026-007.

**Status:** ENGINEERING CORRECTION DOCUMENTED / AUDITOR CLOSURE NOT CLAIMED.
