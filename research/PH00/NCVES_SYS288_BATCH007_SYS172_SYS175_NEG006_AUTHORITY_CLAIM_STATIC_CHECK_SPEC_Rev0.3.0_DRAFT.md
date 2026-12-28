# NCVES SYS-175 / NEG-006 — Documentary Authority-Claim Static Check

**Artifact ID:** NCVES-RES-SYS288-B007-NEG006-STATIC-CHECK-001  
**Revision:** Rev0.3.0 DRAFT  
**Date:** 2026-12-28  
**Status:** ENGINEERING DESIGN / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Primary source:** NCVES Universal System Contract Rev0.3.0, SYS-175 (DRAFT / OWNER REVIEW REQUIRED)  
**Related finding:** F-B007-ARC-004 (OPEN)  
**Related source candidate:** Boundary Data Authority Negative Test Candidates Rev0.1.0, row `NEG-006` (PROPOSED_NOT_EXECUTED)

## 1. Objective and boundary

Define a documentary/static validation that detects whether the authority documentation for a bounded data scope is present and internally contradictory.

The check has four independent questions:

1. Is the in-scope data universe explicitly bounded and covered by an authority map?
2. Are two or more simultaneously accepted claims assigning authoritative ownership to the same data scope?
3. Are unresolved, proposed, inferred, missing or otherwise unaccepted assignments explicitly retained as UNKNOWN rather than silently promoted?
4. Are logical authority claims kept separate from physical write handlers, transaction mechanics and runtime conflict resolution?

This is a document/register consistency check. It is not a runtime test, write-path discovery tool, authorization test, concurrency test, transaction test, or implementation acceptance.

## 2. Source basis and interpretation limits

### 2.1 Direct requirement

SYS-175 states: “The architecture MUST identify authoritative data ownership and prevent conflicting sources of truth.”

The clause supports identifying authoritative data ownership and preventing conflicting sources of truth. It does not itself specify:
- a canonical authority-register schema;
- a complete entity/field denominator;
- an owner-ID taxonomy;
- the lifecycle vocabulary or temporal validity rules for authority claims;
- whether aggregate-level ownership automatically applies to every child field;
- physical writer cardinality;
- transaction/isolation semantics;
- a runtime conflict response, quarantine mechanism, adjudicator or recovery algorithm.

Those details remain design dependencies, not silently assumed rules.

### 2.2 Supporting design sources

- Conceptual Data Model Rev0.1.0 §2 lists conceptual aggregates/records; §7 states the logical source of truth is the authoritative record/event set and projections are derived.
- Conceptual Data Model §7 requires each projection to identify input watermark, schema version, calculation version and generation time.
- Lifecycle and State Machine Rev0.1.0 §§5 and 7 require projection mismatch to block report publication and keep UNKNOWN/BLOCKED/DISPUTED visible.
- Write Authority and Transaction Assessment Rev0.1.0 §§3–5 explicitly records that no entity-to-module ownership map, complete write-command catalogue, per-entity transaction map or conflict semantics are established.
- The 35-row Aggregate/Entity/Field Responsibility Map and its claim-classification companion classify all candidate affinities as unaccepted; candidate affinity is not authority.

All supporting architecture documents are DRAFT / OWNER REVIEW REQUIRED and have no normative effect.

## 3. Terminology

- **Data scope:** A precisely identified logical entity, record, aggregate, or explicitly identified field/property scope.
- **Authority claim:** A versioned documentary assertion that a named logical authority is responsible for authoritative truth for a stated data scope.
- **Accepted claim:** A claim whose acceptance is evidenced by an explicit authorized decision against the exact claim revision. A label, inferred affinity, draft row or self-asserted status is insufficient.
- **Active/simultaneous:** Claims treated as concurrently effective within the same explicitly pinned assessment snapshot. Because SYS-175 does not define claim validity intervals or lifecycle vocabulary, temporal activity cannot be inferred from dates alone.
- **Physical writer:** A code path, handler, process, service or storage principal capable of performing a write. This is not synonymous with logical authoritative ownership.
- **Unresolved assignment:** A scope for which the authority, claim status, scope boundary, decision evidence or effective state is not established.

## 4. Inputs and evidence envelope

The validator may run only against a pinned documentary snapshot. The proposed input envelope is a design aid, not an approved canonical schema.

