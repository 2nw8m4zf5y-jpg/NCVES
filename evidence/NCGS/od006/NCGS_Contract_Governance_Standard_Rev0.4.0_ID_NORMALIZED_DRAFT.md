# NAGAPLAS Contract Governance Standard (NCGS) [NCGS-000001]

<!-- NCGS-ID: NCGS-000002 -->
**Contract ID:** NAGAPLAS-CGF-001  
**Short name:** NCGS  
**Revision:** 0.4.0 (ID-normalization proposal)  
**Document class:** Contract Governance / Meta-Contract  
**Applies to:** All NAGAPLAS product, architecture, engineering, interface, data, security, verification, delivery and lifecycle contracts  
**Repository location:** `contracts/NCGS/`

<!-- NCGS-ID: NCGS-000003 -->
> **Normative-effect notice.** The current lifecycle and approval state of this contract MUST be determined exclusively from its validated metadata sidecar and append-only lifecycle-event records. This Markdown file MUST NOT carry a mutable current lifecycle or approval status. If the required external records are absent, invalid or unverifiable, approval and activation MUST NOT be inferred.

## 0. Document control [NCGS-000004]

### 0.1 Purpose of this document [NCGS-000005]

<!-- NCGS-ID: NCGS-000006 -->
NCGS establishes the governance system for all NAGAPLAS contracts. It defines how contracts are identified, classified, authored, sourced, related, reviewed, approved, changed, verified, superseded and archived.

<!-- NCGS-ID: NCGS-000007 -->
NCGS governs the **contract system**, not the detailed behavior of every product feature. It must not duplicate or silently replace the requirements of product, architecture, subsystem, function, geometry, interface, data, security or verification contracts.

### 0.2 Governing rule [NCGS-000008]

<!-- NCGS-ID: NCGS-000009 -->
Every normative NAGAPLAS requirement MUST have:
1. one stable requirement identifier; <!-- NCGS-ID: NCGS-000010 -->
2. one authoritative source or an explicitly recorded owner decision; <!-- NCGS-ID: NCGS-000011 -->
3. a defined scope and applicability; <!-- NCGS-ID: NCGS-000012 -->
4. an identified owning contract; <!-- NCGS-ID: NCGS-000013 -->
5. traceability to dependent requirements and, where verifiable, tests or other evidence; <!-- NCGS-ID: NCGS-000014 -->
6. a known lifecycle and approval state. <!-- NCGS-ID: NCGS-000015 -->

<!-- NCGS-ID: NCGS-000016 -->
A requirement without sufficient source, scope or acceptance meaning MUST be marked `UNDERSPECIFIED`, `UNKNOWN` or `CONFLICTED`. It MUST NOT be completed by guesswork.

### 0.3 Contract-system objective [NCGS-000017]

<!-- NCGS-ID: NCGS-000018 -->
The objective is a coherent, distributed set of small-enough, independently reviewable contracts that collectively define the product and its engineering obligations. Document count is not a quality metric. A contract is split when doing so creates a meaningful ownership, interface, lifecycle, risk, verification or change boundary.

## 1. Scope [NCGS-000019]

### 1.1 In scope [NCGS-000020]

<!-- NCGS-ID: NCGS-000021 -->
NCGS applies to:
- the NAGAPLAS product-level contract and the F001–F120 function registry; <!-- NCGS-ID: NCGS-000022 -->
- product and capability contracts; <!-- NCGS-ID: NCGS-000023 -->
- roadmap-stage and work-package contracts; <!-- NCGS-ID: NCGS-000024 -->
- architecture and architecture-decision records when they carry normative decisions; <!-- NCGS-ID: NCGS-000025 -->
- subsystem and component contracts; <!-- NCGS-ID: NCGS-000026 -->
- per-function contracts; <!-- NCGS-ID: NCGS-000027 -->
- geometry, topology, numerical and computational contracts; <!-- NCGS-ID: NCGS-000028 -->
- API, ABI, JNI, AI Copilot ↔ C++20 Core and other interface contracts; <!-- NCGS-ID: NCGS-000029 -->
- project-file, serialization, persistence, migration, recovery and interchange contracts; <!-- NCGS-ID: NCGS-000030 -->
- security, privacy, intellectual-property, licensing and provenance contracts; <!-- NCGS-ID: NCGS-000031 -->
- verification, test-oracle, quality, performance and reliability contracts; <!-- NCGS-ID: NCGS-000032 -->
- build, release, delivery and compatibility contracts; <!-- NCGS-ID: NCGS-000033 -->
- cross-cutting constraints that apply to multiple contract families. <!-- NCGS-ID: NCGS-000034 -->

<!-- NCGS-ID: NCGS-000035 -->
It applies to documents stored in the `Documents` repository and to normative contract artifacts stored in other authorized NAGAPLAS repositories. The authoritative location of each artifact MUST be recorded in the contract index.

### 1.2 Out of scope [NCGS-000036]

<!-- NCGS-ID: NCGS-000037 -->
NCGS does not:
- decide product features or priorities on behalf of the owner; <!-- NCGS-ID: NCGS-000038 -->
- replace the canonical roadmap or function registry; <!-- NCGS-ID: NCGS-000039 -->
- prescribe a particular implementation unless an approved technical contract does so; <!-- NCGS-ID: NCGS-000040 -->
- grant permission to modify protected branches, merge, release, deploy or change credentials; <!-- NCGS-ID: NCGS-000041 -->
- convert a proposal, draft, audit report, test plan or generated document into an approved contract; <!-- NCGS-ID: NCGS-000042 -->
- prove that implementation conforms merely because the documentation exists. <!-- NCGS-ID: NCGS-000043 -->

## 2. Normative language [NCGS-000044]

<!-- NCGS-ID: NCGS-000045 -->
The terms **MUST**, **MUST NOT**, **REQUIRED**, **SHALL**, **SHALL NOT**, **SHOULD**, **SHOULD NOT**, **MAY** and **OPTIONAL** are to be interpreted as requirement-strength keywords.

- MUST / MUST NOT: mandatory for conformance. <!-- NCGS-ID: NCGS-000046 -->
- SHOULD / SHOULD NOT: expected default; deviation requires a recorded rationale and impact assessment. <!-- NCGS-ID: NCGS-000047 -->
- MAY / OPTIONAL: permitted choice, not a requirement. <!-- NCGS-ID: NCGS-000048 -->

<!-- NCGS-ID: NCGS-000049 -->
A contract MUST identify whether a statement is normative, informative, an assumption, a hypothesis, an example or an unresolved issue. Informative text MUST NOT silently become a normative requirement.

## 3. Core governance principles [NCGS-000050]

### CG-01 — Distributed ownership [NCGS-000051]

<!-- NCGS-ID: NCGS-000052 -->
Each contract MUST have one bounded subject, one accountable owner role and explicit interfaces to neighboring contracts. Separate folders do not imply separate authority domains unless the contract index says so.

### CG-02 — Single authoritative requirement [NCGS-000053]

<!-- NCGS-ID: NCGS-000054 -->
A normative requirement MUST have one canonical home. Other documents MAY quote a short extract for context but MUST link to the owning requirement ID and revision. Duplicated normative copies are prohibited unless generated from a canonical source and identified as generated.

### CG-03 — No silent invention [NCGS-000055]

<!-- NCGS-ID: NCGS-000056 -->
Missing or ambiguous source material MUST remain visible as `UNKNOWN`, `UNDERSPECIFIED` or `CONFLICTED`. An author MUST NOT fabricate behavior, thresholds, dependencies, legal conclusions, test outcomes or owner approval to make a document appear complete.

### CG-04 — Explicit authority [NCGS-000057]

<!-- NCGS-ID: NCGS-000058 -->
A document's authority comes from its approved status, scope and recorded approval, not its filename, length, commit date, author confidence or presence in Git.

### CG-05 — Separation of decisions [NCGS-000059]

<!-- NCGS-ID: NCGS-000060 -->
The following are distinct decisions and MUST be recorded separately:
1. approval of contract text; <!-- NCGS-ID: NCGS-000061 -->
2. authorization to implement the contract; <!-- NCGS-ID: NCGS-000062 -->
3. verification that implementation conforms; <!-- NCGS-ID: NCGS-000063 -->
4. Integration and delivery are separate decisions and MUST be recorded independently: <!-- NCGS-ID: NCGS-000064 -->
   - Integration verification. <!-- NCGS-ID: NCGS-000751 -->
   - Delivery verification. <!-- NCGS-ID: NCGS-000752 -->
5. owner acceptance of the delivered result. <!-- NCGS-ID: NCGS-000065 -->

<!-- NCGS-ID: NCGS-000066 -->
None implies another.

### CG-06 — Evidence over assertion [NCGS-000067]

<!-- NCGS-ID: NCGS-000068 -->
`VERIFIED`, `PASS`, `CONFORMANT` and equivalent claims MUST be supported by retained evidence tied to exact source, implementation and test identities. A proposed test is not an executed test. A timeout is not a pass. An absent log is not evidence of success.

### CG-07 — Change impact is transitive [NCGS-000069]

<!-- NCGS-ID: NCGS-000070 -->
A change to an approved requirement MUST trigger impact analysis across all linked child contracts, interfaces, tests, evidence, implementation components, data formats and delivery artifacts. A local document edit MUST NOT be treated as isolated until the graph has been checked.

### CG-08 — Preserve history [NCGS-000071]

<!-- NCGS-ID: NCGS-000072 -->
Approved and superseded revisions, decisions, exceptions, review findings and evidence references MUST remain traceable. Corrections are new records or revisions; historical evidence MUST NOT be silently overwritten.

### CG-09 — Product integrity [NCGS-000073]

<!-- NCGS-ID: NCGS-000074 -->
Contracts MUST preserve accepted NAGAPLAS architectural boundaries and project-wide invariants. A lower-level contract MUST NOT establish a conflicting second source of truth for canonical project geometry or domain state. Any affirmative assignment of canonical authority MUST cite the exact owner-approved architecture contract ID, revision, requirement ID, approval-record ID and spec_hash. If that complete approval binding cannot be verified, the authority is UNKNOWN; no assignment to C++20 Core or another component may be inferred from a draft, working copy, PR, branch, implementation or unapproved candidate. The observed Documents repository contains proposed Product Contract Rev0.1.0, AI/C++20 Interop Protocol v1.2.0 and ADR-006 Rev3.1 candidate material; none establishes that approval binding.

### CG-10 — Proportionality [NCGS-000075]

<!-- NCGS-ID: NCGS-000076 -->
Create a separate contract only when at least one ownership, interface, risk, lifecycle, verification or change-cadence boundary is materially distinct and independently governable. The decision record MUST identify the proposed boundary, evidence that makes it material, why the existing contract cannot reasonably own it, expected benefits and maintenance costs, and impacts on parent/child links, approvals, tests, evidence and change control. Document length, heading count or cosmetic organization alone MUST NOT justify a split. A single differing factor may justify a split only when its practical effect on ownership, interface, risk, lifecycle, verification or change control is demonstrated. If the rationale cannot be reproduced from the record, retain the requirements together pending clarification.

## 4. Terms and definitions [NCGS-000077]

| Term | Definition  <!-- NCGS-ID: NCGS-000078 --> |
|---|---|
| Contract | A controlled normative artifact defining obligations, boundaries, interfaces, constraints and acceptance conditions for a declared scope.  <!-- NCGS-ID: NCGS-000079 --> |
| Meta-contract | A contract governing the lifecycle and relationships of other contracts. NCGS is the NAGAPLAS meta-contract.  <!-- NCGS-ID: NCGS-000080 --> |
| Contract family | A classification grouping contracts by subject, such as product, interface or verification.  <!-- NCGS-ID: NCGS-000081 --> |
| Parent contract | A contract that establishes requirements or boundaries refined by one or more child contracts.  <!-- NCGS-ID: NCGS-000082 --> |
| Child contract | A contract that refines an explicitly identified parent requirement without silently changing it.  <!-- NCGS-ID: NCGS-000083 --> |
| Cross-cutting contract | A contract whose requirements apply across multiple domains or levels, such as security or numerical policy.  <!-- NCGS-ID: NCGS-000084 --> |
| Requirement | A uniquely identified, testable or otherwise assessable obligation.  <!-- NCGS-ID: NCGS-000085 --> |
| Source artifact | The original file, decision, standard, registry or other evidence from which a requirement is derived.  <!-- NCGS-ID: NCGS-000086 --> |
| Baseline | A specifically identified revision set used as the controlled reference for work or review.  <!-- NCGS-ID: NCGS-000087 --> |
| Evidence | A retained artifact that supports a claim, such as a test log, proof, schema validation report or review record.  <!-- NCGS-ID: NCGS-000088 --> |
| Deviation | An approved, bounded alternative means of implementation or verification that preserves every applicable MUST requirement and acceptance criterion. A deviation MUST NOT authorize an unmet requirement outcome or silently relax a mandatory constraint.  <!-- NCGS-ID: NCGS-000089 --> |
| Waiver | An explicit, owner-authorized, scoped and time-bounded decision to permit temporary non-satisfaction of a specific requirement or acceptance criterion, only where that requirement is legally and contractually waivable.  <!-- NCGS-ID: NCGS-000090 --> |
| Conflict | Two or more applicable requirements or decisions that cannot all be satisfied as written.  <!-- NCGS-ID: NCGS-000091 --> |
| Implementation authorization | An explicit permission to implement a specified approved contract scope.  <!-- NCGS-ID: NCGS-000092 --> |

## 5. Contract-system architecture [NCGS-000093]

### 5.1 Two independent dimensions [NCGS-000094]

<!-- NCGS-ID: NCGS-000095 -->
The contract index MUST classify each contract along two independent axes: subject-family applicability and refinement-level applicability. The subject-family axis MUST identify exactly one primary family and a non-empty set of applicable families; the refinement-level axis MUST identify a non-empty set of applicable levels. The cross-cutting flag is derived from these sets and is not a third family.

