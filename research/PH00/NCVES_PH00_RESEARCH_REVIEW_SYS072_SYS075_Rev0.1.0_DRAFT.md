# NCVES PH-00 — Research Review SYS-072…SYS-075 Rev0.1.0 DRAFT

**Document ID:** NCVES-PH00-REVIEW-SYS072-SYS075-20261230
**Date:** 2026-12-30
**Status:** PRELIMINARY ROW-LEVEL REVIEW / NOT ACCEPTED / NOT AUDITED / NOT TESTED
**Normative effect:** NONE
**Scope:** B08 SYS-072…SYS-075 only (4 requirements), to complete the remaining SYS-051…SYS-075 rows in FND-008 Group 03.
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Purpose and authority

This review examines exact Contract Rev0.3.0 declarations, B08 Research Batch 08 report Rev0.1.0 and evidence matrix Rev0.1.0, Requirements Register Rev0.1.0, and current candidate Roadmap Rev1.2.0 mappings.

The contract and register remain DRAFT inputs. Roadmap Rev1.2.0 remains DRAFT / Owner review required / non-normative. NASA material is comparative engineering guidance, not a universal NCVES mandate.

## 2. B08 source lineage

B08 report, matrix and session log were fetched from original NCVES and Documents B08 branches and current NCVES and Documents working branches. All four copies of each file matched exact expected blob SHA and byte-identical content:
- report 6c875483273336c2533ab94024de1881244f4a35;
- matrix cff7c1ef4a2f783886b4bbd7cd688c10aae328bb;
- session log 5a88a09ba3478c30212362d08aca8c9e50dcca90.

B08 report pins historical Roadmap Rev1.0.0 blob e908783993bedc1ef781f1721a6b0d036ea9d4ab. Current candidate mapping target is Roadmap Rev1.2.0 blob dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7. This extends FND-003 to B08.

## 3. Source identity and metadata

B08 source S-02 is titled “NASA Work Breakdown Structure Handbook (SP-3404)” but its URL resolves to a PDF whose title page identifies NASA/SP-20210023927, November 2021. NASA NTRS identifies NASA/SP-3404 as a publication dated 2019-11-01 (Document ID 20200000300). The 2021 PDF's revision record shows Revision D, November 2021, and Revision C, September 2019. These are versions in the same handbook lineage but distinct publication identifiers. The original researcher's intended edition is UNKNOWN. The review preserves both source identities and does not silently substitute one for the other. FND-015 records the mismatch.

B08 bibliography S-01…S-05 lacks per-source access dates and exact claim-level locators. The review source register supplies direct access dates and locators; original B08 report remains unchanged. FND-014 records the metadata defect.

## 4. Row-level findings

### SYS-072 — Work-item definition
NASA SE Handbook §6.1 describes scope, roles/responsibilities, technical work, deliverables, entry/success criteria and planning dependencies. NASA WBS guidance decomposes work into manageable elements. Neither defines NCVES's mandatory field schema. Required/optional fields, N/A semantics, owner role, dependency types, acceptance authority, evidence form and stopping rule remain underspecified.

**Disposition:** UNDERSPECIFIED.

### SYS-073 — Dependency graph and cycles
NASA technical planning discusses sequencing and precedence relationships, but does not define NCVES graph validation or cycle exception policy. Define edge types, self-loops, cycle detection, strongly connected components, permissible iterative cycles, justification records, approving authority and termination criteria.

**Disposition:** UNDERSPECIFIED.

### SYS-074 — Prioritization
NASA §6.1 and §6.4 provide examples of technical planning and risk assessment, not NCVES scoring weights. The SHOULD wording permits tailoring. Define scales and evidence for each factor, whether a vector or scalar score is used, weights/tie-breakers, hard dependency constraints, overrides and rationale. Avoid invented universal weights.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

### SYS-075 — Roadmap entity types
NASA WBS guidance defines work decomposition and deliverable/work-product elements; NASA technical planning discusses life-cycle phases and milestones. Neither supplies the complete NCVES type system. Define schemas and distinct relations for phase, gate, milestone, task and deliverable, including ownership, lifecycle, containment, gate decision, milestone event, task activity and deliverable artifact identity.

**Disposition:** UNDERSPECIFIED.

## 5. Current roadmap mapping

Requirements Register candidate_wi_ids for all four rows contain:
- RM-NCVES-PH-04-WI-001…WI-006;
- RM-NCVES-PH-05-WI-001, WI-002 and WI-004.

All exact IDs exist in Roadmap Rev1.2.0. Candidate gate is NCVES-GATE-04. Mapping status remains PROPOSED_CANDIDATE; Owner approval is NOT RECORDED. No mapping is promoted.

## 6. Stable findings

- FND-014: B08 source bibliography lacks per-source access dates and claim-level locators; partially remedied by the review source register.
- FND-015: B08 S-02 publication identifier/URL edition mismatch; both 2019 NASA/SP-3404 and 2021 NASA/SP-20210023927 are recorded separately; original intended edition remains UNKNOWN.
- FND-003: B08 historical Roadmap Rev1.0.0 baseline retained; current candidate alignment mapped to Rev1.2.0.

## 7. Verification direction

Test missing/contradictory work-item fields; N/A and unknown states; dependency DAGs, self-loops and justified iterative cycles; risk/urgency/cost profiles with hard dependencies and overrides; and roadmap entity-type confusion, invalid containment and gate/milestone/task/deliverable substitution.

No test execution is claimed.

## 8. Group boundary and next queue

With SYS-072…SYS-075, preliminary row-level review coverage for FND-008 Group 03 (SYS-051…SYS-075) is complete across the B06, B07 and B08 slices. This does not close the group or FND-008: independent review, required acceptance tests, Owner disposition and all mandated gates remain outstanding.

The next ordered group is Group 04 (SYS-076…SYS-100). B08 also contains SYS-076…SYS-081, but only those rows are eligible after Group 04 authorization; they are not included in this review.

## 9. Boundaries

All four rows remain preliminary review only. No work-item schema, dependency policy, prioritization algorithm, roadmap type model, mapping, gate, priority, risk, owner, acceptance criterion or validation method is approved. No product test, FND-008 acceptance test, real-source ingestion, Independent Audit, Owner acceptance, merge or normative promotion is claimed.

**End of Research Review SYS-072…SYS-075 Rev0.1.0 DRAFT.**
