# NCVES Evaluation and Oracle Model

**Document ID:** NCVES-STD-ORC-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Prepared:** 2026-12-24

## 1. Purpose

Define how NCVES evaluates claims and tests system behavior without allowing the system under test (SUT) to manufacture its own expected result. An Oracle is an expected-result authority or evaluation method, not merely a second output or a model that agrees.

## 2. Evaluation record

Each evaluation binds:
- evaluation ID/revision;
- explicit research question and claim;
- scope and applicability;
- criterion and decision rule;
- SUT identity/version and exact run context;
- scenario and fixture identity/revision;
- Oracle binding and expected-result authority;
- evaluator/scorer identity and version;
- inputs, outputs, raw observations and timestamps;
- budget, retries, tools and environment;
- limitations, uncertainty and failure disposition.

## 3. Oracle registry entry

Each Oracle entry records:
- stable Oracle ID and immutable revision;
- method type and supported claim classes;
- author, maintainer and custodian;
- expected-result source, revision, authority and derivation;
- code/parser/normalization dependencies;
- fixtures/datasets and access boundary;
- model/provider/prompt/runtime dependencies, if any;
- evaluator and scoring logic;
- calibration and known limitations;
- independence dimensions and common-mode analysis;
- lifecycle state, revocation and supersession.

## 4. Independence assessment

Independence is assessed across:
1. expected-result authority;
2. authorship and review;
3. source data and fixture lineage;
4. parser, normalization and extraction;
5. model, prompt and retrieval;
6. runtime, libraries and tools;
7. evaluator/scoring implementation;
8. operator, credentials, custody and organizational control where relevant.

Different plugin names, models, prompts, repeated runs or human-readable reports do not by themselves prove independence. If a separate independent Oracle is infeasible, record the limitation and use a qualified human adjudication route where appropriate.

## 5. Oracle decision states

- VALID: authority and method reviewed for the stated claim class.
- LIMITED: usable only within declared scope/limitations.
- NOT_INDEPENDENT: common-mode dependency prevents independent acceptance.
- DISPUTED: conflicting expected results or unresolved authority.
- REVOKED / STALE: cannot support new PASS without revalidation.
- UNKNOWN: provenance or authority not established.

Missing mandatory Oracle => BLOCKED or INCONCLUSIVE. Unknown expected-result authority => INCONCLUSIVE/BLOCKED. Conflicting Oracle => DISPUTED. No PASS may be inferred from SUT output alone.

## 6. Evaluation methods

Choose methods appropriate to claim class:
- deterministic reference cases;
- property-based testing;
- metamorphic testing;
- differential testing;
- mutation testing;
- expert rubric and adjudication;
- blind/held-out challenge;
- statistical evaluation with declared sampling and uncertainty;
- adversarial/negative tests.

Method choice must be justified. A numeric score without task validity, dataset provenance, sampling, confidence/uncertainty and failure analysis is not a reliable conclusion.

## 7. Contamination and validity controls

Record training/tuning/acceptance dataset boundaries; detect duplicate/overlap; protect held-out sets; preserve source and fixture lineage; detect shortcut behavior; inspect broken tasks and invalid ground truth; calibrate automated judgments against qualified human review when required.

## 8. Requirement and roadmap trace

Primary requirements: NCVES-SYS-109–136, 299–303, and function-level Oracle requirements in NCVES-SYS-266–270.  
Primary work items: PH-08-WI-001 through PH-08-WI-007.  
Related gates: NCVES-GATE-07 and NCVES-GATE-08.

**Status:** DRAFT / NOT VERIFIED / OWNER REVIEW REQUIRED.