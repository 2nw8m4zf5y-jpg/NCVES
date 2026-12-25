# NCVES Contract Element ID Extraction Correction — 001

Status: ENGINEERING CORRECTION RECORDED / CANDIDATES NOT AUDITED / PRODUCTION DISABLED.

## Defect
The Rev0.1.0 extractor used an overly restrictive requirement-line pattern and recognized only 18 of 245 bold NCVES-SYS requirement definitions. The initial candidate catalogue therefore contained 429 structural elements but omitted 227 normative requirement records.

## Correction
- Preserved the complete Rev0.1.0 candidate artifacts unchanged.
- Re-scanned the pinned contract source and identified 227 missing requirement definitions.
- Appended IDs NCVES-CEL-000430 through NCVES-CEL-000656; no existing candidate ID was reused or renumbered.
- Added 227 native identity records, 227 UITS TEST candidates, 227 NOT_REVIEWED mappings, 227 parent relationships, 227 revision bindings and 227 hash-chained events.

## Corrected totals

{
  "contract_bold_requirement_definitions": 245,
  "previously_registered_requirement_definitions": 18,
  "newly_appended_requirements": 227,
  "total_elements": 656,
  "by_type": {
    "DOCUMENT_ROOT": 1,
    "HEADING": 72,
    "LIST_ITEM": 295,
    "SYSTEM_REQUIREMENT": 245,
    "TABLE_ROW": 43
  },
  "uits_test_candidates": 656,
  "mappings_not_reviewed": 656,
  "relationships": 655,
  "events": 656
}

## Source pin

Repository: 2nw8m4zf5y-jpg/NCVES
Branch: engineering/ncves-id-universe-layered-20261225
Commit: 3d03671ab2eb806ce34ef7753167b12e6819cd3d
Path: specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.1.0.md
Blob SHA: 120407d9cd749348f0de242bd045beba831f4d7b

## Limits

The 245 requirement rows are source-observed. All UITS identities remain TEST-mode candidates, mappings remain NOT_REVIEWED and independent review remains pending. The namespace catalogue extension is proposed, not production-approved. This correction does not make the contract normatively effective and does not authorize production allocation, source write-back or runtime consumption.
