# NCGS-AUD-2026-006 — Unresolved finding-reference reconciliation

**Disposition:** ENGINEER-OWNED IMMUTABLE MAPPING CREATED / 19 OF 19 OCCURRENCES RESOLVED TO CANONICAL OR EXPLICIT LEGACY DISPOSITION / INDEPENDENT AUDITOR RETEST PENDING  
**Candidate:** `90f59b5c32bd91c0be9d9affc705083af056160e`  
**Researcher active register:** blob `6625ac846a750ae6dd4a2e11ed31e84e1743ca17`  
**Researcher findings register:** blob `5289dd9c22fd03ead5d1b20511e5665ff5b5eb9e`  
**Auditor unresolved-reference report:** blob `a50451ca51745b3bf3e4bc090b995701a69cec39`  
**Researcher master report:** blob `9fcea0e72473e55d040571eeb7f14f4ace7520cd`  
**Researcher changelog:** blob `a9c20c9b72f2b4e3d7b410d9ca01c4d5ecfa6312`  
**Mapping artifact:** `contracts/NCGS/evidence/engineering/NCGS_AUD_006_FINDING_REFERENCE_MAPPING_20261227.csv`

## Reproduction

The Auditor's AUDIT-064 CSV contains 19 unresolved occurrences across 17 registry IDs and nine distinct raw references. The active Researcher findings register contains 43 current findings and does not contain every historical shorthand used by the registry.

The mapping distinguishes:
- current canonical finding IDs;
- prefixed/unprefixed aliases of the same current finding;
- historical references with an explicit legacy disposition that are not current OPEN findings.

## Resolution summary

| Raw reference | Resolution | Disposition |
|---|---|---|
| `F-010` | `LEGACY:F-010` | Candidate retest passed; Owner Adoption pending |
| `F-022` | `NCGS-F-022` | Current finding OPEN |
| `F-019` | `NCGS-F-019` | Current finding OPEN |
| `F-021` | `NCGS-F-021` | Current finding OPEN |
| `NCGS-F-009` | `F-009` | Current finding OPEN |
| `NCGS-F-007` | `F-007` | Current finding BLOCKED |
| `NCGS-F-001` | `F-001` | Current finding OPEN |
| `F-006` | `LEGACY:F-006` | Previously verified remediated for this candidate SHA; revision-specific retest remains required |
| `F-008` | `LEGACY:F-008` | Candidate retest passed; Owner Adoption pending |

The CSV preserves all affected registry IDs and the evidence basis for each resolution. It does not silently convert legacy dispositions into current findings or claim Owner Adoption.

## Exact occurrence accounting

- 9 distinct raw references.
- 19 total occurrences.
- 17 affected registry IDs.
- 7 raw references resolve to current canonical findings or aliases.
- 3 references resolve to explicit legacy dispositions: F-006, F-008 and F-010.
- 0 new canonical finding IDs allocated.
- 0 Researcher or Auditor source artifacts modified.

## Governance and limits

1. The Researcher register and reports remain read-only.
2. The Auditor report and source branch remain read-only.
3. No new finding ID was created; historical references are explicitly labeled as legacy.
4. F-007 remains BLOCKED; F-001/F-019/F-021/F-022/F-009 remain OPEN.
5. F-006's historical verified-remediated status is not a blanket claim for future revisions; revision-specific retest remains required.
6. F-008/F-010 Owner Adoption is still pending and cannot be inferred from technical retest.
7. Only the Independent Auditor can accept this mapping and close NCGS-AUD-2026-006.

**Acceptance:** NOT CLAIMED. Independent Auditor retest pending.
