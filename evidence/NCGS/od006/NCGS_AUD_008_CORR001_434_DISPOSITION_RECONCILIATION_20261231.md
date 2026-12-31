# NCGS-AUD-2026-008 — 434-row preview disposition reconciliation CORR-001

Date: 2026-12-31
Status: ENGINEERING DISPOSITION COMPLETE / STATIC ORACLE PASS WITH LIMITATIONS / INDEPENDENT AUDITOR RETEST PENDING

## Exact source identities
- Repository: 2nw8m4zf5y-jpg/Documents
- Branch: engineering/ncgs-level2-audit065-remediation-20261231
- Immutable raw mismatch register blob: 0b90f3ebfa20197c771580ee90888ab332f2564c
- Original 434-row disposition map blob: e44c9d97fc4aa369f2b63cbfbbf2f70c41d8132f
- Successor 434-row disposition map blob: 517d69a7ea9e4a36e68f573f9140b171706a0b18
- Candidate contract blob: 1394c265f6e4ebcd939c7752772d83b4a3e29a8d
- Candidate registry blob: fe1f97ade8c0eb77a9b8138fa17e70d7a46beb96
- Static oracle report blob: 87f5ab6fe3f37009bdff15f0ebc6724381a43499 (STATIC-ORACLE-001) and 389ee14e727feca4a9e874708f8284e0ff61642f (STATIC-ORACLE-003)

## Reconciliation performed

The immutable raw mismatch register contains 434 unique IDs. The original disposition map also contains 434 unique IDs and exactly matches the raw ID set. Its historical crosswalk field has 386 INCLUDED and 48 OMITTED rows.

The 48 historical omissions are all suffix-marker cases:
- 48 omitted suffix-marker rows;
- 0 omitted inline-marker rows.
The full mismatch population is:
- 159 suffix-marker preceding-U+0020 cases;
- 275 inline-marker list-item whitespace cases;
- 434 total.

Owner Decision ENG-NCGS-OD-001 resolves the marker boundary: remove only the exact identity token and preserve the immediately preceding U+0020 as source content, consistently for suffix and inline marker forms.

A successor map `NCGS_AUD_008_434_ROW_DISPOSITION_MAP_CORR001.csv` was created with all original fields preserved and five new disposition/provenance fields. Every one of the 434 rows now has:
- owner_decision_ref = ENG-NCGS-OD-001;
- final_disposition_status = EXPLICITLY_DISPOSITIONED;
- an exact suffix/inline marker disposition;
- static preview reconstruction status;
- explicit historical crosswalk inclusion/omission disposition;
- exact contract, registry, raw-register and static-oracle blob references.

The 48 rows are not silently deleted, normalized or relabelled as historically included. Their old `OMITTED_FROM_386_CROSSWALK` state is preserved and paired with an explicit explanation that they were suffix-marker cases omitted by the historical range-count crosswalk and are now explicitly dispositioned under OD-001.

## Static oracle evidence

STATIC-ORACLE-003 reports:
- registry entries: 758;
- preview matches: 758;
- suffix previews reconstructed: 159/159;
- inline corrections verified: 275/275;
- raw mismatch rows: 434;
- historical crosswalk count: 386 included / 48 omitted;
- all recorded checks true; no failures;
- status PASS_WITH_LIMITATIONS.

This is a bounded Code Mode reconstruction, not Python CLI, Draft 2020-12 runtime, CI, or Independent Auditor verification.

## Remaining audit criteria

The successor map now supplies an explicit disposition for every raw mismatch and a reason/Owner marker-boundary decision for all 48 historical omissions. Engineering has not independently adjudicated the Auditor's acceptance criterion or closed NCGS-AUD-2026-008. The Independent Auditor must reproduce the 434-row mapping against the exact candidate SHA, verify all 48 reasons and the OD-001 application, and confirm the preview results independently.

## Non-claims

- No immutable raw mismatch register was changed.
- The original disposition map remains preserved.
- No Auditor-owned finding register or report was changed.
- No independent acceptance or finding closure is claimed.
- Runtime/CI remains NOT VERIFIED.