<!-- NCGS-ID: NCGS-000096 -->
**A. Subject family**
- `GOVERNANCE` <!-- NCGS-ID: NCGS-000097 -->
- `PRODUCT` <!-- NCGS-ID: NCGS-000098 -->
- `ROADMAP_STAGE` <!-- NCGS-ID: NCGS-000099 -->
- `ARCHITECTURE` <!-- NCGS-ID: NCGS-000100 -->
- `SUBSYSTEM` <!-- NCGS-ID: NCGS-000101 -->
- `FUNCTION` <!-- NCGS-ID: NCGS-000102 -->
- `GEOMETRY_NUMERICAL` <!-- NCGS-ID: NCGS-000103 -->
- `INTERFACE_PROTOCOL` <!-- NCGS-ID: NCGS-000104 -->
- `DATA_PERSISTENCE` <!-- NCGS-ID: NCGS-000105 -->
- `SECURITY_PRIVACY_IP` <!-- NCGS-ID: NCGS-000106 -->
- `VERIFICATION_QUALITY` <!-- NCGS-ID: NCGS-000107 -->
- `PERFORMANCE_RELIABILITY` <!-- NCGS-ID: NCGS-000108 -->
- `BUILD_RELEASE_DELIVERY` <!-- NCGS-ID: NCGS-000109 -->
CROSS_CUTTING is NOT a subject-family value. It is a derived applicability flag and MUST be true if the contract applies to more than one subject family or more than one refinement level; otherwise it MUST be false. `primary_subject_family` MUST contain exactly one allowed family. `applicable_subject_families` MUST contain one or more unique allowed families and MUST include the primary family. `refinement_levels` MUST contain one or more unique values from L0 through L5. Arrays MUST use canonical enum order; duplicates, empty arrays, ranges encoded as free text, and `CROSS_CUTTING` in either family array are invalid. <!-- NCGS-ID: NCGS-000110 -->

<!-- NCGS-ID: NCGS-000111 -->
**B. Refinement level**
- `L0_GOVERNANCE`: rules for the contract system; <!-- NCGS-ID: NCGS-000112 -->
- `L1_PRODUCT`: product outcomes and global product requirements; <!-- NCGS-ID: NCGS-000113 -->
- `L2_ARCHITECTURE_OR_STAGE`: architecture boundaries or stage exit conditions; <!-- NCGS-ID: NCGS-000114 -->
- `L3_SUBSYSTEM_OR_INTERFACE`: subsystem responsibilities and interoperation; <!-- NCGS-ID: NCGS-000115 -->
- `L4_FUNCTION_OR_COMPONENT`: detailed behavior of a feature or component; <!-- NCGS-ID: NCGS-000116 -->
- `L5_VERIFICATION`: executable or assessable conformance obligations. <!-- NCGS-ID: NCGS-000117 -->

<!-- NCGS-ID: NCGS-000118 -->
These dimensions MUST NOT be confused. For example, SEC-001 has primary family `SECURITY_PRIVACY_IP`, applies to the security, product, architecture, interface, data-persistence and delivery families at levels L1–L4, and therefore has `cross_cutting=true`. A geometry contract limited to one family and L3 has `cross_cutting=false`. A cross-cutting flag MUST be derivable from the two applicability sets and MUST NOT replace either set.

### 5.2 Recommended hierarchy [NCGS-000119]

<!-- NCGS-ID: NCGS-000120 -->
The default relationship is:

1. **NCGS / L0:** governs contract identity, authority, lifecycle and traceability. <!-- NCGS-ID: NCGS-000121 -->
2. **Product contract / L1:** defines product outcomes, product-wide invariants and capability boundaries. <!-- NCGS-ID: NCGS-000122 -->
3. **Architecture and stage contracts / L2:** define system decomposition, architecture constraints and stage entry/exit conditions. <!-- NCGS-ID: NCGS-000123 -->
4. **Subsystem and interface contracts / L3:** define ownership, APIs, data exchange and subsystem obligations. <!-- NCGS-ID: NCGS-000124 -->
5. **Function and component contracts / L4:** define detailed behavior, inputs, outputs, state transitions and failure semantics. <!-- NCGS-ID: NCGS-000125 -->
6. **Verification contracts / L5:** define the evidence required to demonstrate conformance. <!-- NCGS-ID: NCGS-000126 -->

<!-- NCGS-ID: NCGS-000127 -->
This is a relationship model, not an automatic priority ladder. Cross-cutting contracts can constrain several levels simultaneously. A child contract cannot overrule its parent merely because it is more detailed.

### 5.3 Existing contract families [NCGS-000128]

<!-- NCGS-ID: NCGS-000129 -->
The following are known contract areas and MUST be registered with their actual revision and status:
- `NAGAPLAS-PRODUCT-120`: F001–F120 product requirements baseline. <!-- NCGS-ID: NCGS-000130 -->
- `NAGAPLAS-AI-INTEROP-001`: AI Copilot & C++20 Core Interop Protocol, source version 1.2.0 with review wrapper. <!-- NCGS-ID: NCGS-000131 -->
- `NAGAPLAS-SEC-001`: Security & IP Protection / SHIELD. <!-- NCGS-ID: NCGS-000132 -->
- `ADR-006`: architecture decision contract and its controlled revision history. <!-- NCGS-ID: NCGS-000133 -->

<!-- NCGS-ID: NCGS-000134 -->
Their current approval state MUST be read from the live artifact and approval record. NCGS does not retroactively approve, reject, rewrite or supersede them.

## 6. Contract relationships and dependency semantics [NCGS-000135]

<!-- NCGS-ID: NCGS-000136 -->
Every inter-contract relationship MUST use one of the following typed relations:

| Relation | Meaning | Required control  <!-- NCGS-ID: NCGS-000137 --> |
|---|---|---|
| `GOVERNS` | Governance standard applies to a contract | Scope and applicable clauses  <!-- NCGS-ID: NCGS-000138 --> |
| `DERIVES_FROM` | Requirement is derived from a source or parent requirement | Source ID, exact revision and rationale  <!-- NCGS-ID: NCGS-000139 --> |
| `REFINES` | Child adds detail without changing parent meaning | Parent requirement IDs and refinement proof  <!-- NCGS-ID: NCGS-000140 --> |
| `CONSTRAINS` | One contract imposes a boundary on another | Exact constrained scope and resolution rule  <!-- NCGS-ID: NCGS-000141 --> |
| `IMPLEMENTS` | Implementation artifact claims to realize a contract | Commit/build identity and traceability  <!-- NCGS-ID: NCGS-000142 --> |
| `VERIFIES` | Test or proof checks a requirement | Test ID, oracle, inputs and evidence  <!-- NCGS-ID: NCGS-000143 --> |
| `INTERFACES_WITH` | Two contracts define connected sides of an interface | Both owners, schema/version and compatibility  <!-- NCGS-ID: NCGS-000144 --> |
| `SUPERSEDES` | A new approved revision replaces an older one | Explicit replacement scope and migration  <!-- NCGS-ID: NCGS-000145 --> |
| `CONFLICTS_WITH` | Requirements cannot currently be reconciled | Conflict record and affected scope  <!-- NCGS-ID: NCGS-000146 --> |
| `INFORMS` | Non-normative source provides context | Must not be treated as authority  <!-- NCGS-ID: NCGS-000147 --> |

<!-- NCGS-ID: NCGS-000148 -->
The generic word `Depends On` MUST NOT be used as the sole normative relationship type. Where dependencies affect implementation order, they MUST be classified as:
- `HARD_PREREQUISITE` <!-- NCGS-ID: NCGS-000149 -->
- `API_OR_DATA_CONTRACT` <!-- NCGS-ID: NCGS-000150 -->
- `RUNTIME_DEPENDENCY` <!-- NCGS-ID: NCGS-000151 -->
- `INTEGRATION_DEPENDENCY` <!-- NCGS-ID: NCGS-000152 -->
- `VERIFICATION_DEPENDENCY` <!-- NCGS-ID: NCGS-000153 -->
- `OPTIONAL_RELATIONSHIP` <!-- NCGS-ID: NCGS-000154 -->

<!-- NCGS-ID: NCGS-000155 -->
A dependency edge MUST identify source, target, type, rationale, owner, version and exit condition. Cycles MUST be detected and recorded. A cycle is not automatically a defect, but it MUST NOT be hidden by arbitrary topological sorting. The responsible owners MUST provide either a valid staged/bootstrap strategy or a justified declaration that the relation is not a strict prerequisite.

## 7. Authority, precedence and conflict resolution [NCGS-000156]

### 7.1 Authority is scoped, not merely hierarchical [NCGS-000157]

<!-- NCGS-ID: NCGS-000158 -->
No universal document ordering can resolve every conflict. Authority MUST be evaluated by:
1. explicit owner decisions and approvals that apply to the exact subject and scope; <!-- NCGS-ID: NCGS-000159 -->
2. the canonical registry for stable identities and names; <!-- NCGS-ID: NCGS-000160 -->
3. the approved contract that owns the specific requirement; <!-- NCGS-ID: NCGS-000161 -->
4. approved parent contracts for requirements that the child is refining; <!-- NCGS-ID: NCGS-000162 -->
5. approved architecture and interface contracts for their declared boundaries; <!-- NCGS-ID: NCGS-000163 -->
6. roadmap artifacts for sequencing and work selection, not for silently redefining product behavior; <!-- NCGS-ID: NCGS-000164 -->
7. implementation, tests and audit reports as evidence of actual state, not as automatic sources of normative requirements; <!-- NCGS-ID: NCGS-000165 -->
8. external standards and law within their actual applicability, with legal interpretation reserved for qualified review where required. <!-- NCGS-ID: NCGS-000166 -->

<!-- NCGS-ID: NCGS-000167 -->
NCGS controls the process and document system. It does not outrank a product contract on product semantics merely because it is the meta-contract.

### 7.2 Conflict procedure [NCGS-000168]

<!-- NCGS-ID: NCGS-000169 -->
When a conflict is detected:
1. assign a unique `CONFLICT-ID`; <!-- NCGS-ID: NCGS-000170 -->
2. quote the exact conflicting requirement IDs and revisions; <!-- NCGS-ID: NCGS-000171 -->
3. record the affected product, subsystem, interfaces, tests and implementation; <!-- NCGS-ID: NCGS-000172 -->
4. classify severity: `BLOCKING`, `MAJOR`, `MINOR` or `INFORMATIONAL`; <!-- NCGS-ID: NCGS-000173 -->
5. identify the decision owner and required evidence; <!-- NCGS-ID: NCGS-000174 -->
6. mark the affected requirements `CONFLICTED`; <!-- NCGS-ID: NCGS-000175 -->
7. block implementation or release of the affected scope when the conflict can change correctness, safety, security, data integrity, compatibility or acceptance; <!-- NCGS-ID: NCGS-000176 -->
8. record the explicit resolution, rationale, approver, date and affected revisions; <!-- NCGS-ID: NCGS-000177 -->
9. update all impacted contracts and traceability links. <!-- NCGS-ID: NCGS-000178 -->

<!-- NCGS-ID: NCGS-000179 -->
A lower-level contract MUST NOT resolve a parent conflict by unilateral reinterpretation. An auditor or assistant MAY recommend a resolution but MUST NOT impersonate the owner or mark the conflict owner-resolved.

### 7.3 No silent precedence by recency or specificity [NCGS-000180]

<!-- NCGS-ID: NCGS-000181 -->
A newer timestamp, later commit, narrower scope, longer explanation or more detailed algorithm does not automatically override an approved requirement. Supersession requires an explicit approved change record.

## 8. Contract lifecycle and state model [NCGS-000182]

### 8.1 Contract document states [NCGS-000183]

<!-- NCGS-ID: NCGS-000184 -->
Each contract MUST have exactly one current lifecycle state:

| State | Meaning  <!-- NCGS-ID: NCGS-000185 --> |
|---|---|
| `DRAFT` | Work in progress; incomplete and not authoritative.  <!-- NCGS-ID: NCGS-000186 --> |
| `PROPOSED` | Complete enough for formal review; not approved.  <!-- NCGS-ID: NCGS-000187 --> |
| `IN_REVIEW` | Review is active; comments and findings are being resolved.  <!-- NCGS-ID: NCGS-000188 --> |
| `APPROVED` | Owner has explicitly approved this exact revision.  <!-- NCGS-ID: NCGS-000189 --> |
| `ACTIVE` | Approved revision is the current normative baseline for its scope.  <!-- NCGS-ID: NCGS-000190 --> |
| `SUPERSEDED` | Replaced by a specified later approved revision; retained for history.  <!-- NCGS-ID: NCGS-000191 --> |
| `WITHDRAWN` | Withdrawn by an authorized owner; reason and impact recorded.  <!-- NCGS-ID: NCGS-000192 --> |
| `REJECTED` | Owner rejected this proposal; retained with rationale.  <!-- NCGS-ID: NCGS-000193 --> |

<!-- NCGS-ID: NCGS-000194 -->
A draft or proposal MUST NOT be cited as an approved normative baseline. `APPROVED` and `ACTIVE` MUST be supported by a recorded owner decision tied to the exact revision or content hash.

### 8.2 Separate execution and evidence states [NCGS-000195]

<!-- NCGS-ID: NCGS-000196 -->
Contract lifecycle MUST NOT be used to represent implementation progress. Track these dimensions separately:

- Implementation: `NOT_ASSESSED`, `NOT_AUTHORIZED`, `NOT_STARTED`, `IN_PROGRESS`, `IMPLEMENTED`, `BLOCKED`, `NOT_APPLICABLE`. <!-- NCGS-ID: NCGS-000197 -->
- Verification: `NOT_ASSESSED`, `NOT_PLANNED`, `PLANNED`, `NOT_EXECUTED`, `IN_PROGRESS`, `PASS`, `FAIL`, `INCONCLUSIVE`, `BLOCKED`, `NOT_APPLICABLE`. <!-- NCGS-ID: NCGS-000198 -->
- Integration: `NOT_ASSESSED`, `NOT_INTEGRATED`, `IN_PROGRESS`, `INTEGRATED`, `BLOCKED`. <!-- NCGS-ID: NCGS-000199 -->
- Delivery: `NOT_ASSESSED`, `NOT_DELIVERED`, `IN_PROGRESS`, `DELIVERED`, `REJECTED`, `BLOCKED`, `NOT_APPLICABLE`. <!-- NCGS-ID: NCGS-000200 -->
- Owner acceptance: `PENDING`, `ACCEPTED`, `REJECTED`, `NOT_APPLICABLE`. <!-- NCGS-ID: NCGS-000201 -->

<!-- NCGS-ID: NCGS-000202 -->
These states are not interchangeable. In particular:
- contract approval does not authorize implementation; <!-- NCGS-ID: NCGS-000203 -->
- implementation does not prove verification; <!-- NCGS-ID: NCGS-000204 -->
- verification does not prove integration; <!-- NCGS-ID: NCGS-000205 -->
- delivery does not prove acceptance; <!-- NCGS-ID: NCGS-000206 -->
- silence does not mean approval or acceptance. <!-- NCGS-ID: NCGS-000207 -->

### 8.3 Mandatory lifecycle gates [NCGS-000208]

<!-- NCGS-ID: NCGS-000209 -->
The standard lifecycle is:

<!-- NCGS-ID: NCGS-000210 -->
`DRAFT → PROPOSED → IN_REVIEW → APPROVED → ACTIVE → SUPERSEDED/WITHDRAWN`

<!-- NCGS-ID: NCGS-000211 -->
A transition MAY be rejected or returned to an earlier working state, but prior review and approval events MUST remain in history. The approval record MUST identify the exact revision, approving owner, decision timestamp and scope.

