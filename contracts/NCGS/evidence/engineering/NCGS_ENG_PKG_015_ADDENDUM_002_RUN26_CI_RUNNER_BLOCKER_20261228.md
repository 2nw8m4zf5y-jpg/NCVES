# NCGS-ENG-PKG-015 Addendum 002 — exact-head CI runner blocker

**Date:** 2026-12-28  
**Scope:** F-032 CI evidence and F-036 graph-hardening verification  
**Status:** RUN #26 AND RETRY FAILED BEFORE RUNNER ASSIGNMENT / TESTS NOT EXECUTED

## 1. Exact source commit

- Repository: 2nw8m4zf5y-jpg/Documents
- Branch: engineering/ncgs-rev040-audit064-remediation-20261227
- Exact head: 7febf6d488ac915485a3187bc0f221e7bcfaa79e
- F-036 validator blob: d8403b54c1b2932b3ff569a7f348cbc1825b4dfd
- F-036 test blob: f2e6331eb0be4e058b7d9d1372eda20d12271c88
- Test README blob: 708f11ff51dc69b8e0b7d80788846d0b62d55c3c
- F-036 Addendum 001 blob: b1c64942840b29ed62044d3557c2c092abb54eb3

The push-triggered workflow was associated with this exact commit.

## 2. Run #26 observations

- Workflow run ID: 52321538671
- Run number: 26
- Event: push
- Attempt 1: completed / failure
- Attempt 2: completed / failure after retry
- Job name: Draft 2020-12, registry, preview and regression tests
- Attempt 1 job ID: 161817285945
- Attempt 2 job payload returned the same job ID by the GitHub attempt endpoint; run metadata reports run_attempt=2.
- Both attempts: runner_id=0; runner_name empty; steps=[].
- No checkout, Python setup, dependency installation, schema validation, unit test, preview validation or object-graph validator step ran.

## 3. Correct status semantics

This is NOT a test failure. The tests were NOT EXECUTED because GitHub Actions did not allocate a runner. Retrying the failed job did not resolve the allocation failure.

The cumulative push-run count in the Engineering matrix is now 26. Runs 21–26 have been inspected for runner allocation and zero-step behavior; no test execution evidence exists.

## 4. F-036 status

The validator and two regression methods are present at exact source commit 7febf6d488ac915485a3187bc0f221e7bcfaa79e. The source and test files were fetched back from the branch and their Git blob SHAs matched the committed objects. The test module contains 13 test methods, and the README count is 13.

However:
- Python unittest execution: NOT EXECUTED.
- CI validation: NOT EXECUTED.
- Independent Auditor retest: PENDING.
- Owner acceptance: NOT RECORDED.
- F-036: OPEN.

The earlier F-036 Addendum 001 records the source changes. This addendum records the exact-head CI blocker and does not upgrade the verification status.

## 5. Required external action

A repository Owner/admin or GitHub Actions service administrator must restore runner allocation or authorize an approved alternate execution environment. Engineering must not report PASS or infer that the validator works in production from source inspection alone.