| Input | Minimum evidence | If absent |
|---|---|---|
| Scope inventory | Exact revision and explicit inclusion/exclusion rules for the in-scope entities/fields | DENOMINATOR_UNKNOWN; completeness cannot pass |
| Authority-claim register | Exact revision and immutable claim identifiers | MAP_NOT_VERIFIABLE |
| Scope identity | Stable entity identity plus field selector where applicable | SCOPE_UNKNOWN |
| Claimant identity | Explicit logical authority identity, not a guessed module affinity | OWNER_UNKNOWN |
| Claim disposition | Explicit accepted/unaccepted state tied to an authorized decision and exact revision | ACCEPTANCE_UNKNOWN |
| Decision evidence | Exact decision revision bound to the exact claim revision, with independently verifiable decision-authority evidence and scope | ACCEPTANCE_UNKNOWN; do not count as accepted |
| Snapshot context | Pinned register revisions and assessment timestamp/snapshot identity | SIMULTANEITY_UNKNOWN |
| Write-path inventory (separate) | Independently enumerated paths and source commit, if available | PHYSICAL_WRITERS_UNKNOWN; does not invalidate the documentary ownership check |

Do not invent values to fill missing columns. Missing evidence is reported as UNKNOWN or BLOCKED with the missing item identified.

### 4.1. Synthetic fixture serialization and precondition declarations

The companion CSV is a synthetic design-fixture format only. It is not the production authority-register schema and does not define canonical NCVES identity or Owner authority.

- scope_inventory is a semicolon-separated list of fixture scope tokens.
- claim_rows is a semicolon-separated list of claims. Each claim has six pipe-separated fields in this order: claim_id@revision | scope_key | logical_authority_id | disposition | decision_id@revision | snapshot_id.
- Semicolon and pipe are reserved delimiters in this fixture notation. They are not valid inside a token. The fixture format currently defines no escape syntax.
- NO_DECISION, NO_SNAPSHOT and UNKNOWN are explicit fixture sentinels, not identifiers.
- fixture_precondition_declaration states test-only preconditions needed to interpret an expected result. It is a declaration, not independent oracle execution or proof. AUTHORIZED_FOR_FIXTURE is a synthetic assumption only; it does not identify or approve any real NCVES Owner, module, role or authority.
- physical_writer_fixture_only is a separate synthetic field; its contents are not logical authority claims or implementation evidence.

A future executable harness must obtain and verify expected preconditions from a separately controlled oracle source. Keeping a declaration in this CSV does not establish oracle independence or execution.

### 4.2. Required cells and explicit absence sentinels

For this synthetic fixture format, the CSV header has exactly nine columns in the declared order and every data row MUST contain all nine cells. An empty cell is invalid; the format does not use empty strings to mean absent, unknown or not applicable. The parser MUST preserve token text exactly and MUST NOT silently trim, case-fold or normalize tokens.

Use explicit sentinels instead of empty cells:
- ABSENT: the scope inventory or claim register is absent.
- UNKNOWN: the value exists as a question but is not established (for example, claim identity, scope, authority or disposition).
- NO_DECISION: no decision reference is available.
- NO_SNAPSHOT: no snapshot reference is available.
- NO_PRECONDITION_DECLARED: the fixture declares no test preconditions; it is not evidence of acceptance.
- NOT_PROVIDED: no physical-writer fixture observation is supplied.

Every claim tuple still has six non-empty fields. If a field's value is unknown, use UNKNOWN where applicable; use NO_DECISION and NO_SNAPSHOT for their respective fields. Empty tuple tokens, empty CSV cells, missing columns and extra columns are parse errors. The sentinels are fixture-format tokens only and do not define production data semantics.

## 5. Scope identity and comparison rules

### 5.1 Exact scope key

For the first static-check revision, exact equality is the only automatically decidable conflict key:

`scope_key = (canonical_entity_id, canonical_field_selector)`

- An entity-wide claim and a field-specific claim are not automatically treated as equivalent.
- Two field claims are not conflicting merely because they belong to the same entity.
- Field-path normalization is allowed only where an approved schema defines it.
- Display-name similarity, natural-language overlap or candidate responsibility labels are not identity evidence.

### 5.2 Non-exact overlap