## 9. Required contract structure [NCGS-000212]

<!-- NCGS-ID: NCGS-000213 -->
Every contract MUST contain, or explicitly mark as not applicable with rationale, the following sections:

1. Document control: stable ID, title, revision, status, owner, reviewers, dates and canonical location. <!-- NCGS-ID: NCGS-000214 -->
2. Purpose and scope: included and excluded behavior, affected systems and users. <!-- NCGS-ID: NCGS-000215 -->
3. Normative language and definitions. <!-- NCGS-ID: NCGS-000216 -->
4. Authority and source provenance: exact source file, version, commit/blob/hash or stable external citation. <!-- NCGS-ID: NCGS-000217 -->
5. Assumptions and preconditions. <!-- NCGS-ID: NCGS-000218 -->
6. Requirements: unique IDs, normative strength, rationale, applicability and acceptance condition. <!-- NCGS-ID: NCGS-000219 -->
7. Interfaces and ownership: inputs, outputs, data types, units, coordinate frames, state ownership and side effects. <!-- NCGS-ID: NCGS-000220 -->
8. Invariants and postconditions. <!-- NCGS-ID: NCGS-000221 -->
9. Failure semantics: errors, rejection behavior, rollback, recovery and observability. <!-- NCGS-ID: NCGS-000222 -->
10. Dependencies and typed relationships. <!-- NCGS-ID: NCGS-000223 -->
11. Security, privacy, IP and licensing implications. <!-- NCGS-ID: NCGS-000224 -->
12. Compatibility, migration and versioning. <!-- NCGS-ID: NCGS-000225 -->
13. Verification strategy: test cases, proofs, independent oracles, fixtures and evidence expectations. <!-- NCGS-ID: NCGS-000226 -->
14. Acceptance criteria and exit gates. <!-- NCGS-ID: NCGS-000227 -->
15. Open issues, conflicts, deviations and risks. <!-- NCGS-ID: NCGS-000228 -->
16. Change history and approval record. <!-- NCGS-ID: NCGS-000229 -->

<!-- NCGS-ID: NCGS-000230 -->
A contract MUST NOT claim completeness while required sections remain unaddressed. It MAY be proposed with explicit gaps if those gaps are visible and do not make the review misleading.

## 10. Requirement quality and identifiers [NCGS-000231]

### 10.1 Stable identifiers [NCGS-000232]

<!-- NCGS-ID: NCGS-000233 -->
Each requirement MUST receive a stable ID that does not change when its wording is edited. Recommended pattern:

<!-- NCGS-ID: NCGS-000234 -->
`<CONTRACT-ID>-<SECTION>-<NNN>`

<!-- NCGS-ID: NCGS-000235 -->
Examples:
- `NAGAPLAS-CGF-001-LIF-001` <!-- NCGS-ID: NCGS-000236 -->
- `NAGAPLAS-PRODUCT-120-F022-REQ-003` <!-- NCGS-ID: NCGS-000237 -->
- `NAGAPLAS-AI-INTEROP-001-WRITE-REQ-004` <!-- NCGS-ID: NCGS-000238 -->

<!-- NCGS-ID: NCGS-000239 -->
Deleted or withdrawn IDs MUST NOT be reused. A replacement requirement MUST link to the superseded ID.

### 10.2 Requirement quality [NCGS-000240]

<!-- NCGS-ID: NCGS-000241 -->
A requirement SHOULD be:
- atomic and unambiguous; <!-- NCGS-ID: NCGS-000242 -->
- necessary and scoped; <!-- NCGS-ID: NCGS-000243 -->
- feasible and internally consistent; <!-- NCGS-ID: NCGS-000244 -->
- verifiable by a named method; <!-- NCGS-ID: NCGS-000245 -->
- measurable where numeric behavior is involved; <!-- NCGS-ID: NCGS-000246 -->
- explicit about input domain, units, coordinate system, precision and edge cases where relevant; <!-- NCGS-ID: NCGS-000247 -->
- explicit about failure behavior and state mutation; <!-- NCGS-ID: NCGS-000248 -->
- traceable to a source or owner decision. <!-- NCGS-ID: NCGS-000249 -->

<!-- NCGS-ID: NCGS-000250 -->
Avoid subjective words such as “fast”, “robust”, “secure”, “intuitive” or “precise” unless the contract defines how they are assessed.

### 10.3 Requirement status [NCGS-000251]

<!-- NCGS-ID: NCGS-000252 -->
Use one status per requirement:
- `PROPOSED` <!-- NCGS-ID: NCGS-000253 -->
- `APPROVED` <!-- NCGS-ID: NCGS-000254 -->
- `UNDERSPECIFIED` <!-- NCGS-ID: NCGS-000255 -->
- `UNKNOWN` <!-- NCGS-ID: NCGS-000256 -->
- `CONFLICTED` <!-- NCGS-ID: NCGS-000257 -->
- `DEPRECATED` <!-- NCGS-ID: NCGS-000258 -->
- `WITHDRAWN` <!-- NCGS-ID: NCGS-000259 -->

<!-- NCGS-ID: NCGS-000260 -->
A requirement can be approved while its implementation remains unverified. Requirement status and implementation status MUST be separate fields.

## 11. Traceability and contract index [NCGS-000261]

### 11.1 Required traceability chain [NCGS-000262]

<!-- NCGS-ID: NCGS-000263 -->
For every in-scope normative requirement, maintain the applicable chain:

<!-- NCGS-ID: NCGS-000264 -->
`SOURCE / OWNER DECISION → REQUIREMENT → CONTRACT → IMPLEMENTATION → TEST / PROOF → EVIDENCE → INTEGRATION → DELIVERY → OWNER ACCEPTANCE`

<!-- NCGS-ID: NCGS-000265 -->
Not every requirement requires executable code. For legal, governance or architectural requirements, the verification method MAY be review, inspection, formal analysis or other suitable evidence. The method and rationale MUST be explicit.

### 11.2 Contract index [NCGS-000266]

<!-- NCGS-ID: NCGS-000267 -->
The repository MUST maintain a contract index with, at minimum:
- contract ID and title; <!-- NCGS-ID: NCGS-000268 -->
- exactly one `primary_subject_family`; <!-- NCGS-ID: NCGS-000269 -->
- a non-empty, unique, canonically ordered `applicable_subject_families` array that includes the primary family; <!-- NCGS-ID: NCGS-000755 -->
- a non-empty, unique, canonically ordered `refinement_levels` array containing L0–L5 values; <!-- NCGS-ID: NCGS-000756 -->
- a derived boolean `cross_cutting`, true exactly when either applicability array contains more than one value; <!-- NCGS-ID: NCGS-000757 -->
- current revision and lifecycle state; <!-- NCGS-ID: NCGS-000270 -->
- owner and approver; <!-- NCGS-ID: NCGS-000271 -->
- canonical repository/path and exact revision identity; <!-- NCGS-ID: NCGS-000272 -->
- parent and child contract links; <!-- NCGS-ID: NCGS-000273 -->
- typed inter-contract relationships; <!-- NCGS-ID: NCGS-000274 -->
- implementation authorization state; <!-- NCGS-ID: NCGS-000275 -->
- verification, integration, delivery and acceptance states; <!-- NCGS-ID: NCGS-000276 -->
- open conflicts, deviations and unresolved blockers. <!-- NCGS-ID: NCGS-000277 -->

<!-- NCGS-ID: NCGS-000278 -->
The index is a navigation and status artifact. It MUST NOT duplicate full normative text. Where generated from metadata, its source and generation method MUST be declared.

### 11.3 Bidirectional traceability [NCGS-000279]

<!-- NCGS-ID: NCGS-000280 -->
A parent contract MUST identify its child contracts and their coverage. Each child MUST identify the parent requirements it refines. A test MUST identify the requirement it verifies, and each verifiable requirement MUST identify its planned or executed verification method.

<!-- NCGS-ID: NCGS-000281 -->
Unmapped requirements and orphan tests MUST be reported. A missing link MUST NOT be filled by guessing.

## 12. Verification, evidence and independent review [NCGS-000282]

### 12.1 Evidence requirements [NCGS-000283]

<!-- NCGS-ID: NCGS-000284 -->
Evidence MUST be:
- tied to exact contract revision and, where relevant, source commit/build SHA; <!-- NCGS-ID: NCGS-000285 -->
- reproducible or independently inspectable; <!-- NCGS-ID: NCGS-000286 -->
- retained at a stable location; <!-- NCGS-ID: NCGS-000287 -->
- explicit about tool/version, inputs, environment and result; <!-- NCGS-ID: NCGS-000288 -->
- distinguishable from a plan, claim, screenshot or summary. <!-- NCGS-ID: NCGS-000289 -->

<!-- NCGS-ID: NCGS-000290 -->
For executable tests, retain command, exit code, stdout, stderr, test identity, source SHA and environment. For mathematical claims, retain definitions, assumptions, domain, proof or counterexample analysis, and independent oracle results where appropriate.

### 12.2 Evidence states [NCGS-000291]

<!-- NCGS-ID: NCGS-000292 -->
Use the verification vocabulary in §8.2; the field-specific meanings are:
- `NOT_ASSESSED`: applicability or assessment is not established; <!-- NCGS-ID: NCGS-000293 -->
- `NOT_PLANNED`: no method or plan exists; <!-- NCGS-ID: NCGS-000294 -->
- `PLANNED`: method is defined but execution has not started; <!-- NCGS-ID: NCGS-000295 -->
- `NOT_EXECUTED`: a defined verification has not been run; <!-- NCGS-ID: NCGS-000296 -->
- `IN_PROGRESS`: verification execution is underway; <!-- NCGS-ID: NCGS-000297 -->
- `PASS`: acceptance condition passed with complete evidence; <!-- NCGS-ID: NCGS-000298 -->
- `FAIL`: acceptance condition failed. <!-- NCGS-ID: NCGS-000299 -->

<!-- NCGS-ID: NCGS-000300 -->
`INCONCLUSIVE` means the run did not establish pass or fail; `BLOCKED` means a required source, permission, tool or environment is unavailable; `NOT_APPLICABLE` requires an explicit scope rationale. Timeout, crash, missing output, partial run or unavailable oracle MUST NOT be reported as `PASS`.

### 12.3 Review roles [NCGS-000301]

<!-- NCGS-ID: NCGS-000302 -->
Where risk or complexity warrants it, review MUST include:
- domain/contract author review; <!-- NCGS-ID: NCGS-000303 -->
- architecture/interface review; <!-- NCGS-ID: NCGS-000304 -->
- verification/evidence review; <!-- NCGS-ID: NCGS-000305 -->
- security/IP review; <!-- NCGS-ID: NCGS-000306 -->
- independent review by a reviewer not responsible for the original claim. <!-- NCGS-ID: NCGS-000307 -->

<!-- NCGS-ID: NCGS-000308 -->
The review record MUST distinguish findings, recommendations, owner decisions and verified corrections. An independent reviewer does not become the owner of the contract.

## 13. Change control and impact analysis [NCGS-000309]

<!-- NCGS-ID: NCGS-000310 -->
Every change to an approved contract MUST create a change record containing:
1. change ID and requester; <!-- NCGS-ID: NCGS-000311 -->
2. affected contract and requirement IDs; <!-- NCGS-ID: NCGS-000312 -->
3. reason and source evidence; <!-- NCGS-ID: NCGS-000313 -->
4. before/after semantic description; <!-- NCGS-ID: NCGS-000314 -->
5. compatibility and migration impact; <!-- NCGS-ID: NCGS-000315 -->
6. affected parent/child contracts and interfaces; <!-- NCGS-ID: NCGS-000316 -->
7. affected implementation, tests, proofs, datasets and release artifacts; <!-- NCGS-ID: NCGS-000317 -->
8. required reviewers; <!-- NCGS-ID: NCGS-000318 -->
9. approval decision and exact revision; <!-- NCGS-ID: NCGS-000319 -->
10. verification and rollout requirements. <!-- NCGS-ID: NCGS-000320 -->

<!-- NCGS-ID: NCGS-000321 -->
A change MUST NOT be considered complete until its transitive impact set has been inspected. If downstream artifacts cannot yet be updated, record them as `AT_RISK` or `BLOCKED`; do not imply consistency.

### 13.1 Breaking changes [NCGS-000322]

<!-- NCGS-ID: NCGS-000323 -->
A change is breaking if it alters an approved externally observable behavior, interface, data interpretation, invariant, acceptance criterion, compatibility guarantee or security boundary.

<!-- NCGS-ID: NCGS-000324 -->
Breaking changes require:
- a new major revision; <!-- NCGS-ID: NCGS-000325 -->
- explicit migration/deprecation strategy; <!-- NCGS-ID: NCGS-000326 -->
- affected consumer inventory; <!-- NCGS-ID: NCGS-000327 -->
- regression and compatibility tests; <!-- NCGS-ID: NCGS-000328 -->
- owner approval before activation. <!-- NCGS-ID: NCGS-000329 -->

### 13.2 Emergency changes [NCGS-000330]

<!-- NCGS-ID: NCGS-000331 -->
An emergency exception MAY be used only to contain an immediate safety, security, data-integrity or release-blocking risk. It MUST have an owner, narrow scope, rationale, expiry/review date and retrospective review. It MUST be classified under §17 before approval: use a deviation only when all applicable MUST requirements and acceptance criteria remain satisfied; use a waiver only for a legally and contractually waivable temporary non-satisfaction explicitly approved by the owner. A non-waivable unmet requirement MUST NOT be bypassed. Emergency handling MUST NOT become a routine path for bypassing review.

## 14. Versioning and baseline management [NCGS-000332]

### 14.1 Version format [NCGS-000333]

<!-- NCGS-ID: NCGS-000334 -->
Use `MAJOR.MINOR.PATCH`:
- MAJOR: incompatible normative change, scope/authority change or breaking interface/acceptance change; <!-- NCGS-ID: NCGS-000335 -->
- MINOR: backward-compatible normative additions or refinements; <!-- NCGS-ID: NCGS-000336 -->
- PATCH: editorial correction or clarification that demonstrably does not change normative meaning. <!-- NCGS-ID: NCGS-000337 -->

<!-- NCGS-ID: NCGS-000338 -->
If an editorial change could alter interpretation, it is not PATCH-only.

### 14.2 Pre-approval revisions [NCGS-000339]

<!-- NCGS-ID: NCGS-000340 -->
Revisions below `1.0.0` are pre-approval proposals unless an explicit owner decision states otherwise. They MUST NOT be treated as active product obligations.

### 14.3 Immutable baselines [NCGS-000341]

