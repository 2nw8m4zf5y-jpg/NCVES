# NCVES Universal Conceptual Data Model

**Document ID:** NCVES-ARCH-DM-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Inputs:** NCVES System Contract Rev0.3.0; Universal Roadmap Rev1.2.0  
**Prepared:** 2026-12-24

## 1. Purpose and constraints

Define a domain-neutral logical model before selecting a database or runtime. This is a conceptual model, not a physical schema. It starts the new NCVES product at PH-02 and does not import the historical NAGAPLAS Level 4 register as product data.

Core constraints:
- one active subject per standard research session;
- source statements, interpretations, derived requirements and decisions are different records;
- immutable source revisions and append-only material history;
- stable IDs independent of mutable titles/status;
- evidence and uncertainty are first-class;
- projections and dashboards are derived, not authoritative;
- domain-specific semantics belong in versioned method packs;
- no technology or storage engine is frozen by this document.

## 2. Core aggregates

| Aggregate | Entity | Responsibility / owned truth |
|---|---|---|
| Project | ResearchProject | Long-lived container, owner, purpose, lifecycle |
| Session | ResearchSession | One subject, scope, exclusions, source pins, methods, actors and session state |
| Source | SourceArtifact | Source identity, authority class, custodian, locator and acquisition channel |
| Source | SourceRevision | Immutable revision identity, raw digest, byte length, media type and retrieval metadata |
| Source | SourceLocation | Addressable page/section/paragraph/table/cell/region locator |
| Itemization | SourceItem | Verbatim source unit and source location |
| Research | ResearchItem | NCVES analysis identity and separate research-state dimensions |
| Analysis | Requirement | Derived or referenced obligation/constraint with source links and acceptance attributes |
| Analysis | Question | Finite uncertainty requiring evidence or authorized decision |
| Analysis | Assumption / Hypothesis | Explicit unverified premise or testable proposition |
| Analysis | Finding | Scoped conclusion with epistemic class and evidence relations |
| Governance | Decision | Authorized choice, rationale, authority, scope and history |
| Planning | Roadmap / Phase / WorkItem | Finite planned work, dependencies and exit criteria |
| Planning | WorkPackageActivation | Bounded activated package with capacity and run limits |
| Evaluation | Scenario | Reproducible case/procedure and expected conditions |
| Evaluation | EvaluationMethod | Versioned method and scoring/decision rule |
| Evaluation | Oracle | Expected-result authority and independence profile |
| Evaluation | OracleBinding | Claim/scenario binding to an exact Oracle revision |
| Evidence | EvidenceRecord / EvidenceBundle | Raw observations, provenance, digest, relations, custody and limitations |
| Review | Review | Reviewer identity, scope, findings and independence disclosure |
| Quality | Defect / ChangeEvent | Corrective action and impact/invalidation history |
| Platform | Actor / Role | Identity, role grant, scope and authorization history |
| Platform | Capability / Function / Invocation | User-visible capability vs executable function vs concrete invocation |
| Extension | Extension / MethodPack | Versioned specialist logic, permissions and conformance |
| Reporting | Report | Immutable snapshot manifest and derived presentation |

## 3. Required relations

Relations are typed records, not unstructured strings:
- CONTAINS / PART_OF
- DERIVED_FROM / LOCATED_IN / REVISION_OF
- PARENT_OF / CHILD_OF
- REFERENCES / RELATED_TO
- SUPPORTS / REFUTES / QUALIFIES / CONTEXT_ONLY / NEUTRAL
- DEPENDS_ON / BLOCKS
- CONFLICTS_WITH / DUPLICATES
- SPLIT_FROM / MERGED_FROM / SUPERSEDES
- IMPLEMENTS / VERIFIED_BY / VALIDATED_BY
- REVIEWED_BY / DECIDED_BY
- INVALIDATES / REVALIDATES

Each relation has a stable relation ID, type, source and target IDs, provenance, creation event, actor, scope and lifecycle state. Directionality and allowed endpoint types are validated by a versioned relation registry.

## 4. Separation invariants

1. SourceArtifact is not SourceRevision; a locator is not a content digest.
2. SourceItem preserves source wording/location; ResearchItem holds NCVES analysis state.
3. Requirement is not automatically normative merely because extracted from a source.
4. WorkItem is not a SourceItem or Requirement.
5. Finding is not Decision; a Decision requires an authorized actor.
6. Scenario is not an Oracle; an Oracle defines an expected-result authority/method.
7. EvidenceRecord is not commentary and does not prove a claim solely by existing.
8. Review is not Owner acceptance.
9. Capability is not executable Function; Function is not FunctionInvocation.
10. Report/dashboard is a projection over authoritative records, never an independent mutable truth source.

## 5. Session aggregate invariants

A ResearchSession pins:
- exactly one active subject;
- explicit scope and exclusions;
- exact source revision set;
- applicable method-pack and schema versions;
- configuration and policy revisions;
- actor/role context;
- start event and lifecycle events.

A cross-subject comparison is a separate session with its own sources, questions, criteria and evidence. Reusing a prior finding requires a typed citation and an applicability review. Scope changes are append-only events and trigger impact analysis.

## 6. Domain neutrality and extension boundary

The core supports generic document structures, identity, lifecycle, evidence, work planning, authorization and evaluation semantics. Legal clause taxonomies, software protocol semantics, scientific method catalogs and other specialist structures belong to versioned method packs. A method pack may add typed extension records but cannot bypass core identity, source pinning, status, evidence or authority controls.

## 7. Persistence and projection model

The logical source of truth is the authoritative record/event set. Dashboards, summaries and reports are deterministic or explicitly versioned projections. Every projection identifies its input watermark, schema version, calculation version and generation time. Rebuild/reconciliation behavior must be defined before a production store is selected.

## 8. Three-family model test

The same core model must represent:
1. a synthetic commercial agreement (clauses, parties, obligations, exceptions);
2. a synthetic software interface specification (operations, schemas, compatibility);
3. a synthetic operational policy (roles, permissions, lifecycle, exceptions).

A failure requiring a new domain-specific core field is a model defect unless the field is genuinely universal. The preferred correction is a typed extension or method-pack object.

## 9. Requirement and roadmap trace

Primary requirements: NCVES-SYS-026–034, 049–062, 063–071, 172–180, 181–185.  
Primary work items: PH-02-WI-001 through PH-02-WI-005.  
Related gates: NCVES-GATE-02 and NCVES-GATE-03.

**Explicit scope disposition for SYS-186/187:** These requirements are not primary requirements of the generic conceptual data model. SYS-186's default-deny treatment for untrusted extensions and SYS-187's method-pack competence/applicability limits are addressed by the Capability, Function Registry and Extension Model (§5). This model represents generic extension and method-pack records/relations where applicable; it does not claim ownership of extension trust policy or competence review. This is a draft scope boundary, not an Owner-approved traceability mapping.

## 10. Acceptance criteria

- Entity responsibilities and authoritative ownership are explicit.
- All required entities and relation types are represented.
- Separation invariants are testable.
- Three synthetic subject families can be represented without subject-specific core fields.
- Session isolation and cross-subject reuse rules are explicit.
- No physical database or programming language is prematurely selected.
- Every unresolved design decision remains visible.

**Status:** DRAFT / NOT VERIFIED / OWNER REVIEW REQUIRED.