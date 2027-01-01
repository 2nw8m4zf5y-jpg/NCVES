# NCVES PH-00 — Research Review SYS-051…SYS-062 Rev0.1.2 DRAFT

**Document ID:** NCVES-PH00-REVIEW-SYS051-SYS062-20261230
**Date:** 2027-01-01
**Status:** PRELIMINARY ROW-LEVEL REVIEW / NOT ACCEPTED / NOT AUDITED / NOT TESTED
**Normative effect:** NONE
**Scope:** B06 SYS-051…SYS-062 (12 requirements), within FND-008 Group 03 SYS-051…SYS-075.
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226
**Dedicated B06 research branch:** research/ncves-ph00-group06-sys049-sys062-20261224 (Rev0.1.0 baseline only; successor drafts remain on the PH00 working branch; no promotion claimed)
**Current B06 successor inputs:** Report Rev0.2.4, Evidence Matrix Rev0.2.2, Review Matrix Rev0.1.2

## 1. Purpose and authority

This review examines the exact Contract Rev0.3.0 declarations for SYS-051…SYS-062, the B06 research report Rev0.2.4 and evidence matrix Rev0.2.2, Requirements Register Rev0.1.0, and candidate Roadmap Rev1.2.0 mappings.

The contract and register remain DRAFT inputs; the roadmap remains DRAFT / Owner review required / non-normative. External W3C and NARA sources are comparative evidence only. They do not mandate RDF, OWL, SKOS, PROV or SHACL as NCVES implementation technologies.

## 2. Source and baseline integrity

Pinned internal sources:
- Contract Rev0.3.0 blob e6a0bf2f11ac32467db93595202566b9e96cc575.
- Requirements Register Rev0.1.0 blob 48ba9c818ce27ba001fef303e790782f726b39fe.
- Roadmap Rev1.2.0 blob dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7.
- B06 report Rev0.2.4, evidence matrix Rev0.2.2 and review matrix Rev0.1.2 are the current working-branch successor inputs.

External sources were opened directly on 2026-12-30:
- RDF 1.1 Recommendation: graph triples and language-tagged strings.
- OWL 2 Primer Recommendation: open-world versus closed-world assumption and entity/property modeling.
- SKOS Recommendation: concept mapping relations and their exact symmetry/transitivity semantics.
- PROV-O and PROV-DM Recommendations: provenance and derivation.
- SHACL 2017 Recommendation: structural validation against declared shapes.
- NARA Digitization Quality Management Guide (2023): source inventory and digitized-output completeness in US federal archival digitization.

The SHACL 1.2 Core Working Draft is a separate publication from the 2017 Recommendation. It is not treated as a Recommendation or as a mandatory NCVES standard.

## 3. Row-level findings

### SYS-051 — Relation vocabulary and semantics
The contract enumerates relation names but does not define endpoint types, direction, inverse, cardinality, symmetry, transitivity, temporal semantics or prohibited inference. SKOS exactMatch is symmetric and transitive; closeMatch is symmetric and non-transitive. Those semantics must not be copied indiscriminately to NCVES relations. Supports/challenges and conflicts-with need explicit NCVES semantics.

**Disposition:** UNDERSPECIFIED.

### SYS-052 — Relation identity and required metadata
The contract requires type, endpoints, provenance, creation event and lifecycle status. RDF triples do not inherently create a stable first-class relation identity. PROV-DM permits derivation ID, activity, generation and usage to be optional, whereas NCVES requires relation metadata. SHACL can validate a declared shape but cannot define lifecycle or deletion policy.

**Disposition:** UNDERSPECIFIED.

### SYS-053 — Coexisting disputed interpretations
OWL's open-world assumption means absence of a statement is not equivalent to falsity. PROV-O supports attribution. Neither defines a dispute workflow. NCVES still needs an explicit interpretation/dispute record with scope, author, evidence, status, resolution authority and decision event.

**Disposition:** UNDERSPECIFIED.

### SYS-054 — Applicability dimensions
The contract names scope, jurisdiction/context, effective dates and conditions but lacks valid-time versus transaction-time semantics, timezone/date precision, context taxonomy, condition language and precedence. OWL formal modeling does not supply these NCVES policies.

**Disposition:** UNDERSPECIFIED.

### SYS-055 — Original language and translation
RDF language-tagged strings represent text paired with language tags; PROV-O can express derivative lineage. These do not establish translation alignment, translation method/model/version, human review, confidence or segment-level source linkage. Original text must remain independently preserved.

**Disposition:** UNDERSPECIFIED.

### SYS-056 — Split and merge mappings
PROV-DM supports entity derivation and qualified derivation; it does not prescribe NCVES split/merge granularity or evidence inheritance. Source ranges, target ranges, lossiness, many-to-many mapping, transformation activity and retained predecessor identities remain undefined. Earlier B06 drafts cited RM-NCVES-PH-03-WI-003 as an additional candidate. Owner Disposition ODR-REQ-003 Option B rejects that additional mapping; current B06 report Rev0.2.4 and review matrix Rev0.1.2 remove it from active evidence/candidate fields. Requirements Register candidates remain proposed/unapproved.

**Disposition:** UNDERSPECIFIED / OWNER-DIRECTED MAPPING DISPOSITION APPLIED.