<!-- NCGS-ID: NCGS-000342 -->
A baseline MUST identify:
- exact contract IDs and revisions; <!-- NCGS-ID: NCGS-000343 -->
- repository and branch/tag/commit SHA; <!-- NCGS-ID: NCGS-000344 -->
- source artifact identities; <!-- NCGS-ID: NCGS-000345 -->
- approved exceptions and conflicts; <!-- NCGS-ID: NCGS-000346 -->
- associated test/evidence baseline. <!-- NCGS-ID: NCGS-000347 -->

<!-- NCGS-ID: NCGS-000348 -->
A branch name alone is not an immutable baseline.

## 15. Repository organization and naming [NCGS-000349]

<!-- NCGS-ID: NCGS-000350 -->
Each contract MUST have its own directory. Recommended structure:

<!-- NCGS-ID: NCGS-000351 -->
```text
contracts/ [NCGS-000695]
  README.md [NCGS-000696]
  NCGS/ [NCGS-000697]
    README.md [NCGS-000698]
    NCGS_Contract_Governance_Standard_Rev0.1.md [NCGS-000699]
    templates/ [NCGS-000700]
      CONTRACT_TEMPLATE_Rev0.1.md [NCGS-000701]
    schemas/ [NCGS-000702]
      contract-record.schema.json [NCGS-000703]
    records/ [NCGS-000704]
      approvals/ [NCGS-000705]
      changes/ [NCGS-000706]
      conflicts/ [NCGS-000707]
      deviations/ [NCGS-000708]
  <CONTRACT-FAMILY>/ [NCGS-000709]
    README.md [NCGS-000710]
    <CONTRACT-ID>_<ShortTitle>_Rev<version>.md [NCGS-000711]
    sources/ [NCGS-000712]
    schemas/ [NCGS-000713]
    tests/ [NCGS-000714]
    evidence/ [NCGS-000715]
    records/ [NCGS-000716]
```

<!-- NCGS-ID: NCGS-000352 -->
Rules:
- one contract family or independently governed contract per folder; <!-- NCGS-ID: NCGS-000353 -->
- immutable source snapshots belong under `sources/`; <!-- NCGS-ID: NCGS-000354 -->
- schemas belong under `schemas/`; <!-- NCGS-ID: NCGS-000355 -->
- test specifications and fixtures belong under `tests/`; <!-- NCGS-ID: NCGS-000356 -->
- actual verification outputs belong under `evidence/`; <!-- NCGS-ID: NCGS-000357 -->
- approvals, changes, conflicts and deviations belong under `records/`; <!-- NCGS-ID: NCGS-000358 -->
- do not place secrets, private credentials or restricted personal data in the repository; <!-- NCGS-ID: NCGS-000359 -->
- generated documents MUST identify their source and generator/version; <!-- NCGS-ID: NCGS-000360 -->
- old approved revisions MUST remain retrievable and clearly marked superseded. <!-- NCGS-ID: NCGS-000361 -->

<!-- NCGS-ID: NCGS-000362 -->
The actual layout MAY be simplified for small contracts, but source, normative document and evidence MUST remain distinguishable.

## 16. Security, privacy, intellectual property and provenance [NCGS-000363]

<!-- NCGS-ID: NCGS-000364 -->
All contracts MUST comply with applicable approved security/IP policies, including SEC-001 SHIELD when active for the relevant scope.

<!-- NCGS-ID: NCGS-000365 -->
Every source-derived requirement or implementation reference MUST preserve provenance. Unknown code, specification, dataset or document provenance MUST be marked `IP-UNRESOLVED` and quarantined from protected release paths until resolved under the applicable policy.

<!-- NCGS-ID: NCGS-000366 -->
Contracts MUST NOT instruct contributors or AI systems to copy protected implementations, remove notices, bypass licenses or disguise provenance. Lawfully licensed dependencies remain possible subject to documented license and notice compliance.

<!-- NCGS-ID: NCGS-000367 -->
Secrets MUST NOT be embedded in contracts, examples, schemas, logs or evidence bundles. Privacy-sensitive information MUST be minimized and handled under the applicable data policy.

## 17. Exceptions, deviations and waivers [NCGS-000368]

<!-- NCGS-ID: NCGS-000369 -->
A deviation or waiver MUST identify the shared control record below. The type-specific decision test and required evidence in this section are mandatory; a common record envelope MUST NOT erase the distinction:
- unique ID; <!-- NCGS-ID: NCGS-000370 -->
- exact requirement and scope; <!-- NCGS-ID: NCGS-000371 -->
- reason and supporting evidence; <!-- NCGS-ID: NCGS-000372 -->
- risk and impact; <!-- NCGS-ID: NCGS-000373 -->
- compensating controls; <!-- NCGS-ID: NCGS-000374 -->
- accountable owner and approver; <!-- NCGS-ID: NCGS-000375 -->
- start date and expiry/review date; <!-- NCGS-ID: NCGS-000376 -->
- affected implementation, tests and release baselines; <!-- NCGS-ID: NCGS-000377 -->
- closure condition. <!-- NCGS-ID: NCGS-000378 -->

<!-- NCGS-ID: NCGS-000379 -->
A deviation MUST identify the permitted alternative means and evidence that every applicable MUST requirement and acceptance criterion remains satisfied. It MUST NOT create residual requirement nonconformance.

A waiver MUST identify the exact unmet requirement or acceptance criterion, the explicit basis permitting waiver, the owner decision, residual-risk acceptance, compensating controls, narrow scope, start and expiry dates, and closure verification. It MUST NOT silently rewrite the original requirement. Expired waivers MUST be treated as unresolved nonconformance until renewed or closed.

<!-- NCGS-ID: NCGS-000753 -->
**Mandatory classification test:** if all applicable MUST requirements and acceptance criteria remain demonstrably satisfied, classify the approved alternative means as a DEVIATION. If any applicable requirement or acceptance criterion remains unsatisfied, classify it as a WAIVER only when that requirement is expressly waivable and the owner approves the exact scope and period. If evidence is incomplete or ambiguous, the request remains BLOCKED / UNDERSPECIFIED and MUST NOT be approved under either label.

<!-- NCGS-ID: NCGS-000380 -->
No waiver may authorize infringement, concealment of provenance, credential exposure or violation of applicable law. A requirement designated non-waivable by its owning approved contract or applicable law MUST NOT be waived.

<!-- NCGS-ID: NCGS-000754 -->
**Boundary examples:** an alternative verification procedure that proves the same acceptance criterion is a DEVIATION; a release that knowingly omits a required acceptance criterion is a WAIVER only if the criterion is waivable and the owner explicitly accepts the residual risk; a request with missing evidence is neither and remains BLOCKED.

## 18. Roles and decision rights [NCGS-000381]

| Role | Responsibility | Authority boundary  <!-- NCGS-ID: NCGS-000382 --> |
|---|---|---|
| Product owner | Product scope, priority, product acceptance | Approves owner-controlled requirements and product decisions  <!-- NCGS-ID: NCGS-000383 --> |
| Contract owner | Completeness and maintenance of a contract | Authors and proposes; cannot self-approve where independent approval is required  <!-- NCGS-ID: NCGS-000384 --> |
| System architect | Architecture coherence and boundaries | Recommends/approves within delegated architecture authority  <!-- NCGS-ID: NCGS-000385 --> |
| Domain specialist | Technical correctness in domain | Provides analysis and domain review  <!-- NCGS-ID: NCGS-000386 --> |
| Verification owner | Test design, oracle quality and evidence | Reports evidence; cannot convert missing evidence into PASS  <!-- NCGS-ID: NCGS-000387 --> |
| Security/IP reviewer | Security, licensing and provenance review | Raises blockers and recommendations within assigned scope  <!-- NCGS-ID: NCGS-000388 --> |
| Independent auditor | Challenges requirements and evidence | Does not approve owner decisions or alter requirements unilaterally  <!-- NCGS-ID: NCGS-000389 --> |
| Engineering agent/AI | Drafting, analysis, implementation when authorized | No owner approval, acceptance, merge or release authority unless separately delegated  <!-- NCGS-ID: NCGS-000390 --> |
| Owner | Final project authority | Approves controlled requirements, authorizes implementation and accepts delivered outcomes  <!-- NCGS-ID: NCGS-000391 --> |

<!-- NCGS-ID: NCGS-000392 -->
The repository MUST record actual delegated authority. A role title alone does not establish permission.

## 19. Compliance and acceptance criteria for NCGS [NCGS-000393]

<!-- NCGS-ID: NCGS-000394 -->
NCGS itself may be considered conformant only when all mandatory criteria below have evidence:

| ID | Acceptance criterion | Required evidence | Initial status  <!-- NCGS-ID: NCGS-000395 --> |
|---|---|---|---|
| NCGS-AC-001 | Every contract has a unique stable ID and revision | Contract index/schema validation | NOT EXECUTED  <!-- NCGS-ID: NCGS-000396 --> |
| NCGS-AC-002 | Every contract has one current lifecycle state and separate execution/evidence states | Metadata validation | NOT EXECUTED  <!-- NCGS-ID: NCGS-000397 --> |
| NCGS-AC-003 | Every approved requirement has a source/owner decision and owning contract | Traceability audit | NOT EXECUTED  <!-- NCGS-ID: NCGS-000398 --> |
| NCGS-AC-004 | Parent/child links are bidirectional | Graph consistency test | NOT EXECUTED  <!-- NCGS-ID: NCGS-000399 --> |
| NCGS-AC-005 | Typed relationships and dependencies are used; untyped dependency ambiguity is visible | Contract graph validation | NOT EXECUTED  <!-- NCGS-ID: NCGS-000400 --> |
| NCGS-AC-006 | Conflicts are recorded and affected scope is blocked when material | Conflict workflow test | NOT EXECUTED  <!-- NCGS-ID: NCGS-000401 --> |
| NCGS-AC-007 | Approval, implementation authorization, verification and owner acceptance are separate | Lifecycle state-machine tests | NOT EXECUTED  <!-- NCGS-ID: NCGS-000402 --> |
| NCGS-AC-008 | Version changes preserve history and include impact analysis | Change-control review | NOT EXECUTED  <!-- NCGS-ID: NCGS-000403 --> |
| NCGS-AC-009 | Verification claims bind to exact evidence and source identity | Evidence provenance audit | NOT EXECUTED  <!-- NCGS-ID: NCGS-000404 --> |
| NCGS-AC-010 | Repository structure separates normative text, sources, schemas, tests and evidence | Repository inspection | NOT EXECUTED  <!-- NCGS-ID: NCGS-000405 --> |
| NCGS-AC-011 | No existing contract is retroactively approved by NCGS publication | Status and approval audit | NOT EXECUTED  <!-- NCGS-ID: NCGS-000406 --> |
| NCGS-AC-012 | Contract exceptions are scoped, approved, time-bounded and traceable | Deviation workflow test | NOT EXECUTED  <!-- NCGS-ID: NCGS-000407 --> |
| NCGS-AC-013 | AI/automation cannot self-approve requirements, claim owner acceptance or bypass change gates | Role/authorization tests | NOT EXECUTED  <!-- NCGS-ID: NCGS-000408 --> |
| NCGS-AC-014 | The contract registry schema validates representative valid and invalid records | JSON Schema Draft 2020-12 validation | NOT EXECUTED  <!-- NCGS-ID: NCGS-000409 --> |
| NCGS-AC-015 | A sample end-to-end traceability chain can be followed from source to owner acceptance without invented links | Demonstration audit | NOT EXECUTED  <!-- NCGS-ID: NCGS-000410 --> |

<!-- NCGS-ID: NCGS-000411 -->
A table containing `NOT EXECUTED` is a test plan, not evidence of conformance. NCGS MUST remain `PROPOSED` until owner approval. Approval MUST NOT be inferred from a PR, commit or assistant statement.

## 20. Initial adoption plan [NCGS-000412]

<!-- NCGS-ID: NCGS-000413 -->
Adoption MUST be incremental and must not silently change existing contract status.

1. Owner reviews and approves or rejects NCGS Rev0.1. <!-- NCGS-ID: NCGS-000414 -->
2. Establish the contract index and assign accountable owners. <!-- NCGS-ID: NCGS-000415 -->
3. Register existing contracts with their actual revision, source and lifecycle state. <!-- NCGS-ID: NCGS-000416 -->
4. Record conflicts, unknowns and missing provenance without reconstructing them. <!-- NCGS-ID: NCGS-000417 -->
5. Apply the contract template to new contracts. <!-- NCGS-ID: NCGS-000418 -->
6. Migrate existing contracts only through controlled revisions and impact analysis. <!-- NCGS-ID: NCGS-000419 -->
7. Add schema validation and graph/traceability checks to documentation CI when the repository has an approved CI workflow. <!-- NCGS-ID: NCGS-000420 -->
8. Begin enforcement for new contracts; migrate legacy documents by risk and priority. <!-- NCGS-ID: NCGS-000421 -->
9. Review NCGS after the first real contract lifecycle has exercised its rules. <!-- NCGS-ID: NCGS-000422 -->

<!-- NCGS-ID: NCGS-000423 -->
No migration step may mark a contract approved, implementation authorized, verified or accepted without the corresponding evidence and decision.

## 21. Open issues at Rev0.1 [NCGS-000424]

<!-- NCGS-ID: NCGS-000425 -->
The following remain explicit:
- The complete canonical NAGAPLAS contract inventory has not yet been established. <!-- NCGS-ID: NCGS-000426 -->
- The current canonical roadmap and all of its stage/axis mappings require live source verification before index entries can be finalized. <!-- NCGS-ID: NCGS-000427 -->
- Existing ADR-006, SEC-001, Product F001–F120 and AI Interop artifacts have different revisions and approval states; no global approval is implied. <!-- NCGS-ID: NCGS-000428 -->
- The exact owner/delegate matrix for architecture, security and subsystem approvals remains to be recorded. <!-- NCGS-ID: NCGS-000429 -->
- Automated contract-index generation and graph validation have not been implemented or tested. <!-- NCGS-ID: NCGS-000430 -->
- NCGS conformance acceptance criteria have not been executed. <!-- NCGS-ID: NCGS-000431 -->
- Legal review of applicable statutory requirements is outside this document and has not been performed. <!-- NCGS-ID: NCGS-000432 -->

<!-- NCGS-ID: NCGS-000433 -->
These issues do not prevent review of this proposal, but they prevent claims of complete operational adoption.

## 22. Approval record [NCGS-000434]

