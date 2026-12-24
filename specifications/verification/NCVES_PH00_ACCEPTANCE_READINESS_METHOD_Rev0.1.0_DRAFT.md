# NCVES PH-00 Acceptance Readiness Matrix — Draft

**Document ID:** NCVES-VER-PH00-READINESS-001  
**Revision:** 0.1.0  
**Status:** DRAFT / NOT READY FOR EXECUTION  
**Normative effect:** NONE  
**Source:** Foundation Acceptance Tests Rev0.1.0 and Charter Review Matrix DRAFT

## 1. Purpose

This matrix addresses NCVES-AUDIT-028 finding F-006 by separating a test definition from an executable, observable and independently judged test. It includes the 21 PH-00 foundation cases and 12 charter review cases.

## 2. Readiness rule

Every case must have, before execution:
1. pinned fixture/source and exact revision;
2. executable procedure, including actions and sequence;
3. expected result with an identified authority and provenance;
4. observation method and captured raw output;
5. environment, configuration and tool/version;
6. evaluator route, including independence/common-mode limitations or qualified human adjudication;
7. measurable pass/fail and failure disposition;
8. evidence location and exact-SHA/run binding.

A test objective and pass-criterion sentence alone are not an executable test specification.

## 3. Current matrix disposition

The companion CSV retains all 21 PH-00 cases and 12 charter review cases. Each is marked:
- readiness: NOT_READY;
- procedure: HIGH_LEVEL_ONLY or REVIEW_PROMPT_ONLY;
- fixture/source pin: NOT_PINNED;
- expected-result authority: NOT_ASSIGNED;
- observation method/environment/tool version: NOT_DEFINED;
- evaluator route: NOT_ASSIGNED;
- execution: NOT_EXECUTED.

No acceptance test has been run or promoted. The 34 non-PH00 foundation tests remain in the original suite and retain their existing NOT_EXECUTED status.

## 4. Execution gate

Do not execute a case as an acceptance test until its procedure, fixture, Oracle/human authority, observation, environment and evidence plan are complete and reviewed. Preserve failed attempts. A successful static validator or CI run does not change any test execution status.

## 5. Status

This matrix is a readiness worklist only. It does not close F-006, create Oracle independence, or establish PH-00 acceptance.
