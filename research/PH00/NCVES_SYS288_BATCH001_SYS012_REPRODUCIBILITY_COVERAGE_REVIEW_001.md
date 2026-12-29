# NCVES PH-00 / FND-008 Batch001 — SYS-012 Reproducibility Coverage and Limits Review 001

**Artifact:** NCVES_SYS288_BATCH001_SYS012_REPRODUCIBILITY_COVERAGE_REVIEW_001  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE REPRODUCIBILITY DESIGN REVIEW / NOT APPROVED / NOT EXECUTED  
**Formal test ID:** NONE ASSIGNED  
**Related draft case:** FND-018 (referenced, not modified)  
**Normative effect:** NONE  
**Scope:** NCVES-SYS-012 only.

## 1. Objective and exact clause

System Contract Rev0.3.0 (blob `e6a0bf2f11ac32467db93595202566b9e96cc575`) declares:

“The system SHOULD preserve enough information to reproduce material research steps, subject to lawful access, privacy, confidentiality, and retention constraints.”

Existing verification text: “clean-environment replay exercise.”

Decision Evidence Request Map 002 allows bounded reproducibility design, but prohibits imposing deterministic replay. Owner approval is required for reproducibility assurance context; privacy/legal authority is required for lawful access/retention exceptions.

## 2. Source-support limits

Claim-Support Reassessment 004 (blob `597b111afd69ac0ef26912effa7a8058cd981e85`) records:
- B02:E-14 PROV-DM supports provenance entities, activities, agents and derivation.
- B02:E-20 NIST Privacy Framework 1.1 is voluntary privacy-risk-management context, not law.
- B02:E-21 Reproducible Builds defines bit-identical build reproduction from the same source, environment and instructions.
- B02:E-22 SLSA Build Provenance v1.2 records build definition, parameters, dependencies, builder identity/version and run metadata.

Reproducible Builds and SLSA are narrower than general research reproducibility. They do not establish deterministic replay for nondeterministic AI-assisted research, lawful retention of every input, or a universal reproducibility level.

## 3. Inspected draft artifacts

1. Source and Evidence Provenance Specification Rev0.1.0 DRAFT, blob `8e0da9aeab21d5ce79d9ccff7d8c1c2b5f6326da`.
   - Separates SourceArtifact and immutable SourceRevision.
   - Records retrieval method/time, media type, byte length, digest when permitted, raw object/authorized immutable reference, tool/version, warnings and authenticity limitations.
   - Records transformation inputs/outputs, type, tool/parser/model version, configuration/prompts, actor/time, output digest and limitations.
   - Recommends a reproducibility bundle with session/scope, source/revision manifest, itemization, method/schema/configuration versions, scenarios/Oracle bindings, raw observations, evidence graph, run environment/dependencies/tool versions and limitations.
   - Explicitly states that when raw retention is prohibited, record the reason, authority, permitted retrieval reference, available revision token and reproducibility limitation; do not claim full reproducibility.
   - Status: DRAFT / OWNER REVIEW REQUIRED.
2. ConOps Rev0.1.0 DRAFT, blob `b9f8d1af4ebedae43ffd2abfbba468bf8fafcc0f`, defines intended workflows and source pinning but is not implementation evidence.
3. Work-Package Model Rev0.1.0 DRAFT, blob `761c9d3389165778124f9a4cd3436fdc8b1f636a`, binds activation to source/requirement baselines, dependencies, grants, budgets, stop conditions and evidence requirements.
4. Oracle and Evaluation Model Rev0.1.0 DRAFT, blob `660ddea24f1a24ac551c3e00d968ad0772b15788`, binds evaluation to SUT/version/run context, scenario, Oracle, evaluator, inputs/outputs, tools/environment and limitations.
5. Existing FND-018 in Acceptance Test Protocol Rev0.1.0 DRAFT, blob `9fa27f7bc195454c697bb77c35f79d6491cf551e`, combines SYS-005/SYS-012/SYS-013 traceability, reproducibility limits and append-only history. Its specification status is `BLOCKED_EVIDENCE_STORE`; execution status is `NOT_EXECUTED`. It is referenced, not modified.

## 4. Reproducibility distinctions

For analysis only, three distinct situations must not be conflated:

1. **Exact deterministic replay:** where the method is deterministic and inputs, instructions, method/tool/model versions, configuration, environment and dependencies are sufficiently pinned, the same result may be expected. Bit-identical output is a narrower build-specific case, not a universal research promise.
2. **Method/decision reconstruction:** where model behavior, human judgment or external services are nondeterministic, the record may preserve inputs, procedure, versions, observations, rationale and decision path without guaranteeing identical output.
3. **Documented reproduction limitation:** where source access, privacy, confidentiality, lawful retention or provider availability prevents replay, the system records the authority/restriction, permitted reference, missing inputs and explicit limitation. It must not label the work fully reproducible.

These are analytical distinctions, not approved NCVES assurance levels or status vocabulary.

## 5. Coverage result

The companion matrix separates 14 dimensions:
- source and revision pinning;
- method/tool/model versions;
- instructions/prompts/templates;
- configuration/environment/dependencies;
- run/execution record;
- inputs/outputs/raw observations/digests;
- deterministic replay;
- model nondeterminism;
- method/decision reconstruction;
- source retention/access limits;
- privacy/confidentiality constraints;
- invalidation on dependency change;
- FND-018 clean-environment replay;
- Owner/qualified authority dependencies.

### Main limitations

- No reproducibility assurance-level taxonomy is approved.
- No model/provider deterministic replay guarantee is available or claimed.
- No exact model internal state, hidden provider configuration or unavailable version is invented.
- A digest does not establish source authenticity, lawful access or custody.
- No raw source is retained merely to improve replay if retention is prohibited.
- No universal freshness, retention or bitwise-replay threshold is selected.
- Evidence store remains unimplemented; FND-018 is blocked and not executed.

ODR-PH00-011 concerns product-level success measures/target values and remains pending. It does not itself approve a reproducibility assurance level.

## 6. Explicit non-goals

This review does not:
- promise deterministic or bit-identical replay for all research;
- define a universal reproducibility level or score;
- authorize retention of restricted source material;
- determine applicable privacy/IP law for a specific source;
- select an evidence store or trusted custodian;
- modify FND-018, Proposal 004, ODR, test protocol, gate, contract or normative baseline;
- execute a clean-environment replay or claim reproducibility acceptance.

## 7. Artifacts

- NCVES matrix: `research/PH00/NCVES_SYS288_BATCH001_SYS012_REPRODUCIBILITY_COVERAGE_MATRIX_001.csv`
- Documents matrix: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS012_REPRODUCIBILITY_COVERAGE_MATRIX_001.csv`
- Shared Git blob SHA: `2ca7b2f09bdab9d53c4f35ba2a0e8d31f316c9bb`
- Data rows: 14.
- Formal test ID: NONE ASSIGNED.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.

**Result:** draft reproducibility fields are broad; exact replay, reconstruction and documented limitation must remain distinct; evidence store and assurance level remain unresolved / no test executed.

**End of SYS-012 Reproducibility Coverage and Limits Review 001.**