If two scopes may overlap but the relationship cannot be proven from an approved schema (for example, aggregate-wide scope versus a child field), return `OVERLAP_REVIEW / UNKNOWN`. Do not infer inheritance, precedence, delegation or exclusive sub-scope rules.

### 5.3 Claim status

Only claims with all of the following evidence may participate in the conflict count: (a) exact claim revision is pinned; (b) a decision revision is explicitly bound to that exact claim revision; (c) decision authority is independently established for the assessed scope; and (d) simultaneous effectiveness is established in the same pinned snapshot.

- A literal ACCEPTED token or decision ID in claim_rows is not, by itself, evidence that the claim was validly accepted.
- Proposed, draft, inferred, candidate or pending claims are not counted as accepted. Explicitly rejected status may be used only if the governing lifecycle vocabulary and decision evidence establish it; otherwise preserve UNKNOWN.
- Missing, ambiguous, mismatched or unverified decision binding/authority yields ACCEPTANCE_UNKNOWN and NOT_COUNTED_AS_ACCEPTED. This does not mean the claim was rejected.
- Missing or mismatched snapshot evidence yields SIMULTANEITY_UNKNOWN; do not count the pair as a simultaneous conflict.
- Multiple accepted claims from the same logical authority are a duplicate/record-quality condition only when both exact claim revisions are independently shown as accepted for the same scope/snapshot.
- Two distinct accepted logical authorities for the same exact scope and snapshot constitute a documentary conflict.

## 6. Static validation rules

| Rule ID | Rule | Pass condition | Failure / uncertainty disposition |
|---|---|---|---|
| DAC-01 | Bounded denominator | Scope inventory is pinned and inclusion/exclusion rules are explicit | DENOMINATOR_UNKNOWN |
| DAC-02 | Scope coverage | Every in-scope scope has an explicit claim row or an explicit unresolved/UNKNOWN disposition | MAP_INCOMPLETE; do not infer owner |
| DAC-03 | Claim evidence | Each claim counted as accepted links to a decision revision bound to the exact claim revision, with independently established decision authority | ACCEPTANCE_UNKNOWN; NOT_COUNTED_AS_ACCEPTED |
| DAC-04 | Exact-scope conflict | No two distinct logical authorities have independently evidenced accepted claims for the same exact scope key in the same pinned snapshot | CONFLICT if found; otherwise SIMULTANEITY_UNKNOWN or ACCEPTANCE_UNKNOWN where prerequisites are missing |
| DAC-05 | Scope overlap | Non-identical possibly overlapping scopes have an approved schema/precedence rule, or remain explicitly unresolved | OVERLAP_REVIEW / UNKNOWN |
| DAC-06 | Unknown preservation | Missing owner, scope, status, decision or temporal state remains explicitly UNKNOWN | FAIL if unknown is silently promoted to accepted |
| DAC-07 | Projection separation | Projection/report/cache claims do not become authoritative merely by being present; projection lineage is identified where in scope | PROJECTION_AUTHORITY_REVIEW |
| DAC-08 | Authority/writer separation | Logical authority result is reported separately from the physical write-path inventory | FAIL if one is used as a substitute for the other |

The checker produces separate outcomes for coverage, contradiction, unresolved scope and projection review. A single PASS flag must not hide UNKNOWN rows.

## 7. Expected result model

The output is a set of row-level dispositions plus a summary, not a single Boolean:

- `NO_CONFLICT_DETECTED_WITHIN_PINNED_SCOPE`: no exact-scope competing accepted authorities were found only when denominator, claim register, exact scope identities, acceptance evidence and common snapshot are sufficiently pinned and interpretable. If any claim remains acceptance- or simultaneity-UNKNOWN, report that UNKNOWN separately and do not present an unqualified no-conflict conclusion.
- `CONFLICTING_ACCEPTED_CLAIMS`: at least two distinct logical authorities have independently evidenced accepted claims for the same exact scope key in the same pinned snapshot.

A report may contain several dispositions simultaneously. “No conflict detected” must never be upgraded to “ownership verified” if coverage or acceptance remains UNKNOWN.

## 8. Required evidence output

