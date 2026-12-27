# NCGS-ENG-PKG-001 — CI Run Addendum

**Applies to:** NCGS-ENG-PKG-001 F-005 preview remediation and shared NCGS validation workflow  
**Date:** 2026-12-27  
**Status:** CI BLOCKED / ALL TEST STEPS NOT EXECUTED

Five push-triggered workflow runs were observed on the isolated Engineering branch:

| Run | Head SHA | Run ID | Job ID | Conclusion | Steps | Logs | Artifacts |
|---|---|---:|---:|---|---|---|---|
| 1 | 3c50ff341a268949b7f5006f9a4d103e83b01b46 | 52127607070 | 161186689061 | FAILURE | none | none | none |
| 2 | d866a0741b2dda5a5e9699a8d60db82d97c29e8b | 52127735931 | 161187106355 | FAILURE | none | none | none |
| 3 | b08f93b08a5fa98333d070e743b9152bc6173681 | 52128106768 | 161188286321 | FAILURE | none | none | none |
| 4 | 8f61ba01906bff8214ed47ef2b97e40dd7c990a5 | 52128973176 | 161191066977 | FAILURE | none | none | none |
| 5 | dc84bdb957554f677c08ebb14aa54fa997313d53 | 52131825414 | 161200251435 | FAILURE | none | none | none |

For all five runs, GitHub returned a completed failed job with steps=null, logs_url=null and an empty artifacts array. Run 1/2 API evidence also showed runner_id=0. No Python tests, schema validation, preview validator, applicability validator or contract-index validator executed. Job-log retrieval returned no log artifact.

These are not test failures; no test command ran. The underlying runner/Actions cause remains UNKNOWN.

Preserve all five failed attempts. Do not retry repeatedly until runner availability/permissions are confirmed. Owner/repository-administrator action is required to restore an authorized runner or provide an approved alternative execution environment.