| Field | Value  <!-- NCGS-ID: NCGS-000435 --> |
|---|---|
| Proposed revision | 0.1.0  <!-- NCGS-ID: NCGS-000436 --> |
| Proposed status | PROPOSED / NOT OWNER-APPROVED  <!-- NCGS-ID: NCGS-000437 --> |
| Authoring state | Drafted for owner review  <!-- NCGS-ID: NCGS-000438 --> |
| Independent review | NOT CONDUCTED  <!-- NCGS-ID: NCGS-000439 --> |
| Schema validation | NOT EXECUTED  <!-- NCGS-ID: NCGS-000440 --> |
| Workflow/state-machine tests | NOT EXECUTED  <!-- NCGS-ID: NCGS-000441 --> |
| Owner approval | PENDING  <!-- NCGS-ID: NCGS-000442 --> |
| Implementation authorization | NOT GRANTED  <!-- NCGS-ID: NCGS-000443 --> |
| Effective date | NONE  <!-- NCGS-ID: NCGS-000444 --> |

<!-- NCGS-ID: NCGS-000445 -->
An approval record MUST identify the approving owner, exact revision, approval timestamp and any conditions. Until then, this document is a proposal.

## 23. Change history [NCGS-000446]

| Revision | Date | Change | Status  <!-- NCGS-ID: NCGS-000447 --> |
|---|---|---|---|
| 0.1.0 | 2026-12-13 | Initial governance proposal defining contract taxonomy, authority, lifecycle, traceability, evidence, change control and repository organization | PROPOSED  <!-- NCGS-ID: NCGS-000448 --> |

---

<!-- NCGS-ID: NCGS-000449 -->
**End of NAGAPLAS Contract Governance Standard (NCGS), Rev0.2.0.**


---

## 24. Rev0.2.0 normative amendment register [NCGS-000450]

<!-- NCGS-ID: NCGS-000451 -->
**Amendment precedence.** This section is part of NCGS Rev0.2.0. It preserves Rev0.1 wording for historical traceability while amending it. The clauses below are normative replacements or additions to the corresponding Rev0.1 sections. Where an amendment conflicts with the retained Rev0.1 text, this Rev0.2 amendment controls. The original Rev0.1 approval record and acceptance statuses remain historical and do not establish approval of Rev0.2.

### 24.1 Amendment to §2: contract language [NCGS-000452]

<!-- NCGS-ID: NCGS-000453 -->
English is the sole normative language for all NAGAPLAS contracts. Normative requirements, definitions, state names, schemas, identifiers, acceptance criteria and machine-readable values MUST be authored in English.

<!-- NCGS-ID: NCGS-000454 -->
Translations MAY be prepared for comprehension only. A translation MUST preserve requirement IDs, identifiers, tables, values and cross-references; identify the exact source revision and spec_hash; state that English is normative; and MUST NOT introduce, remove, weaken or reinterpret an obligation. If translations conflict, the English source controls.

### 24.2 Amendment to §6: typed graph and lifecycle integrity [NCGS-000455]

<!-- NCGS-ID: NCGS-000456 -->
The contract registry is a directed, typed, version-aware graph. Inter-contract relations MUST use one of: GOVERNS, DERIVES_FROM, REFINES, CONSTRAINS, IMPLEMENTS, VERIFIES, INTERFACES_WITH, SUPERSEDES, CONFLICTS_WITH or INFORMS.

<!-- NCGS-ID: NCGS-000457 -->
Dependency ordering is a separate attribute and MUST use one of: HARD_PREREQUISITE, API_OR_DATA_CONTRACT, RUNTIME_DEPENDENCY, INTEGRATION_DEPENDENCY, VERIFICATION_DEPENDENCY or OPTIONAL_RELATIONSHIP. Each edge MUST identify a stable relation ID, source/target contract and requirement, target revision, owner, rationale and exit condition. The generic phrase "Depends On" MUST NOT be a machine-readable edge type.

<!-- NCGS-ID: NCGS-000458 -->
A graph validator MUST detect dangling references, duplicate relation IDs, non-reciprocal parent/child links where reciprocity is required, supersession cycles and unresolved normative dependencies. Only HARD_PREREQUISITE edges MUST form a directed acyclic graph within a release baseline. Other relation cycles are not automatically defects. Hard-prerequisite cycles MUST be reported as strongly connected components and resolved by changing edge semantics or recording an owner-approved bootstrap strategy. Arbitrary topological sorting MUST NOT conceal a cycle.

<!-- NCGS-ID: NCGS-000459 -->
A lifecycle change MUST trigger impact analysis for every incoming normative edge:
- WITHDRAWN creates a BLOCKING dependency conflict for each active dependent, except non-normative INFORMS links. <!-- NCGS-ID: NCGS-000460 -->
- SUPERSEDED creates a BLOCKING conflict for each active dependent not explicitly migrated to a compatible successor. <!-- NCGS-ID: NCGS-000461 -->
- DEPRECATED creates a migration-required conflict; it becomes BLOCKING immediately if no approved migration path exists and otherwise no later than the sunset date. <!-- NCGS-ID: NCGS-000462 -->
- A successor never automatically migrates dependent contracts. <!-- NCGS-ID: NCGS-000463 -->

<!-- NCGS-ID: NCGS-000464 -->
The validator MUST NOT silently rewrite dependent lifecycle states. It MUST create linked conflict records, mark affected requirements at risk/conflicted and block activation or release while a BLOCKING conflict remains open. Conflict events are append-only.

### 24.3 Amendment to §8: lifecycle state machine [NCGS-000465]

<!-- NCGS-ID: NCGS-000466 -->
Add lifecycle state DEPRECATED. It means the contract remains identifiable but is scheduled for replacement or withdrawal by a declared sunset date.

<!-- NCGS-ID: NCGS-000467 -->
The authoritative lifecycle history MUST be an append-only sequence of immutable transition-event records. A mutable lifecycle_state MAY be maintained as a generated projection but MUST NOT be the sole source of truth. Every event binds contract_id, revision, spec_hash, sequence, event type, actor, timestamp, decision/evidence references, previous_event_hash and event_hash.

<!-- NCGS-ID: NCGS-000468 -->
The following transition table supersedes the general lifecycle description in Rev0.1:

| From | Event | Required guard | To  <!-- NCGS-ID: NCGS-000469 --> |
|---|---|---|---|
| DRAFT | submit_for_review | Required sections complete; unresolved fields explicitly marked; spec_hash computed | PROPOSED  <!-- NCGS-ID: NCGS-000470 --> |
| PROPOSED | start_review | Reviewers assigned; scope and contract-specific SLA recorded | IN_REVIEW  <!-- NCGS-ID: NCGS-000471 --> |
| IN_REVIEW | approve | Authorized owner decision; zero open BLOCKING conflicts; required reviews complete; exact spec_hash matches; AI attestation satisfied where applicable | APPROVED  <!-- NCGS-ID: NCGS-000472 --> |
| IN_REVIEW | reject | Authorized owner decision and rationale | REJECTED  <!-- NCGS-ID: NCGS-000473 --> |
| IN_REVIEW | return_for_revision | Review finding identifies required changes; review record retained | DRAFT  <!-- NCGS-ID: NCGS-000474 --> |
| IN_REVIEW | escalate_timeout | Contract-specific review SLA exceeded without owner decision | IN_REVIEW  <!-- NCGS-ID: NCGS-000475 --> |
| REJECTED | reopen_for_revision | Authorized decision; new revision; rejection history retained | DRAFT  <!-- NCGS-ID: NCGS-000476 --> |
| APPROVED | activate | Valid baseline manifest; zero BLOCKING conflicts; hard prerequisites ACTIVE or covered by approved bootstrap | ACTIVE  <!-- NCGS-ID: NCGS-000477 --> |
| APPROVED | withdraw | Authorized owner decision and impact record | WITHDRAWN  <!-- NCGS-ID: NCGS-000478 --> |
| ACTIVE | deprecate | Notice, reason, successor/migration path, owner and sunset date | DEPRECATED  <!-- NCGS-ID: NCGS-000479 --> |
| ACTIVE | supersede | Compatible successor APPROVED and activated in controlled baseline; migration record | SUPERSEDED  <!-- NCGS-ID: NCGS-000480 --> |
| ACTIVE | withdraw | Authorized owner decision; graph impact evaluated | WITHDRAWN  <!-- NCGS-ID: NCGS-000481 --> |
| DEPRECATED | reinstate | Before sunset; owner decision; compatibility and graph checks pass | ACTIVE  <!-- NCGS-ID: NCGS-000482 --> |
| DEPRECATED | supersede | Compatible successor ACTIVE; dependent migrations recorded | SUPERSEDED  <!-- NCGS-ID: NCGS-000483 --> |
| DEPRECATED | withdraw | Authorized owner decision; graph impact evaluated | WITHDRAWN  <!-- NCGS-ID: NCGS-000484 --> |
| DRAFT / PROPOSED / IN_REVIEW / REJECTED | withdraw | Authorized owner decision and reason | WITHDRAWN  <!-- NCGS-ID: NCGS-000485 --> |

<!-- NCGS-ID: NCGS-000486 -->
escalate_timeout is an escalation event, not an approval or rejection. It MUST NOT change state, approve by silence or extend the SLA automatically. It records the breached SLA, escalation target, timestamp and next owner action. Review SLA duration and escalation cadence are contract-specific; NCGS defines no universal duration.

<!-- NCGS-ID: NCGS-000487 -->
SUPERSEDED and WITHDRAWN are terminal. REJECTED may be reopened only through reopen_for_revision. DEPRECATED is non-terminal until superseded, withdrawn or reinstated. Any transition out of SUPERSEDED/WITHDRAWN, direct transition from DRAFT/PROPOSED/REJECTED to APPROVED/ACTIVE, automatic approval on timeout, or transition without valid actor authority, event-chain integrity and matching spec_hash is forbidden. Failed transitions MUST NOT mutate the current state.

### 24.4 Amendment to §11: metadata and deterministic hashing [NCGS-000488]

<!-- NCGS-ID: NCGS-000489 -->
Every contract MUST have a sibling machine-readable metadata record named <CONTRACT-ID>.meta.json conforming to schemas/contract-record.schema.json. JSON is the canonical metadata format for Rev0.2; YAML is not an alternative canonical source. The contract index MUST be generated deterministically from metadata and validated transition/evidence records. Hand-maintained duplicate entries are prohibited.

<!-- NCGS-ID: NCGS-000490 -->
The normative Markdown document and mutable governance metadata MUST have separate identities:
- spec_hash: SHA-256 of the normative Markdown file after the canonicalization algorithm below. <!-- NCGS-ID: NCGS-000491 -->
- meta_hash: SHA-256 of canonical JSON metadata after removing the meta_hash property from the hash input. <!-- NCGS-ID: NCGS-000492 -->
- Git blob/commit SHA: repository identity; it MUST NOT substitute for spec_hash or meta_hash. <!-- NCGS-ID: NCGS-000493 -->

<!-- NCGS-ID: NCGS-000494 -->
The normative Markdown MUST NOT contain mutable lifecycle state, approval state or generated timestamps. Those belong in metadata and append-only records. Lifecycle transitions MUST NOT alter spec_hash. A normative text or revision change creates a new controlled revision and spec_hash.

<!-- NCGS-ID: NCGS-000495 -->
For spec_hash: require UTF-8 without BOM; reject invalid UTF-8; normalize CRLF and bare CR line endings to LF; preserve every other code point and distinction, including trailing spaces, indentation, blank lines, tabs, code fences and Unicode normalization form; encode as UTF-8 and compute SHA-256. Trimming trailing whitespace, collapsing blank lines and Unicode normalization are prohibited because they can change Markdown semantics.

<!-- NCGS-ID: NCGS-000496 -->
For meta_hash and event hashes, use RFC 8785 JSON Canonicalization Scheme (JCS) over UTF-8 JSON. Reject duplicate keys, non-finite numbers, invalid Unicode and values not representable by JCS. For meta_hash omit only meta_hash. For event_hash omit only event_hash and retain previous_event_hash. Implementations MUST pass RFC 8785 test vectors.

<!-- NCGS-ID: NCGS-000497 -->
Every evidence bundle binds to (contract_id, contract_revision, spec_hash, requirement_id). Evidence for another spec_hash MUST NOT satisfy the current revision unless a recorded impact assessment explicitly establishes continued applicability. Lifecycle-only metadata changes do not invalidate evidence; normative changes do.

### 24.5 Amendment to §12: evidence bundle and revocation [NCGS-000498]

<!-- NCGS-ID: NCGS-000499 -->
Every evidence item MUST be an immutable record conforming to schemas/evidence-bundle.schema.json. It binds evidence_id, contract_id, contract_revision, spec_hash, requirement_id, evidence type, method, result, actor, creation time, source identity and at least one immutable artifact reference.

<!-- NCGS-ID: NCGS-000500 -->
For AUTOMATED_TEST evidence, command, environment, exit_code, stdout reference and stderr reference are REQUIRED. PASS requires exit_code == 0; stdout/stderr MUST be retained even when empty, using explicit empty-log artifacts or hashes. Exit code zero is necessary but not sufficient to establish correctness. The validator MUST verify artifact hashes and source identity, not merely field presence.

<!-- NCGS-ID: NCGS-000501 -->
For non-test evidence, execution fields are not required. A formal proof may cite its immutable proof artifact; an audit may cite its review record. No universal execution-log requirement applies to every evidence type.

<!-- NCGS-ID: NCGS-000502 -->
Evidence bundles are immutable. Corrections create a new evidence ID and link to the replaced record. Revocation uses a separate append-only record conforming to schemas/revocation-record.schema.json.

<!-- NCGS-ID: NCGS-000503 -->
When evidence is revoked, preserve historical result and bytes; mark it REVOKED in the derived registry; recompute requirement verification from remaining valid evidence; if none is sufficient, set current verification to UNVERIFIED; and block approval, activation, release or acceptance gates depending on it until replacement evidence is accepted. Revocation does not rewrite a historical PASS as FAIL.

<!-- NCGS-ID: NCGS-000504 -->
When a delegation is revoked, actions at/after effective_from under it are rejected. Retroactive revocation states the reason and interval; affected decisions are re-evaluated by the authorized owner. Revocation does not decide the substantive outcome. A revocation record MUST identify target, reason, issuer, effective_from, retroactive scope, supporting evidence and affected records. It MUST NOT delete or rewrite the target.

### 24.6 Amendment to §14: baseline and revision identity [NCGS-000505]

<!-- NCGS-ID: NCGS-000506 -->
Normative text changes require a new revision and spec_hash. Metadata-only changes update meta_hash but MUST NOT change spec_hash. Lifecycle state is derived from append-only events; metadata is a validated projection, not independent authority. A new revision identifies its predecessor and change classification. No revision overwrites earlier bytes or evidence.

<!-- NCGS-ID: NCGS-000507 -->
A baseline manifest MUST be deterministic and machine-readable. It records the registry snapshot, all registered contract IDs/revisions/states, active normative set, unresolved conflicts, dependency graph status, spec_hash/meta_hash values and event-chain heads. It distinguishes ACTIVE from PROPOSED, IN_REVIEW, APPROVED-but-not-ACTIVE, DEPRECATED, SUPERSEDED and WITHDRAWN. Inventory inclusion does not imply approval.