Every run (when a real pinned register exists) should preserve:
1. exact repository, branch/ref, commit SHA and artifact blob SHAs;
2. scope-inventory revision and denominator/inclusion rules;
3. authority-register revision and exact claim rows;
4. claim-to-decision references and the evidence of acceptance;
5. canonical scope keys and the normalization/schema version;
6. row-level result, including all UNKNOWN/overlap rows;
7. conflict pairs with both claim IDs and their exact source locations;
8. separate physical-writer inventory reference/status, if available;
9. checker revision, run identity, timestamp, raw output and reviewer disposition.

A generated report cannot serve as its own independent oracle. The expected result must be derived from source/Owner-authorized claim evidence independently of the register under examination.

## 9. Synthetic falsification vectors

The companion CSV contains synthetic cases to challenge the decision rules. These are validator-design vectors only, not claims about current NCVES ownership and not executed software tests. Positive accepted-claim cases require test-only precondition declarations for exact decision-to-claim binding, decision authority and snapshot. Those declarations do not establish real-world authority or an independent Oracle.

Minimum cases include:
- no map / no denominator;
- one accepted claim for one exact scope;
- two distinct accepted authorities for one exact scope;
- two proposals with no acceptance decision;
- same authority duplicated for one exact scope;
- distinct field scopes on one entity;
- aggregate/field possible overlap without inheritance rule;
- missing owner identity;
- missing acceptance status or decision reference;
- projection described as an authoritative store;
- claim register snapshot missing;
- multiple physical write handlers with one logical authority claim (must not be classified as an ownership conflict solely from writer count).

## 10. Explicit non-goals and prohibited inferences

This check does **not**:
- assign an owner to any entity, aggregate or field;
- promote candidate responsibility affinities to authoritative ownership;
- assert that one module or one physical writer must exist;
- count handlers or infer the actual write path from module names;
- specify transaction boundaries, isolation, locking, atomicity, idempotency or concurrency behavior;
- specify fail-closed runtime behavior, quarantine, conflict adjudication, last-write-wins, compensation or recovery;
- prove that a repository or draft model is the deployed source of truth;
- close F-B007-ARC-004 or establish an Independent Oracle.

Multiple physical handlers may exist without multiple logical sources of truth; conversely, one physical handler does not by itself prove that authority is correctly assigned. These questions require separate implementation evidence and explicit architecture decisions.

## 11. Current application to available NCVES evidence

- SYS-175 is a draft source clause; it is sufficient to motivate this documentary consistency check, but not to define the missing claim schema or runtime conflict response.
- The 35-row conceptual map currently marks all 35 authority-owner statuses `NOT_ESTABLISHED`; its candidate affinities are explicitly not accepted assignments.
- No approved complete entity/field denominator or accepted authority-claim register was located in the inspected Batch007 source set.
- Therefore DAC-01 through DAC-04 cannot be run against a real approved authority map. Current result: `MAP_NOT_VERIFIABLE / OWNER_ASSIGNMENTS_UNKNOWN`.
- This is not evidence that two conflicting accepted claims currently exist. It is also not evidence that no such conflict exists.
- No implementation-backed independent write-path inventory or entity-level transaction map is established in the inspected evidence.

## 12. Identifier namespace note

The source candidate CSV uses local `test_candidate_id=NEG-006` for “Conflicting authority claims”. The separate Negative Oracle Decomposition Matrix Rev0.3.0 uses `negative_case_id=NEG-006` for the unrelated `OP-006 PinSourceRevisionToSession` case. These are different artifact-local identifier namespaces. They must not be joined by the bare token alone. References must include the artifact path and identifier column (or a later approved global ID). No renumbering or new global ID is introduced here.

## 13. Status and next dependencies

- Static-check design: Rev0.3.0 DRAFT / FIXTURE FORMAT CLARIFIED FOR REVIEW.
- Companion synthetic vectors: Rev0.4.0 DRAFT / NOT EXECUTED.
- Real authority-map validation: BLOCKED / MAP NOT ESTABLISHED.
- Independent Oracle: NOT ESTABLISHED.
- Independent Audit: NOT STARTED.
- F-B007-ARC-004: OPEN.
- Batch007: OPEN / INCOMPLETE_DRAFT.
- Normative changes, owner assignments, module IDs, WIs, Gates and ODR decisions: NONE.

Next evidence prerequisites: approved bounded data-scope inventory; Owner-authorized authority-claim schema/status vocabulary; accepted claims linked to exact decisions; separately enumerated write paths; explicit scope-overlap rules where needed.
