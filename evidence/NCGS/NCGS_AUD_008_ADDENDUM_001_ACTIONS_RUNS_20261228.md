# AUD-008 Addendum 001 — additional GitHub Actions runner-allocation failures

**Date:** 2026-12-28  
**Workflow:** `.github/workflows/ncgs-validation.yml` (workflow ID `470449292`, state ACTIVE)  
**Branch:** `engineering/ncgs-rev040-audit064-remediation-20261227`

## Additional runs observed

The branch now has 18 distinct push-triggered workflow runs, run numbers 1–18. The six runs added after the earlier AUD-008 report are:

| Run | Run ID | Head SHA | Result |
|---:|---:|---|---|
| 13 | 52141933853 | 68a921ed08ac49d93700974569eaaf555add2e48 | completed / failure |
| 14 | 52242472758 | 7dcd8791b6d50650e0797f57ab7a310195198f80 | completed / failure |
| 15 | 52253350402 | 05fd20224d3f9d3fbcb7ef849d557f11e0a61005 | completed / failure |
| 16 | 52253433380 | 2e4d02133ee26215f643ba582fe52aae9ac42af5 | completed / failure |
| 17 | 52253542381 | 2e36eb362d50dac0fe39cfd15bad8d38fe4e21b8 | completed / failure |
| 18 | 52253987966 | 26ef5c75320fe2fdfc984bc24ce9d33eeb0a0ad7 | completed / failure |

For runs 17 and 18, the raw GitHub job payload was inspected:
- run 17 job `161590189848`: `runner_id=0`, empty runner name, zero steps;
- run 18 job `161591640566`: `runner_id=0`, empty runner name, zero steps.

The workflow-job wrapper returned empty step lists for runs 17 and 18. Job-detail retrieval for run 13 returned 404; this addendum does not infer its runner assignment. For runs 14–16, job records were available but did not expose raw runner IDs in the wrapper response; no step execution was returned.

The workflow is ACTIVE. The latest code-bearing run (18) targets commit `26ef5c75320fe2fdfc984bc24ce9d33eeb0a0ad7`, which contains the PKG-011 validator and 11 synthetic boundary tests. It failed before any step began. The subsequent Documents HEAD `91233e084c4abfd201d516bb1748695dcf9bd4f5` contains only the report/matrix update after that code commit and has no separate push run.

## Disposition

- Total distinct push runs observed on the branch: **18**.
- All 18 are reported by GitHub as completed / failure.
- Confirmed runner ID zero and zero steps for runs 17 and 18; earlier AUD-008 records cover the previously inspected runs.
- Python tests, schema validators and preview validator remain **NOT EXECUTED** in Actions.
- Root cause of runner allocation failure remains **UNKNOWN**.
- No conclusion about test correctness can be drawn from these pre-step failures.

**Required external action:** repository Owner/admin or GitHub Actions service must restore runner allocation or explicitly authorize an alternate reproducible execution environment. Engineering must not claim CI PASS or substitute an unbound local result.

F-032 remains OPEN / BLOCKED. F-015 remains OPEN / TEST NOT EXECUTED.