<!-- NCGS-ID: NCGS-000508 -->
For deterministic serialization, the contracts array MUST be sorted by contract_id and then revision using Unicode code-point order. active_normative_set and unresolved_conflicts MUST be sorted lexicographically and MUST contain no duplicates. registry_snapshot_sha256 MUST be SHA-256 of RFC 8785 JCS bytes for the sorted registry projection containing each contract's contract_id, revision, lifecycle_state, spec_hash, meta_hash and transition_head. manifest_sha256 MUST be SHA-256 of RFC 8785 JCS bytes for the manifest after removing manifest_sha256 and generated_at. The manifest_id remains part of the hash input. These rules make the content digest independent of generation time while retaining the timestamp as manifest metadata.

### 24.7 Amendment to §17: revocation control [NCGS-000509]

<!-- NCGS-ID: NCGS-000510 -->
Revocation of evidence or delegation MUST use an immutable revocation-record.json. It MUST include revocation ID, target type/ID, reason code/rationale, effective_from, retroactive flag and rationale where applicable, issuer/authority, supporting evidence, affected contracts/requirements/decisions/baselines and replacement reference if available.

<!-- NCGS-ID: NCGS-000511 -->
A revocation does not delete or rewrite its target. Current validity is recomputed from the original record and all revocations. If issuer authority or authenticity cannot be verified, the revocation remains pending and MUST NOT be silently applied.

### 24.8 Amendment to §18: AI provenance, human attestation and delegation [NCGS-000512]

<!-- NCGS-ID: NCGS-000513 -->
AI/automation MAY draft specifications, analyze impacts, propose patches, generate candidate evidence, execute deterministic validators and collect tool outputs when authorized.

<!-- NCGS-ID: NCGS-000514 -->
AI MUST NOT approve contracts or owner decisions; authorize implementation; accept delivery; issue waivers or resolve owner-controlled conflicts; mark evidence PASS without required deterministic execution/review evidence; create/modify/sign human approval, attestation, delegation or transition records; or bypass CI, schema, graph, provenance or change-control gates.

<!-- NCGS-ID: NCGS-000515 -->
Every AI-generated or materially AI-assisted contract, patch, evidence bundle or review artifact MUST record actor_id, author_type (AI or MIXED), provider/model and exact model version where exposed, prompt_hash of the exact input package without storing secrets, tool_calls[] with tool name/call ID/timestamp/argument hash/result hash/outcome, source identities and generated artifact hash. Missing or invalid provenance MUST fail validation before approval/evidence gates. Missing provenance MUST NOT be reconstructed by guesswork.

<!-- NCGS-ID: NCGS-000516 -->
A boolean human_reviewed flag is insufficient. AI-authored or materially AI-assisted normative artifacts and evidence MUST have a separate human review-attestation record conforming to schemas/human-review-attestation.schema.json. It binds exact contract ID, revision, spec_hash, artifact hashes and reviewed diff; identifies an authenticated human reviewer, review scope, checklist/results, findings, decision and timestamp. The reviewer attests that the exact identified content was examined.

<!-- NCGS-ID: NCGS-000517 -->
The validator rejects missing, stale or hash-mismatched attestations; AI/automation reviewers; attestations for another revision/diff; attestations without scope/decision; and self-review where policy requires independence. Human attestation is evidence of review, not owner approval. Approval remains a separate owner decision bound to the exact spec_hash and attestation. Automated self-approval is prohibited.

<!-- NCGS-ID: NCGS-000518 -->
Every delegated action MUST be supported by an immutable, signed, least-privilege, time-bounded delegation record conforming to schemas/delegation-record.schema.json. It identifies principal, delegate, exact scope, allowed capabilities, constraints, validity interval, issuer, approval record and cryptographic signature verifiable against a trusted key registry. Expired, revoked, out-of-scope or unverifiable delegations MUST be rejected. No delegation may grant AI/automation authority to approve contracts, authorize implementation, accept delivery, issue waivers or resolve owner-controlled conflicts.

### 24.9 Additional NCGS acceptance criteria [NCGS-000519]

<!-- NCGS-ID: NCGS-000520 -->
The original NCGS-AC-001 through NCGS-AC-015 remain in force. Add the following criteria:

| ID | Acceptance criterion | Required evidence | Initial status  <!-- NCGS-ID: NCGS-000521 --> |
|---|---|---|---|
| NCGS-AC-016 | Every lifecycle transition is checked against the transition table and append-only event chain | State-machine tests and event-chain evidence | NOT EXECUTED  <!-- NCGS-ID: NCGS-000522 --> |
| NCGS-AC-017 | spec_hash, meta_hash and event hashes are deterministic across environments | RFC 8785 vectors and cross-platform hash tests | NOT EXECUTED  <!-- NCGS-ID: NCGS-000523 --> |
| NCGS-AC-018 | A deterministic baseline manifest is generated and validated for the initial approved contract set | Baseline manifest and validator output | NOT EXECUTED  <!-- NCGS-ID: NCGS-000524 --> |
| NCGS-AC-019 | Revoked evidence no longer satisfies current requirements; historical records remain intact | Evidence-revocation workflow tests | NOT EXECUTED  <!-- NCGS-ID: NCGS-000525 --> |
| NCGS-AC-020 | Delegations are scope/time checked, cryptographically verified and revocable | Delegation authorization and revocation tests | NOT EXECUTED  <!-- NCGS-ID: NCGS-000526 --> |
| NCGS-AC-021 | AI artifacts require valid provenance and exact human review attestation before approval | AI provenance and anti-rubber-stamping tests | NOT EXECUTED  <!-- NCGS-ID: NCGS-000527 --> |
| NCGS-AC-022 | At least two representative pilot contracts pass metadata, graph, lifecycle, evidence and baseline validation | Pilot validation report | NOT EXECUTED  <!-- NCGS-ID: NCGS-000528 --> |

<!-- NCGS-ID: NCGS-000529 -->
A NOT EXECUTED entry is a test plan, not evidence. Schema parsing is not conformance, independent review or owner approval.

### 24.10 Initial NCGS bootstrap exception [NCGS-000530]

<!-- NCGS-ID: NCGS-000531 -->
The initial ratification of NCGS Rev0.2.0 MAY use a one-time exception limited to NCGS-AC-018. The owner MAY approve the exact revision only if AC-001 through AC-017 and AC-019 through AC-022 have independently recorded PASS evidence. AC-018 MUST then be completed within 24 hours of owner approval and is a mandatory gate for APPROVED → ACTIVE.

<!-- NCGS-ID: NCGS-000532 -->
The bootstrap manifest MUST include NCGS Rev0.2.0's exact spec_hash, approval record and APPROVED event; inventory every known contract with actual revision/state; place only verified ACTIVE contracts in the active normative set; preserve all other states as recorded; and include graph status, conflicts, hashes and event-chain heads. It MUST NOT fabricate an ACTIVE contract.

<!-- NCGS-ID: NCGS-000533 -->
This removes the circular dependency: the manifest is generated after approval, while activation waits for it. It does not require NCGS to already be ACTIVE.

<!-- NCGS-ID: NCGS-000534 -->
If AC-018 is not PASS within 24 hours, NCGS remains APPROVED but NOT ACTIVE. No automatic activation or rollback occurs. An extension requires an explicit owner decision, rationale and new deadline. Until activation, NCGS is not an active project baseline. This exception is not reusable for other contracts or later NCGS revisions.

### 24.11 Adoption and operational limitations [NCGS-000535]

<!-- NCGS-ID: NCGS-000536 -->
Adoption MUST proceed through metadata sidecars, deterministic index generation, schema/hash/state-machine tests, graph validation, evidence/revocation handling, delegation verification, AI attestation validation, at least two pilot contracts, baseline-manifest generation and CI integration. Existing contracts retain their actual lifecycle state and MUST NOT be retroactively approved.

<!-- NCGS-ID: NCGS-000537 -->
The trusted identity/key registry, signing-key custody/rotation, selected JCS implementation, cross-platform test vectors, production graph validator, revocation service, metadata/index generator, baseline manifest and pilot validation are not established merely by publishing this proposal. Until their evidence exists, they remain NOT EXECUTED or UNKNOWN as applicable.

## 25. Rev0.2.0 approval record [NCGS-000538]

| Field | Value  <!-- NCGS-ID: NCGS-000539 --> |
|---|---|
| Proposed revision | 0.2.0  <!-- NCGS-ID: NCGS-000540 --> |
| Proposed status | PROPOSED / NOT OWNER-APPROVED  <!-- NCGS-ID: NCGS-000541 --> |
| Independent review | NOT CONDUCTED  <!-- NCGS-ID: NCGS-000542 --> |
| Schema Draft 2020-12 meta-validation | NOT EXECUTED  <!-- NCGS-ID: NCGS-000543 --> |
| Fixture and state-machine tests | NOT EXECUTED  <!-- NCGS-ID: NCGS-000544 --> |
| Canonical hash test vectors | NOT EXECUTED  <!-- NCGS-ID: NCGS-000545 --> |
| Baseline manifest / bootstrap AC-018 | NOT EXECUTED  <!-- NCGS-ID: NCGS-000546 --> |
| Pilot contract validation | NOT EXECUTED  <!-- NCGS-ID: NCGS-000547 --> |
| Owner approval | PENDING  <!-- NCGS-ID: NCGS-000548 --> |
| Implementation authorization | NOT GRANTED  <!-- NCGS-ID: NCGS-000549 --> |
| Effective date | NONE  <!-- NCGS-ID: NCGS-000550 --> |

<!-- NCGS-ID: NCGS-000551 -->
An approval record MUST identify the approving owner, exact revision, spec_hash, approval timestamp, scope and conditions. Until then, this document is a proposal. Repository presence, commits, pull requests, automated checks or assistant statements do not constitute owner approval.

## 26. Rev0.3.0 amendment — Initial observed contract inventory and tree [NCGS-000552]

### 26.1 Inventory snapshot scope and provenance [NCGS-000553]

<!-- NCGS-ID: NCGS-000554 -->
This section records the contract artifacts directly observed in every branch returned by the repository branch listing on 2026-12-13. The recursive Git tree responses were complete (`truncated=false`). The inventory is the union of the five observed branch trees below; it is not a claim about unlisted external repositories or uncommitted local files.

| Branch | HEAD commit | Recursive tree SHA | Observed files  <!-- NCGS-ID: NCGS-000555 --> |
|---|---|---|---:|
| `main` | `58b4bc2b2f5ee63867f4d8f878b17379c7d3b102` | `44264a841254cc29bff06798f0ba7963e992e932` | 1  <!-- NCGS-ID: NCGS-000556 --> |
| `docs/sec-001-shield-rename` | `56f46a1e3d428bbbe575bc824da792b6ce16ef07` | `44264a841254cc29bff06798f0ba7963e992e932` | 1  <!-- NCGS-ID: NCGS-000557 --> |
| `docs/sec-001-shield-ip-zero-violation` | `df51555670a5e249cae78a6bddcfc61f65683058` | `2e200d3d2d63755a327c28d370760de4585cecd2` | 2  <!-- NCGS-ID: NCGS-000558 --> |
| `docs/adr006-main-contract-20261213` | `a78f0b67a4a7e31e9def26714af1fcc52c7db22b` | `8da81c5818c126d9908efb55ec5c9fc2d49600b1` | 10  <!-- NCGS-ID: NCGS-000559 --> |
| `contracts/120-functions-and-ai-copilot-20261213` | `5c4d972d85ca7eff667ab4c6aacf24f427d0f8ef` | `8214a9050911d47371d5f9b0b22ae1dfd47a8e4e` | 23  <!-- NCGS-ID: NCGS-000560 --> |

<!-- NCGS-ID: NCGS-000561 -->
The `docs/sec-001-shield-rename` tree is identical to `main`; it contributes no additional contract artifact. Pull requests #2, #3 and #4 were observed as OPEN / DRAFT / NOT MERGED at inventory time. Their contents are branch proposals and are not part of `main` unless and until merged.

<!-- NCGS-ID: NCGS-000562 -->
This inventory is a controlled observation snapshot, not a generated live registry. It does not imply approval, activation, implementation authorization, verification, integration, delivery or acceptance.

### 26.2 Contract tree [NCGS-000563]

<!-- NCGS-ID: NCGS-000564 -->
The tree below illustrates observed contract packages by primary subject family and refinement level. Cross-cutting is an applicability flag derived from the family and level sets; it is not a subject-family node.

<!-- NCGS-ID: NCGS-000565 -->
```text
NAGAPLAS CONTRACT SYSTEM [NCGS-000717]
|
+-- L0 GOVERNANCE [NCGS-000718]
|   |
|   +-- NAGAPLAS-CGF-001 — NCGS [NCGS-000719]
|       Rev0.3.0 (this proposal)
|       |-- Rev0.2.0 (previous proposal) [NCGS-000720]
|       |-- Rev0.1.0 (initial proposal) [NCGS-000721]
|       |-- Authoring templates Rev0.1 / Rev0.2 [NCGS-000722]
|       |-- 7 JSON Schemas (Draft 2020-12) [NCGS-000723]
|       |-- Schema / structure tests [NCGS-000724]
|       +-- GitHub Actions validation workflow [NCGS-000725]
|
+-- L1 PRODUCT [NCGS-000726]
|   |
|   +-- NAGAPLAS-PRODUCT-120 — F001-F120 Product Requirements [NCGS-000727]
|       Rev0.1.0 (proposal)
|       |-- Machine-readable 120-function JSON baseline [NCGS-000728]
|       +-- Source CSV snapshot [NCGS-000729]
|       |
|       +-- F001-F120 individual child contracts: NOT FOUND [NCGS-000730]
|
+-- L2 ARCHITECTURE / ENGINEERING [NCGS-000731]
|   |
|   +-- ADR-006 — Engineering / Geometry / Topology candidate [NCGS-000732]
|       Rev2.7 (current working entry point in inspected branch)
|       |-- Rev2.6 (preserved prior candidate) [NCGS-000733]
|       |-- Rev2.1 (selected source working copy; non-normative) [NCGS-000734]
|       |-- Source manifest [NCGS-000735]
|       +-- Stage 3 research and proof/test evidence [NCGS-000736]
|
+-- L3 SUBSYSTEM / INTERFACE [NCGS-000737]
|   |
|   +-- NAGAPLAS-AI-INTEROP-001 [NCGS-000738]
|       AI Copilot & C++20 Core Interop Protocol
|       Source v1.2.0 + review wrapper Rev0.1.0
|       |-- Preserved source JSON [NCGS-000739]
|       +-- Conformance gaps / acceptance requirements [NCGS-000740]
|
+-- SECURITY / PRIVACY / IP (primary family; cross_cutting=true; L1-L4) [NCGS-000741]
|   |
|   +-- NAGAPLAS-SEC-001 (registry identity listed by NCGS) [NCGS-000742]
|       +-- SEC-001 SHIELD Rev0.5 (latest observed proposal; distinct revision snapshot under NAGAPLAS-SEC-001) [NCGS-000758]
|       +-- SEC-001 SHIELD Rev0.4 (earlier proposal, retained) [NCGS-000743]
|
+-- L4 FUNCTION / COMPONENT [NCGS-000744]
|   |
|   +-- No separate function/component contract packages found [NCGS-000745]
|       beyond the F001-F120 parent catalog and its JSON/CSV sources.
|
+-- L5 VERIFICATION [NCGS-000746]
    |
    +-- No standalone L5 verification contract found. [NCGS-000747]
        +-- Existing NCGS tests/schemas and ADR-006 research evidence [NCGS-000748]
            are supporting governance or verification artifacts, not [NCGS-000749]
            independent verification contracts. [NCGS-000750]
```

