# ORQ-011 Cross-Artifact Field Identity Review

**Artifact ID:** NCVES-RES-SYS288-B007-ORQ011-FIELD-IDENTITY-REVIEW-003  
**Revision:** Rev0.3.0 DRAFT  
**Status:** ENGINEERING STATIC REVIEW / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Review scope

Cross-check run-manifest schema and measurement template field identity across dataset generation, workload measurement and simulation run kinds.

## 2. Defects found

- Rev0.4.0 had exact field identifiers for some conditional run-kind fields but did not define one complete exact identifier set for common environment, dataset, provenance and analysis fields.
- The measurement template used descriptive aliases such as “Host/device”, “OS” and “CPU” while the schema stated that aliases were not allowed.
- ADV-026 required exact conditional field names; its wording did not fully capture common-field aliases.

## 3. Corrections

- Run Manifest Schema Rev0.5.0 defines exact snake_case field identifiers for common and conditional fields.
- Measurement Record Template Rev0.5.0 mirrors the same identifiers.
- Adversarial Matrix Rev0.4.0 clarifies ADV-026 and adds ADV-027 for common-field aliases.

## 4. Status

Successor artifacts are DRAFT / NOT ACCEPTED. ADV-027 NOT_EXECUTED. All 27 counterexamples remain NOT_EXECUTED. No generator, dataset or benchmark executed. No topology, SLO, ODR or normative change.

**Verdict:** FIELD IDENTIFIER SET NORMALIZED IN SUCCESSOR DRAFTS; EXECUTION AND OWNER ACCEPTANCE REMAIN OPEN.

**End of review.**
