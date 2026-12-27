# NCGS-AUDIT-064 — CI execution infrastructure blocker addendum

**Disposition:** WORKFLOW CONFIGURATION VERIFIED / MANUAL DISPATCH ENABLED / TESTS STILL NOT EXECUTED  
**Workflow path:** `.github/workflows/ncgs-validation.yml`  
**Workflow blob after dispatch addition:** `7a9141364374909b583824a13568ced3536033cd`  
**Exact workflow-change commit:** `41579f1aff5b43f4f97df069e58af286a67ece79`  
**Latest run on exact workflow-change commit:** `52159752990`

## 1. Workflow configuration

The NCGS validation workflow is enabled on the Engineering branch and declares:
- `runs-on: ubuntu-latest`;
- checkout, Python setup and dependency installation;
- Draft 2020-12 schema-set meta-validation;
- NCGS unittest discovery;
- preview, applicability and contract-index validators;
- retained validation artifacts.

An explicit `workflow_dispatch` trigger was added so an authorized operator can manually dispatch the same validation workflow without manufacturing a source-code change. This does not bypass runner allocation or change test semantics.

## 2. Execution evidence

Twelve distinct push-triggered workflow runs were observed:

| Run ID | Head SHA | Observed result |
|---|---|---|
| 52127607070 | 3c50ff341a268949b7f5006f9a4d103e83b01b46 | FAILED_BEFORE_STEPS |
| 52127735931 | d866a0741b2dda5a5e9699a8d60db82d97c29e8b | FAILED_BEFORE_STEPS |
| 52128106768 | b08f93b08a5fa98333d070e743b9152bc6173681 | FAILED_BEFORE_STEPS |
| 52128973176 | 8f61ba01906bff8214ed47ef2b97e40dd7c990a5 | FAILED_BEFORE_STEPS |
| 52131825414 | dc84bdb957554f677c08ebb14aa54fa997313d53 | FAILED_BEFORE_STEPS |
| 52153521054 | 717641a2cffba24a7ccaedb771dacecae5aba342 | FAILED_BEFORE_STEPS |
| 52153971720 | 3f759a497e8d7c0b32f1f4924788a0367c65e01c | FAILED_BEFORE_STEPS |
| 52154324464 | d81282ce022f05b9c32f2c50398728685dc48b87 | FAILED_BEFORE_STEPS |
| 52154790553 | 3310a749ca8850c889b85dc8ff707d2237944d22 | FAILED_BEFORE_STEPS |
| 52155335880 | 327c72333d6b5af0a4e3f534e5c7ed76ed4ea473 | FAILED_BEFORE_STEPS |
| 52155756891 | 5433e1d5cbba44354175ef562b5fc51f61ff272b | FAILED_BEFORE_STEPS |
| 52159752990 | 41579f1aff5b43f4f97df069e58af286a67ece79 | FAILED_BEFORE_STEPS |

For all 12 distinct runs, the job record reports:
- `runner_id = 0`;
- empty `runner_name`;
- label `ubuntu-latest`;
- zero steps.

Run `52155756891` was retried as attempt 2 (job `161289490119`); the retry also failed before any step and produced no downloadable job log. The latest run `52159752990` on the exact workflow-change commit likewise failed before steps (job `161289683901`, runner_id 0, zero steps).

## 3. Interpretation

**Observed:** GitHub Actions creates the workflow run and job, but no runner is assigned and no step starts.

**Unknown:** The precise platform/repository cause of runner allocation failure. No logs exist to prove a more specific cause.

**Not established:** Python dependency installation, Draft 2020-12 schema validation, preview validator execution, applicability validation, contract-index validation, unit tests, artifact upload, or any CI PASS.

The result is an execution-infrastructure failure before test execution. It is not a test failure and must not be reported as a PASS.

## 4. Required external action

A repository administrator or Owner with the appropriate GitHub Actions permissions must inspect repository Actions settings, runner availability/entitlements and service-side job assignment. Once runner allocation is restored, dispatch the workflow manually or push an authorized validation-scope change, then retain the exact run, job, step logs and artifacts.

Engineering cannot repair GitHub-hosted runner allocation through repository source changes alone.

**Test status:** NOT EXECUTED.  
**Finding status:** F-032 remains OPEN; no CI acceptance claimed.