### 26.3 Observed contract register [NCGS-000566]

<!-- NCGS-ID: NCGS-000567 -->
The following table registers every distinct contract family found in the five branch trees. Revisions and statuses are copied from the inspected artifacts; no lifecycle state is inferred from branch names or commit recency.

| Contract ID / identity | Primary subject family | Applicable subject families | Refinement levels | Cross-cutting | Observed revision(s) | Observed status | Canonical artifact and source ref  <!-- NCGS-ID: NCGS-000568 --> |
|---|---|---|---|---|---|---|---|
| `NAGAPLAS-CGF-001` | GOVERNANCE | [GOVERNANCE] | [L0] | false | 0.1.0, 0.2.0, 0.3.0 | PROPOSED / NOT OWNER-APPROVED | `contracts/NCGS/NCGS_Contract_Governance_Standard_Rev0.3.md`, branch `contracts/120-functions-and-ai-copilot-20261213`  <!-- NCGS-ID: NCGS-000569 --> |
| `NAGAPLAS-PRODUCT-120` | PRODUCT | [PRODUCT] | [L1] | false | 0.1.0 | PROPOSED / SOURCE-BASED BASELINE / NOT OWNER-APPROVED | `contracts/NAGAPLAS-120-FUNCTIONS/NAGAPLAS_120_Functions_Product_Contract_Rev0.1.md`, PR #4 branch  <!-- NCGS-ID: NCGS-000570 --> |
| `ADR-006` | ARCHITECTURE | [ARCHITECTURE] | [L2] | false | Rev2.1 source working copy; Rev2.6 candidate; Rev2.7 candidate | NON-NORMATIVE / NOT OWNER-APPROVED / IMPLEMENTATION NOT AUTHORIZED | `contracts/ADR-006/ADR-006_Main_Contract.md`, branch `docs/adr006-main-contract-20261213`  <!-- NCGS-ID: NCGS-000571 --> |
| `NAGAPLAS-AI-INTEROP-001` | INTERFACE_PROTOCOL | [INTERFACE_PROTOCOL] | [L3] | false | Source v1.2.0; review wrapper Rev0.1.0 | SOURCE BASELINE PRESERVED / NEEDS REVISION / NOT VERIFIED AS IMPLEMENTED | `contracts/AI-COPILOT-CPP20/AI_Copilot_CPP20_Interop_Protocol_v1.2.0.md`, PR #4 branch  <!-- NCGS-ID: NCGS-000572 --> |
| `NAGAPLAS-SEC-001` / `SEC-001` | SECURITY_PRIVACY_IP | [PRODUCT, ARCHITECTURE, INTERFACE_PROTOCOL, DATA_PERSISTENCE, SECURITY_PRIVACY_IP, BUILD_RELEASE_DELIVERY] | [L1, L2, L3, L4] | true | Rev0.4; Rev0.5 | PROPOSED / DRAFT FOR REVIEW | `contracts/SEC-001_SHIELD_Rev0.5.md`, branch `docs/sec-001-shield-ip-zero-violation`; Rev0.4 remains on `main`  <!-- NCGS-ID: NCGS-000573 --> |

<!-- NCGS-ID: NCGS-000574 -->
**Identity and metadata gaps requiring controlled correction:**

1. The NCGS §5.3 registry names the security contract `NAGAPLAS-SEC-001`, while the SEC-001 document headers identify it as `SEC-001` and do not yet contain a complete NCGS metadata record. The two labels are treated as one candidate registry identity pending explicit normalization in a controlled SEC-001 revision. <!-- NCGS-ID: NCGS-000575 -->
2. ADR-006 is identified by its document title and NCGS §5.3, but its main contract does not yet contain the complete NCGS contract metadata header or sidecar. Do not invent a new prefixed ID without owner confirmation. <!-- NCGS-ID: NCGS-000576 -->
3. SEC-001 Rev0.5 is the latest observed proposal, but Rev0.4 is not marked SUPERSEDED. Neither revision is owner-approved; therefore the register does not declare a formally active or approved revision. <!-- NCGS-ID: NCGS-000577 -->
4. ADR-006 Rev2.7 is the current working entry point in the inspected branch. Rev2.6 and the Rev2.1 source working copy remain preserved; no revision is promoted to an approved normative baseline. <!-- NCGS-ID: NCGS-000578 -->

### 26.4 Contract relationships and hierarchy limits [NCGS-000579]

<!-- NCGS-ID: NCGS-000580 -->
The following relationships are supported or explicitly bounded by the inspected sources:

| Source | Target | Relationship | Status / constraint  <!-- NCGS-ID: NCGS-000581 --> |
|---|---|---|---|
| NCGS | All registered contract families | GOVERNS | Proposed scope only; NCGS is not owner-approved or ACTIVE.  <!-- NCGS-ID: NCGS-000582 --> |
| NAGAPLAS-PRODUCT-120 | F001-F120 registry entries | Declared scope coverage (not an inter-contract edge) | The product contract explicitly binds requirements to canonical F001-F120 IDs; this does not create 120 separate child contract files.  <!-- NCGS-ID: NCGS-000583 --> |
| NAGAPLAS-PRODUCT-120 | AI Copilot functions F097-F103 and F109 | Candidate REFINES / INTERFACES_WITH | Function scope is stated in the AI source, but exact parent requirement IDs and formal relation records remain to be added.  <!-- NCGS-ID: NCGS-000584 --> |
| SEC-001 | Applicable product, architecture, interface, data and delivery contracts | Candidate CONSTRAINS | Broad cross-cutting scope is stated in SEC-001; exact per-contract applicability and relation records remain to be registered.  <!-- NCGS-ID: NCGS-000585 --> |
| ADR-006 | Product / geometry / topology scope | Candidate architecture refinement | Exact parent requirement IDs and function mappings are not established in the inspected ADR-006 contract. Do not invent them.  <!-- NCGS-ID: NCGS-000586 --> |

<!-- NCGS-ID: NCGS-000587 -->
All candidate relationships other than those explicitly described as established in source text MUST remain `PROPOSED_RELATIONSHIP` or `OWNER_CONFIRMATION_REQUIRED` until exact requirement IDs, revisions, rationale, owners and exit conditions are recorded. The tree is a classification view, not proof that every parent-child edge has passed graph validation.

### 26.5 Missing contract families and coverage gaps [NCGS-000588]

<!-- NCGS-ID: NCGS-000589 -->
The following packages were not found in any of the five branch trees inspected:

- separate contracts for individual functions F001-F120; <!-- NCGS-ID: NCGS-000590 -->
- roadmap-stage or work-package contracts; <!-- NCGS-ID: NCGS-000591 -->
- subsystem/component contracts other than the AI interop protocol wrapper; <!-- NCGS-ID: NCGS-000592 -->
- standalone geometry/numerical contracts separate from ADR-006; <!-- NCGS-ID: NCGS-000593 -->
- project-file, serialization, persistence, migration and recovery contracts; <!-- NCGS-ID: NCGS-000594 -->
- standalone verification, test-oracle or quality contracts; <!-- NCGS-ID: NCGS-000595 -->
- performance/reliability contracts; <!-- NCGS-ID: NCGS-000596 -->
- build, release, delivery and compatibility contracts. <!-- NCGS-ID: NCGS-000597 -->

<!-- NCGS-ID: NCGS-000598 -->
This is an inventory finding, not a declaration that these subjects are unnecessary. They remain unregistered or not yet authored. The Product Requirements Contract explicitly requires detailed per-function contracts; the absence of those files is therefore a visible coverage gap, not permission to assume that the parent catalog fully specifies all 120 functions.

### 26.6 Supporting artifacts are not separate contracts [NCGS-000599]

<!-- NCGS-ID: NCGS-000600 -->
The following artifact types are included in the tree for traceability but MUST NOT be counted as independent contracts unless separately registered with their own contract ID and lifecycle:

- NCGS templates, schemas, tests and CI workflow; <!-- NCGS-ID: NCGS-000601 -->
- Product F001-F120 JSON and CSV source snapshot; <!-- NCGS-ID: NCGS-000602 -->
- AI Interop source JSON; <!-- NCGS-ID: NCGS-000603 -->
- ADR-006 source working copy, manifest, prior candidate revisions, research reports and test evidence; <!-- NCGS-ID: NCGS-000604 -->
- SEC-001 prior revision snapshots. <!-- NCGS-ID: NCGS-000605 -->

<!-- NCGS-ID: NCGS-000606 -->
Research reports and test evidence may support a contract requirement through `INFORMS` or `VERIFIES` relations. Their existence does not create a normative requirement or prove implementation conformance by itself.

### 26.7 Registry implementation boundary [NCGS-000607]

<!-- NCGS-ID: NCGS-000608 -->
This Rev0.3.0 tree is an initial observed inventory snapshot embedded in the governance contract. It is **not** the canonical generated contract index required by Rev0.2 §24.2.

<!-- NCGS-ID: NCGS-000609 -->
The following prerequisites remain open before the generated registry can be called operational:

1. create and validate a metadata sidecar for each registered contract revision using `contract-record.schema.json`; <!-- NCGS-ID: NCGS-000610 -->
2. create immutable lifecycle transition events and establish trusted approval/actor records; <!-- NCGS-ID: NCGS-000611 -->
3. compute and verify `spec_hash` and `meta_hash` for every registered normative artifact; <!-- NCGS-ID: NCGS-000612 -->
4. resolve missing/ambiguous contract IDs and canonical locations; <!-- NCGS-ID: NCGS-000613 -->
5. implement deterministic registry generation from metadata and event records; <!-- NCGS-ID: NCGS-000614 -->
6. validate typed relationships, target revisions, unresolved conflicts and graph integrity; <!-- NCGS-ID: NCGS-000615 -->
7. generate and validate a baseline manifest under the deterministic rules in §24.6. <!-- NCGS-ID: NCGS-000616 -->

<!-- NCGS-ID: NCGS-000617 -->
Until those prerequisites are completed, this appendix is the authoritative *observed inventory snapshot for this revision only*, while the canonical generated registry remains `NOT IMPLEMENTED / NOT VERIFIED`. Do not claim NCGS-AC-001, AC-002, AC-004, AC-005 or AC-018 has passed on the strength of this table.

### 26.8 Required workflow for creating and registering a new contract [NCGS-000618]

<!-- NCGS-ID: NCGS-000619 -->
A new contract MUST be registered before it is treated as part of the normative contract system:

1. **Check for an existing owner.** Search the current register and repository for an existing contract that already owns the requirement. Extend that contract unless a materially distinct ownership, interface, risk, lifecycle, verification or change boundary is independently governable. Record the boundary, supporting evidence, why extension is insufficient, expected benefit and maintenance cost, and impacts on hierarchy, approvals, tests, evidence and change control. Length or cosmetic organization alone is not materiality. <!-- NCGS-ID: NCGS-000620 -->
2. **Reserve identity.** Assign one stable Contract ID, short name, primary subject family, applicable subject-family set, refinement-level set and derived cross-cutting flag. Check for collisions and validate the complete tuple. Do not infer IDs from folder names. <!-- NCGS-ID: NCGS-000621 -->
3. **Declare scope and authority.** Name the accountable owner, source artifacts, exact parent requirement IDs, out-of-scope topics and approval authority. <!-- NCGS-ID: NCGS-000622 -->
4. **Create the package.** Create `contracts/<CONTRACT-ID>/` with a normative document, README, immutable source snapshots, schemas, tests, evidence and records as applicable. Start from the current NCGS template. <!-- NCGS-ID: NCGS-000623 -->
5. **Write traceable requirements.** Give each requirement a stable ID, normative strength, source, rationale, applicability and verification/acceptance method. Keep unknowns and conflicts explicit. <!-- NCGS-ID: NCGS-000624 -->
6. **Register typed relationships.** Use the relation types in §6 and distinguish contract relations from dependency types. Identify exact target revisions and exit conditions. Do not create speculative hard prerequisites. <!-- NCGS-ID: NCGS-000625 -->
7. **Create metadata and lifecycle records.** Add a schema-valid metadata sidecar, calculate hashes under §24, and append the initial lifecycle event. Missing identity, provenance or actor data blocks registration as a conformant record. <!-- NCGS-ID: NCGS-000626 -->
8. **Validate the package.** Run schema, link, graph, provenance and document-structure checks. Preserve exact commands, exit codes, stdout, stderr and artifact identities. <!-- NCGS-ID: NCGS-000627 -->
9. **Review and submit.** Open a Draft PR with source provenance, change-impact analysis, test evidence, unresolved issues and the exact proposed revision. <!-- NCGS-ID: NCGS-000628 -->
10. **Obtain owner decision.** Only an explicit owner approval bound to the exact revision and `spec_hash` can move a contract to APPROVED. Implementation authorization, verification, integration, delivery and owner acceptance remain separate decisions. <!-- NCGS-ID: NCGS-000629 -->

<!-- NCGS-ID: NCGS-000630 -->
A PR, commit, generated document, green CI run or assistant statement is not approval. A new contract MUST NOT silently alter an existing contract's requirements or lifecycle state.

## 27. Rev0.3.2 revision identity and external lifecycle record [NCGS-000631]

| Field | Value  <!-- NCGS-ID: NCGS-000632 --> |
|---|---|
| Revision | 0.3.2  <!-- NCGS-ID: NCGS-000633 --> |
| Predecessor revision | 0.3.1  <!-- NCGS-ID: NCGS-000634 --> |
| Predecessor source blob | 3d11af10bd26cc26ca5cd3a1fe55aee54f1a9c7c  <!-- NCGS-ID: NCGS-000635 --> |
| Current lifecycle state | NOT EMBEDDED IN THIS FILE  <!-- NCGS-ID: NCGS-000636 --> |
| Current approval decision | NOT EMBEDDED IN THIS FILE  <!-- NCGS-ID: NCGS-000637 --> |
| Metadata record location | contracts/NCGS/NAGAPLAS-CGF-001.meta.json  <!-- NCGS-ID: NCGS-000638 --> |
| Lifecycle event location | contracts/NCGS/events/  <!-- NCGS-ID: NCGS-000639 --> |
| Lifecycle authority | Validated metadata projection plus append-only transition-event chain under §24.3 and §24.4  <!-- NCGS-ID: NCGS-000640 --> |