### SYS-057 — Addressable source-unit accounting
NARA provides a useful digitization-specific analogy for inventory-based accounting and source/output comparison. NCVES still needs its own definition of addressable unit, in-scope boundary, source inventory authority, granularity, nested/overlapping units and controlled reasons for unitemized status. A registry cannot be its own completeness oracle.

**Disposition:** UNDERSPECIFIED.

### SYS-058 — Multidimensional counts
The contract names source section, item type, extraction status and exclusion reason. It does not define controlled vocabularies, nested-section allocation, overlapping categories, unique counting, gross/adjusted denominators, unknown states or aggregation/reconciliation rules. SHACL can validate supplied fields but cannot prove denominator correctness.

**Disposition:** UNDERSPECIFIED.

### SYS-059 — Duplicate detection and resolution
SKOS exactMatch/closeMatch describe concept mappings, not automatic source-item duplicate decisions. ExactMatch is symmetric/transitive; closeMatch is symmetric/non-transitive. NCVES needs duplicate classes, false-positive review, decision authority, merge/supersede behavior and preservation of original IDs/evidence. Earlier B06 drafts cited RM-NCVES-PH-03-WI-003 as an additional candidate. Owner Disposition ODR-REQ-003 Option B rejects that additional mapping; current B06 report Rev0.2.4 and review matrix Rev0.1.2 remove it from active evidence/candidate fields. Requirements Register candidates remain proposed/unapproved.

**Disposition:** CONDITIONAL / UNDERSPECIFIED / OWNER-DIRECTED MAPPING DISPOSITION APPLIED.

### SYS-060 — Repeatability
B06 Rev0.2.1 referenced NIST without a corresponding B06 source record. The reference is removed in B06 Rev0.2.2. No external standard is claimed as proof of repeatability. NCVES must define pinned source bytes, method/tool/model version, configuration, environment/dependencies, locale/timezone, randomness, execution envelope, comparison rules, tolerated variance and difference taxonomy. Repeatability and reproducibility must be distinguished.

**Disposition:** UNDERSPECIFIED.

### SYS-061 — Completeness reconciliation
NARA requires inventory-based accounting and source/output comparison in its archival digitization context. SHACL validates against supplied shapes. Neither proves that the source inventory itself is complete. NCVES needs an independent expected-unit inventory/oracle, reconciliation algorithm and explicit missing/extra/duplicate/unitemized exception handling.

**Disposition:** UNDERSPECIFIED.

### SYS-062 — Denominator exclusions
Contract §6.2 and SYS-034 are the internal basis. The B06 NASA waiver analogy is not relied on because no source was pinned. A single policy must define authorization, reason, scope, effective time, audit trail, gross versus adjusted denominators, reversal and prohibition of silent/retroactive exclusions.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

## 4. Stable findings

- FND-011: B06 SYS-060 NIST reference lacked a source record. The reference is removed in corrected B06 Rev0.2.2; original Rev0.1.0 remains historical.
- FND-012: Earlier B06 SYS-056/SYS-059 drafts included an additional RM-NCVES-PH-03-WI-003 claim absent from the Requirements Register candidate mappings. Owner Disposition ODR-REQ-003 Option B rejects it; current B06 report Rev0.2.4 and review matrix Rev0.1.2 remove it from active evidence/candidate fields. FND-012 remains OPEN / AUDITOR RETEST REQUIRED.
- Existing FND-004/FND-009 source-identity findings remain partially remediated.

## 5. Candidate roadmap mapping

For SYS-051…SYS-062 the Requirements Register lists candidate WIs RM-NCVES-PH-02-WI-001…WI-005 and RM-NCVES-PH-03-WI-004, with candidate gates NCVES-GATE-02 and NCVES-GATE-03. These mappings remain PROPOSED_CANDIDATE / Owner approval NOT RECORDED. ODR-REQ-003 Option B rejects the additional WI-003 candidate for SYS-056/SYS-059. No mapping is promoted.

## 6. Verification direction

Use adversarial tests for:
- relation endpoint/type/direction/inverse/cardinality and inference errors;
- relation identity, missing provenance, missing creation event, invalid lifecycle and endpoint deletion;
- conflicting interpretations and explicit resolution;
- time/jurisdiction/context boundary changes;
- source-language preservation and translation alignment;
- split/merge crosswalks, lossiness and evidence inheritance;
- omitted, nested, overlapping and inaccessible source units;
- count recomputation and denominator reconciliation;
- exact/near/semantic/partial duplicates with no automatic deletion;
- same-input reruns under deterministic and nondeterministic conditions;
- incomplete source inventory that self-validates;
- unauthorized, retroactive and hidden denominator exclusions.

## 7. Boundaries

All 12 rows remain preliminary research review only. No requirement, mapping, gate, priority, risk, owner, acceptance criterion or validation method is approved by this review. No product tests, FND-008 acceptance tests, real-source ingestion, Independent Audit, Owner acceptance, merge or normative promotion is claimed.

**Revision note:** Owner-directed successor applying ODR-REQ-003 Option B; no requirement, candidate mapping, gate or normative status is accepted.

**Revision note:** This successor corrects the residual disposition wording for SYS-056/SYS-059. ODR-REQ-003 Option B is applied to active mapping claims; the former mismatch is historical, not a current unresolved mapping discrepancy. Semantic adequacy remains unaccepted and requires independent review.

**End of Research Review SYS-051…SYS-062 Rev0.1.2 DRAFT.**
