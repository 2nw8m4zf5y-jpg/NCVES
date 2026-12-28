# ORQ-012 Decision Support Note — Logical-Module Population and Hierarchy

**Artifact ID:** NCVES-SYS288-B007-ORQ012-DECISION-SUPPORT-001  
**Revision:** Rev0.1.0 DRAFT  
**Status:** SUPPORTING RESEARCH / OWNER REVIEW / NON-NORMATIVE  
**Canonical Owner question:** ORQ-012  
**Affected requirement:** NCVES-SYS-173  
**Related findings:** F-B007-ARC-001 OPEN; F-B007-ARC-002 OPEN  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Purpose and governance identity

The existing Owner Review Question Pack Rev0.3.0 already defines ORQ-012, “Logical-module population and hierarchy.” This note provides source provenance and bounded alternatives for that existing question. It does not create a new Owner-question ID, ODR decision, module ID, owner assignment or normative rule.

ORQ-012 asks whether the 13 modules named in Roadmap §7 should be treated as the top-level logical modules, with five additional Contract §14.1 entries classified as subordinate or cross-cutting responsibilities, or whether another explicit hierarchy should be adopted.

## 2. Direct source baseline

- System Contract Rev0.3.0 §14.1: 18 responsibility entries; DRAFT / OWNER REVIEW REQUIRED.
- Roadmap Rev1.2.0 §7: 13 initial logical module candidates; DRAFT / OWNER REVIEW REQUIRED.
- Architecture 13-to-18 Crosswalk Rev0.2.0: items 01–13 have direct/name-equivalent matches to Roadmap §7; items 14–18 are unclassified additional responsibilities.
- Architecture Module Inventory Matrix Rev0.1.0: 18 candidate rows, research-only.
- Module Descriptor Coverage Matrix Rev0.2.0: 18 candidate rows, all descriptor-incomplete.
- Identity and Traceability Standard Rev0.1.0: provisional namespaces; no module-ID namespace is defined.
- Conceptual Data Model Rev0.1.0: logical aggregates/entities; module-to-aggregate mapping not established.
- README/repository state: foundation DRAFT; runtime engine, real-source connectors, production persistence, build and deployment are not implemented.

Both primary sources are drafts. The 13-to-18 crosswalk and inventory matrices are derived from those same sources, not independent confirmation of a complete module population.

## 3. Population classification

### 3.1 Items 01–13

The first 13 Contract §14.1 responsibilities have direct or name-equivalent matches to Roadmap Rev1.2.0 §7:
1. Session Manager
2. Source Registry
3. Document Adapter Layer
4. Itemization Service
5. Identity and Traceability Registry
6. Roadmap Planner
7. State and Progress Engine
8. Research Method Runtime
9. Scenario and Evaluation Service
10. Evidence Store
11. Review and Decision Boundary
12. Reporting and Projection Layer
13. Extension Manager

These are observed source matches, not approved module identities. All 13 remain NOT APPROVED by Owner, have no stable module ID assigned and have no accountable module owner identified.

### 3.2 Items 14–18

The remaining five Contract §14.1 responsibilities have no separate Roadmap §7 module entry:
14. Capability Registry
15. Executable Function Registry
16. Function Dispatcher and Bounded Execution Runtime
17. Work-Package Scheduler and Invocation Ledger
18. Operational Monitoring and Recovery Control

Roadmap references describe related responsibilities, but the sources do not establish whether these are top-level modules, subordinate modules, cross-cutting capabilities, functions or part of another module. No parent/child relationship or additional deployable-service count may be inferred.

## 4. Descriptor completeness under SYS-173

SYS-173 requires each in-scope logical module to document:
1. responsibilities;
2. owned data;
3. public interfaces;
4. dependencies;
5. failure behavior.

The 18-row descriptor matrix currently records:
- responsibility: partial; Roadmap §7 generally provides one-sentence descriptions;
- owned data: conceptual aggregates exist, but module-to-aggregate mapping is not established;
- public interfaces: partial specialized adapter/extension/function interfaces only; generic module contracts not established;
- dependencies: work-item/function dependencies exist, but complete module dependency graph is not established;
- failure behavior: function/extension rules exist, but per-module failure behavior is not established.

Across the 18 rows, stable module IDs are NOT ASSIGNED, accountable owners NOT IDENTIFIED, descriptor completeness INCOMPLETE_DRAFT and parent/child mapping NOT ESTABLISHED.

## 5. Independent-source assessment

The inspected source set does not provide an independent authoritative module population:
- the Contract and Roadmap are both DRAFT source inputs;
- the 13-to-18 crosswalk is derived from those two documents;
- the module inventory and descriptor matrices are derived research artifacts;
- the Conceptual Data Model describes aggregates/entities, not module boundaries;
- the Identity Standard has no module-ID namespace;
- Extension and Work-Package models describe specialized object/responsibility families, not an accepted core-module list;
- repository root has README, ROADMAP, reports, research, specifications and tools; tools/validation contains validation scripts, not a product source/build module inventory;
- README explicitly says the runtime engine, real-source connectors, production persistence, build and deployment are not implemented.

Therefore the complete module population and denominator remain UNKNOWN. The 18 rows must not be treated as a complete accepted list.

## 6. Bounded Owner alternatives

No option is selected. These alternatives are decision aids under existing ORQ-012.

- **A. Approve 13 initial logical modules for a bounded first-slice scope**, explicitly keeping items 14–18 outside the accepted module denominator until separately classified.
- **B. Approve a revised population/hierarchy including some or all items 14–18**, but only with explicit classification evidence, responsibility boundaries and parent/child or cross-cutting rationale.
- **C. Defer population and hierarchy approval**, preserve 13 matched candidates and 5 unclassified responsibilities as research-only, and make no complete-denominator claim.
- **D. Approve a bounded population subset for PH-00 research only**, with explicit inclusions/exclusions and no claim that it is the final platform module architecture.

**Non-decision recommendation:** C is the only conclusion fully supported without additional Owner evidence. A or B may be selected by the Owner after reviewing the scope and classification evidence. No module IDs, owners or hierarchy should be assigned before that decision.

## 7. Required Owner response

A future decision under ORQ-012 should identify:
- the accepted in-scope logical-module population and explicit exclusions;
- treatment of items 14–18;
- parent/child or cross-cutting classification, if any;
- stable identity namespace and allocation authority;
- accountable owner per approved module;
- evidence required to complete all five SYS-173 descriptors;
- whether the population is bounded to PH-00/first slice or intended as the full platform denominator.

The decision must be recorded through the existing Owner governance process. This note does not create an ODR entry.

## 8. Status

- ORQ-012: NO DECISION; CANDIDATE ONLY.
- SYS-173 Owner decision: NO SCOPED OWNER DECISION; PENDING.
- Module population: NOT ESTABLISHED.
- 13 initial candidates: source-matched; NOT OWNER-APPROVED.
- 5 additional responsibilities: UNCLASSIFIED.
- Stable module IDs: NOT ASSIGNED.
- Accountable module owners: NOT IDENTIFIED.
- Five-descriptor completeness: INCOMPLETE_DRAFT.
- F-B007-ARC-001: OPEN.
- F-B007-ARC-002: OPEN.
- No module hierarchy, parent/child edges, ODR or normative change created.

**End of ORQ-012 Decision Support Note.**