<!-- NCGS-ID: NCGS-000641 -->
This section is a static pointer, not a lifecycle or approval record. The current state MUST be derived from the exact external records and MUST NOT be copied into this Markdown. If the metadata record or event chain is missing, invalid, stale or unverifiable, the contract MUST NOT be treated as APPROVED or ACTIVE. Historical approval records in prior revision sections are immutable historical snapshots and MUST NOT be edited to reflect current state.

## 28. Rev0.3.1 corrective normative amendments [NCGS-000642]

### 28.1 Clarification to §24.3: initialization and rejected-transition events [NCGS-000643]

<!-- NCGS-ID: NCGS-000644 -->
The transition-event schema and semantic validator MUST enforce the complete allowed tuple (from_state, event_type, to_state) defined by the §24.3 transition table. A record with any other tuple MUST be rejected before it can enter the authoritative event chain. Schema validation and semantic validation are separate controls; passing JSON Schema does not prove actor authority, conflict status, event-chain integrity or cross-contract guards.

<!-- NCGS-ID: NCGS-000645 -->
The event types INITIALIZE and TRANSITION_REJECTED have the following semantics:

- INITIALIZE is the first event for a contract lifecycle. It MUST have sequence 1, from_state null, to_state DRAFT and previous_event_hash null. It MUST identify an actor with recorded authority to create the contract record. INITIALIZE creates only the DRAFT lifecycle record; it MUST NOT imply PROPOSED, APPROVED, ACTIVE, implementation authorization or owner acceptance. <!-- NCGS-ID: NCGS-000646 -->
- TRANSITION_REJECTED records an attempted transition that failed validation. It MUST be append-only, identify the unchanged current state in both from_state and to_state, include a non-empty reason and link to the previous event hash. It increments the event sequence but MUST NOT mutate the lifecycle-state projection or satisfy any successful transition guard. <!-- NCGS-ID: NCGS-000647 -->
- Every successful transition MUST match exactly one row in the transition table. The validator MUST reject unknown event types, illegal source/event/target combinations, invalid sequence/hash linkage and failed authorization or transition guards. <!-- NCGS-ID: NCGS-000648 -->
- A failed transition MUST NOT mutate the current lifecycle state. If the attempt is retained as TRANSITION_REJECTED, it is an audit event only and not a lifecycle transition. <!-- NCGS-ID: NCGS-000649 -->

### 28.2 Clarification to §24.4: immutable normative identity [NCGS-000650]

<!-- NCGS-ID: NCGS-000651 -->
The normative Markdown MUST NOT contain a mutable current lifecycle state, approval state, generated timestamp or current decision outcome. A static statement identifying the external metadata/event-record locations is permitted. The current lifecycle/approval state MUST exist only in the validated metadata projection and append-only decision/transition records.

<!-- NCGS-ID: NCGS-000652 -->
A lifecycle-only change MUST update the external metadata/event records and MUST NOT modify the normative Markdown bytes or spec_hash. A change to normative text MUST create a new controlled revision and a new spec_hash. A stale status field MUST NOT be retained in the Markdown as a substitute for missing external records.

### 28.3 Clarification to §27: approval evidence is external [NCGS-000653]

<!-- NCGS-ID: NCGS-000654 -->
The current approval record MUST be a separate immutable decision artifact bound to contract_id, exact revision and spec_hash. The transition event that records approval MUST reference that decision artifact. The normative Markdown MUST NOT be edited to change PENDING to APPROVED or to add a mutable current approval timestamp. The absence of a valid external approval decision means no approval is established.

### 28.4 Refinement to NCGS-AC-016 [NCGS-000655]

<!-- NCGS-ID: NCGS-000656 -->
NCGS-AC-016 includes exhaustive validation of the complete state/event/target matrix, initialization semantics, rejected-transition state preservation, required transition guards and append-only event-chain integrity. Positive and negative fixtures MUST cover every defined transition and every forbidden state/event/target combination. The criterion remains NOT EXECUTED until the complete validator and event-chain evidence are retained.

### 28.5 Evidence and implementation boundary [NCGS-000657]

<!-- NCGS-ID: NCGS-000658 -->
The research candidate schema and independent oracle are supporting research artifacts. Their local test results do not by themselves establish full NCGS-AC-016 conformance. The canonical event-chain verifier, trusted actor/authority registry, event-hash verifier, graph validator and persistent append-only storage remain separate acceptance obligations. No lifecycle state or owner approval is inferred by this amendment.

### 28.6 Revision provenance [NCGS-000659]

<!-- NCGS-ID: NCGS-000660 -->
Rev0.3.1 is a corrective revision of Rev0.3.0. The predecessor bytes remain preserved in Git history under blob f57473e73ec14195c8fb7b674033590f75fcf404. This amendment removes mutable current status from the normative Markdown, defines the two schema-visible lifecycle event types and requires the complete transition relation to be enforced. It does not approve NCGS or activate the contract.


## 29. Rev0.3.2 corrective normative amendment [NCGS-000661]

### 29.1 Amendment to §9: document control and mutable workflow state [NCGS-000662]

<!-- NCGS-ID: NCGS-000663 -->
Replace item 1 in §9, "Document control", with:

1. **Document identity:** stable contract ID, title, revision, accountable owner role and canonical location. Current lifecycle state, approval decision, reviewer assignments, current review outcome and generated timestamps MUST be maintained only in validated metadata and append-only records; they MUST NOT be embedded as mutable fields in normative Markdown. Static historical dates MAY be included only when they are immutable properties of that revision and are not represented as a current generated timestamp. Each contract MUST provide a static pointer to the authoritative metadata and lifecycle-record locations. <!-- NCGS-ID: NCGS-000664 -->

<!-- NCGS-ID: NCGS-000665 -->
This amendment reconciles §9 with §24.4 and §28.2. A contract's current lifecycle or approval state MUST NOT be inferred from a status label in its normative Markdown. Missing, invalid or unverifiable external records MUST NOT be replaced by a Markdown status field. Reviewer identities, review assignments, findings and decisions belong in the applicable review/attestation records.

### 29.2 Revision provenance [NCGS-000666]

<!-- NCGS-ID: NCGS-000667 -->
Rev0.3.2 is a corrective clarification of Rev0.3.1. Its predecessor bytes remain preserved in Git history under blob `3d11af10bd26cc26ca5cd3a1fe55aee54f1a9c7c`. This amendment resolves the conflict between the generic document-control checklist in §9 and the immutable normative identity rules in §24.4 and §28.2. It does not establish an approval decision, activate NCGS or authorize implementation.


## 30. Rev0.4.0 proposed amendment — exhaustive object identity and status registry [NCGS-000668]

### 30.1 Purpose and scope [NCGS-000669]

<!-- NCGS-ID: NCGS-000670 -->
This proposal assigns one stable object identifier to every independently addressable Markdown object in this revision: document and section headings, prose blocks, normative principles, list items, taxonomy entries, table rows, acceptance criteria, amendment records and fenced source/example blocks. The existing NCGS aliases CG-01 through CG-10 and NCGS-AC-001 through NCGS-AC-022 remain unchanged and are stored in `legacy_ids` and the legacy alias index. Current external contract, function, architecture-decision, requirement and lifecycle identifiers are not legacy aliases; they are stored as typed `external_references`. The machine-readable registry is `contracts/NCGS/registry/NCGS_ID_Registry_Rev0.4.0.json`.

### 30.2 Identifier rules [NCGS-000671]

1. The identifier namespace is `NCGS-` followed by a six-digit, zero-padded sequence beginning at 1. Identifiers are opaque, globally unique within NCGS, immutable and never reused. <!-- NCGS-ID: NCGS-000672 -->
2. IDs are assigned in physical source order within each Owner-authorized allocation batch. Every batch MUST be bound to the exact source contract blob and an Owner decision, and MUST record its batch ID, allocated contiguous range, source-order list, authorizing decision, allocator and introducing commit. The next batch MUST reserve a non-overlapping contiguous range beginning at the next unused global ID. Within a batch, IDs MUST increase in physical source order. A later-discovered object inserted before existing source objects MUST receive an ID from a later batch and MUST NOT renumber existing IDs. Concurrent allocations MUST be serialized by an atomic reservation against the current high-water mark; overlapping reservations MUST fail closed. Ambiguous object boundaries or identity collisions MUST stop allocation pending reconciliation. Splits MUST create new child IDs while preserving the predecessor as a retired/redirected record; merges MUST preserve predecessor IDs as aliases or supersession links. Historical allocations that cannot be proven to satisfy source order MUST be marked UNPROVEN and MUST NOT be retroactively partitioned into fictional batches. The registry is sorted by numeric identifier; parent-child relationships are explicit and MUST NOT be inferred from lexical order or visual indentation. <!-- NCGS-ID: NCGS-000673 -->
3. Every object MUST have exactly one primary object ID and exactly one parent ID, except the document root. Only preserved NCGS aliases belong in `legacy_ids`; external contract, function, architecture-decision, requirement and lifecycle identifiers MUST be represented in typed `external_references` and MUST NOT be counted as legacy aliases. Existing domain-specific IDs remain unchanged and MUST NOT be renumbered. <!-- NCGS-ID: NCGS-000674 -->
4. An object split creates new child IDs and preserves the original ID as a retired/redirected parent record. An object merge preserves all predecessor IDs as aliases or supersession links. IDs MUST NOT be recycled after deletion or supersession. <!-- NCGS-ID: NCGS-000675 -->
5. The inline HTML comment or heading suffix is the in-document identity marker. The registry is the machine-readable index. Text similarity, line number, filename or table position MUST NOT be used as the identity key. <!-- NCGS-ID: NCGS-000676 -->
6. IDs inside examples, code blocks and historical snapshots identify the enclosing source block unless a separate extracted registry object is explicitly created. Example identifiers MUST NOT be mistaken for live normative identifiers. <!-- NCGS-ID: NCGS-000677 -->

### 30.3 Mandatory per-ID status record [NCGS-000678]

<!-- NCGS-ID: NCGS-000679 -->
Every registry entry MUST carry a status object and a `status_applicability` object with exactly the same ten dimension keys. Applicability values are `APPLICABLE`, `NOT_APPLICABLE` or `UNASSESSED`. `NOT_APPLICABLE` requires a field-specific rationale and the corresponding status value MUST be `NOT_APPLICABLE`; `UNASSESSED` MUST NOT be interpreted as `NOT_APPLICABLE`. The initial Rev0.4.0 proposal uses the following conservative values:

- `record_status`: `REGISTERED` means only that the object has an assigned registry entry. <!-- NCGS-ID: NCGS-000680 -->
- `content_status`: `PRESENT` means the source object exists in this candidate revision. <!-- NCGS-ID: NCGS-000681 -->
- `semantic_status`: `NOT_ASSESSED` until its meaning, atomicity, clarity and consistency have been reviewed. <!-- NCGS-ID: NCGS-000682 -->
- `review_status`: `NOT_REVIEWED` until a recorded reviewer decision exists. <!-- NCGS-ID: NCGS-000683 -->
- `verification_status`: `NOT_EXECUTED` for existing NCGS acceptance criteria and `NOT_ASSESSED` for other objects until a defined check is executed. <!-- NCGS-ID: NCGS-000684 -->
- `approval_status`: `NOT_ESTABLISHED` unless an authorized owner decision is bound to the exact object ID, revision and content identity. <!-- NCGS-ID: NCGS-000685 -->
- `implementation_status`, `integration_status` and `delivery_status`: allowed values are field-specific as defined in §8.2. Each dimension's applicability MUST be explicitly assessed per object; until then the registry MUST record `UNASSESSED` applicability and a non-assertive `NOT_ASSESSED` state. <!-- NCGS-ID: NCGS-000686 -->
- `owner_acceptance_status`: `PENDING` until the owner records an explicit decision; `NOT_APPLICABLE` requires a field-specific rationale. <!-- NCGS-ID: NCGS-000687 -->

<!-- NCGS-ID: NCGS-000688 -->
A status value MUST be changed only by an authorized, provenance-bearing status event. A registry snapshot is not an approval, lifecycle metadata sidecar, event chain, verification report or owner acceptance record. Missing status evidence MUST remain visible and MUST NOT be converted to PASS, APPROVED, ACTIVE or ACCEPTED.

### 30.4 Parent-child ordering and category/function coverage [NCGS-000689]

<!-- NCGS-ID: NCGS-000690 -->
The registry MUST represent the complete hierarchy as explicit `parent_id` edges. It MUST include all taxonomy values, refinement levels, relationship types, dependency types, lifecycle states, execution/evidence states, roles, acceptance criteria, amendment clauses and every other independently addressable list/table item. Function identifiers already defined by the canonical F001-F120 registry remain external domain IDs; NCGS records references to them and MUST NOT fabricate 120 function definitions or child contracts inside this meta-contract. For CODE_TREE_NODE objects, branch glyphs and indentation define hierarchy; a wrapped physical continuation line is not an independent sibling. Each continuation line MUST retain its immutable NCGS ID, set `continuation_of` to the first line of the logical node, and set `parent_id` to that first line. The first line's `parent_id` remains the logical node's parent. In this source tree, NCGS-000748 is a child of NCGS-000747; NCGS-000749 and NCGS-000750 are continuation lines of NCGS-000748.

### 30.5 Status authority and lifecycle separation [NCGS-000691]

<!-- NCGS-ID: NCGS-000692 -->
The per-object status registry is an inventory and review-control artifact only. The contract lifecycle and approval state remain governed by the external metadata projection and append-only lifecycle/decision records required by §§24 and 27. The absence of those records means approval and activation are NOT ESTABLISHED. This amendment does not approve NCGS, authorize implementation, change the frozen function registry or establish owner acceptance.

### 30.6 Revision provenance and acceptance gate [NCGS-000693]

<!-- NCGS-ID: NCGS-000694 -->
Rev0.4.0 is a proposed identity-normalization revision based on Rev0.3.2. The Rev0.3.2 source bytes remain preserved at their original path and Git history. Before Rev0.4.0 can be considered conformant, the registry MUST pass uniqueness, completeness, parent-edge, alias-preservation, deterministic-ordering, status-schema and source-to-registry reconciliation checks. All such checks remain NOT EXECUTED until their exact commands, outputs, source SHA and retained evidence are recorded. Owner approval and lifecycle activation remain separate gates.
