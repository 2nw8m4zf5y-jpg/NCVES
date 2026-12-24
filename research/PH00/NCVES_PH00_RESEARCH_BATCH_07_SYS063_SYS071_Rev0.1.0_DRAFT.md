# NCVES PH-00 Research Batch 07 — SYS-063 through SYS-071

**Document ID:** NCVES-PH00-RESEARCH-B07-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group07-sys063-sys071-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-063 through NCVES-SYS-071 (9 requirements)

## 1. Executive conclusion

This group defines stable identity, source-ID preservation, sidecar mapping, ID resolution, collision-safe assignment, lineage across split/merge/supersession/duplicate operations, import/export continuity, bidirectional traceability, and link-integrity diagnostics.

The central design rule is to separate **identifier**, **object identity**, **locator**, **external/source identifier**, and **current status**. An NCVES ID is a stable reference to a registry object. It is not the object's title, status, source URL, or access credential. A resolver may return current metadata and relation history, but changes to that metadata must not change the identifier itself.

Original source identifiers must be preserved as external metadata. NCVES IDs supplement them; they do not overwrite or impersonate them. Where a source has no reliable identifier, a sidecar/overlay registry can assign an NCVES ID while preserving the original source bytes and recording the exact source revision and location to which the mapping applies.

RFC 9562 describes UUID formats and discusses practical uniqueness, collision risk, local/global uniqueness and unguessability. It explicitly warns that UUIDs must not be treated as security capabilities. RFC 3986 distinguishes URI identifiers from locators and does not guarantee that a URI persists in identifying the same resource over time. Therefore neither a UUID nor a URI alone solves registry integrity, object resolution, source revision identity, or authorization.

Stable IDs must survive export/re-import. If preservation is impossible, an explicit, verifiable crosswalk must retain the old and new IDs, mapping direction/cardinality, source namespace, object/revision/location, relation history and conversion event. Bidirectional traceability means users and tools can navigate from source toward requirements/findings/evidence and back; it does not mean every directed relation becomes symmetric.

Cycle handling must be relation-specific. A cycle in a parent-child hierarchy or dependency relation may indicate an error; a cycle in cross-reference or mutual support relations may be legitimate. SYS-071 requires detection and reporting, but does not state that every cycle is invalid.

**Requirement-level preliminary verdicts**
- SYS-063: CONDITIONAL
- SYS-064: CONDITIONAL
- SYS-065: CONDITIONAL
- SYS-066: CONDITIONAL
- SYS-067: CONDITIONAL
- SYS-068: CONDITIONAL
- SYS-069: CONDITIONAL
- SYS-070: CONDITIONAL
- SYS-071: UNDERSPECIFIED

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §7.1 and §7.2.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-063–SYS-071.
- Research roadmap at Batch 06 intake, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, PH-03 work items.
- PH-00 research batches 01–06, retained in the source branch history.

### 2.2 Research method

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-03 work items for stable ID rules, no-ID source handling, split/merge/duplicate handling, traceability, roadmap identity and collision/round-trip tests;
- IETF RFC 9562 UUID specification and RFC 3986 URI syntax;
- W3C PROV-DM/PROV-O for identity, derivation and relation lineage;
- failure modes involving duplicate IDs, source-ID replacement, concurrent assignment, export/import drift, broken links and false cycle alarms.

External standards are design references. They do not select an NCVES ID scheme or require UUIDs, URIs, graph storage, or any particular registry implementation.

### 2.3 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/domain review.
- UNKNOWN: not established by the available source material.

No executable test or registry migration was run in this research batch.

## 3. Identifier and registry model

### 3.1 Separate identifiers from locators and mutable metadata

An identifier distinguishes an object within a declared scope. A locator describes where a resource can be accessed. A source ID is assigned by the source's own authority. An NCVES ID is assigned by NCVES. A title, display label, status, URL, or file path is mutable metadata and must not be used as the sole identity.

A stable NCVES ID should:
- be unique in a declared namespace;
- remain unchanged through title, status, location, and metadata edits;
- never be reassigned to a different object;
- resolve through a registry to the object and its current metadata;
- preserve historical status and relation events;
- remain separate from authorization credentials.

The resolver should expose current state while retaining history. An ID should not encode mutable status or mutable titles.

### 3.2 Source identifiers and NCVES identifiers

Preserve the source's original identifier exactly as observed, including its namespace and source context. The same apparent external ID may be reused by different publishers or in different datasets. Therefore an external identifier record should include:
- source/publisher namespace;
- original identifier value and syntax;
- source artifact/revision and source location;
- retrieval/acquisition event;
- whether the identifier is reliable, absent, malformed, or ambiguous.

An NCVES ID supplements this external identifier. It must not replace the original source ID in stored metadata or exports.

### 3.3 Sidecar/overlay registry for sources without IDs

A sidecar registry should map an NCVES ID to a stable source locator and source context without modifying the source. It should include:
- NCVES ID and namespace;
- source artifact/revision ID;
- source location/locator;
- source fingerprint or strongest available revision reference;
- source-unit type;
- creation event and actor;
- mapping status and history;
- predecessor/successor links where the mapping changes.

A location-only mapping can become stale when the source changes pagination or structure. Bind the mapping to the exact source revision and record re-mapping events.

### 3.4 Deterministic assignment and collision safety

“Deterministic where feasible” needs a defined boundary. Deterministic IDs require stable inputs, a namespace, and canonicalization rules. If the title, path, or source location changes, an ID derived directly from those mutable values may change or collide. Random/UUID-based assignment avoids some dependence on mutable content but requires collision checking and stable persistence.

RFC 9562 explains that UUIDs provide practical uniqueness under defined generation assumptions, not a mathematical guarantee of global uniqueness. It advises evaluating collision consequences and using appropriate randomness. It also states UUIDs must not be used as security capabilities. Therefore:
- enforce a unique database/registry constraint;
- check collisions on creation/import;
- use a declared namespace and generator/version;
- persist the assigned ID before downstream references are created;
- never rely on obscurity of an ID for access control;
- record collision/reconciliation events rather than silently overwriting.

### 3.5 ID resolution contract

An ID resolver should return, at minimum:
- object type and canonical object record;
- source artifact/revision and location where applicable;
- current lifecycle status;
- namespace and original/external identifiers;
- relation history and predecessor/successor links;
- creation and change events;
- tombstone/supersession state where the object is no longer current.

Resolution should distinguish:
- found/current;
- found/superseded;
- tombstoned/retired;
- unknown ID;
- ambiguous mapping;
- inaccessible due to permissions;
- registry unavailable.

Do not return “not found” when the actual condition is authorization denial or resolver failure; those are materially different outcomes.

### 3.6 Split, merge, supersession and duplicate lineage

Each operation should preserve old IDs and create explicit relation/event records:
- split: one predecessor to multiple successors, with mapping of source ranges/coverage;
- merge: multiple predecessors to one successor, retaining each predecessor and rationale;
- supersession: old object remains resolvable as superseded and points to replacement;
- duplicate resolution: both candidates remain historically visible; the resolution links canonical/duplicate records without erasing provenance.

The relation model must distinguish “same content,” “same meaning,” “overlapping scope,” “superseded by,” and “merged into.” These are not interchangeable.

### 3.7 Export/re-import and crosswalk

Export should preserve native NCVES IDs and original source IDs. If a target system cannot retain the NCVES ID, the export package must include a crosswalk with:
- source system/namespace and source ID;
- target system/namespace and target ID;
- mapping relation and cardinality;
- object type, revision and source location;
- export/import event IDs, times and actor/tool;
- crosswalk version and integrity digest;
- unresolved/ambiguous mapping states.

Round-trip validation must prove that IDs and relations resolve after import. A syntactically valid export is not enough if references point to different objects or lose relation history.

### 3.8 Bidirectional traceability

Bidirectional means a reviewer can traverse from each source item toward derived requirements, questions, findings, work items, scenarios, evidence, reviews and decisions, and can traverse back from each downstream object to its source basis. It does not mean the relation itself is symmetric or that every object must have every possible relation.

A traceability query should expose:
- forward and reverse paths;
- missing links and orphaned objects;
- relation type and status;
- provenance and creation/change events;
- path completeness and unresolved ambiguity.

### 3.9 Broken, orphaned, cyclic and ambiguous links

Define separate diagnostics:
- broken: endpoint ID cannot be resolved;
- orphaned: object has no required inbound/outbound traceability path;
- cyclic: a cycle exists in a relation family whose semantics require acyclicity, or is otherwise noteworthy;
- ambiguous: one reference resolves to multiple candidate objects or the relation target cannot be uniquely determined.

Cycle rules must be relation-specific. Parent-child, derives-from, supersedes, and dependency relations may require acyclicity; cross-reference and supports/challenges relations may legitimately contain cycles. The system should report the cycle and the relation rule used to classify it.

## 4. Requirement-by-requirement findings

### SYS-063 — Stable NCVES ID for every source-derived item and roadmap work item

**Declaration:** Every source-derived item and roadmap work item must receive a stable NCVES ID.

**Evidence:** Contract §7.1 states that IDs must be unique within a declared namespace, stable, non-reusable, collision-checked and resolvable; IDs must not encode mutable status or title. RFC 9562 provides a UUID identifier format and discusses collision considerations.

**Analysis:** Source-derived items and roadmap work items are distinct entity classes and need distinct identity namespaces or type constraints. An ID must persist even if title, status, location, or relationships change.

**Failure modes:** IDs derived from row number or title change on reorder/rename; work item and source item share an ID; a retired ID is reused; duplicate ingestion creates a second identity for the same object without resolution.

**Proposal:** Assign IDs at object creation, enforce uniqueness, retain a namespace/type marker, and store immutable ID assignment events. Do not encode mutable status/title.

**Preliminary verdict:** CONDITIONAL. The principle is clear, but namespace policy, ID format and collision-handling behavior remain proposed.

**Proposed verification:** Rename/reorder/status-change objects; ingest concurrently; retire and recreate similarly named objects; verify IDs remain stable, unique and non-reused.

### SYS-064 — Preserve original source identifiers as metadata

**Declaration:** Original source identifiers must be preserved as metadata and must not be replaced by NCVES IDs.

**Evidence:** Contract §7.1 separates NCVES namespaces and source IDs. RFC 3986 distinguishes identifiers from locators and allows URI schemes with different persistence characteristics.

**Analysis:** Source IDs carry source authority and interoperability meaning. An NCVES ID should not overwrite the source ID. If source identifiers are duplicated across namespaces, retain namespace context rather than assuming global uniqueness.

**Failure modes:** original clause number is replaced by an NCVES ID; source IDs from two publishers collide; exports contain only NCVES IDs and lose the external key; source ID is normalized destructively.

**Proposal:** Store external identifier value, namespace, source/revision, syntax and observed status alongside NCVES ID. Preserve the exact source form and any normalized lookup form separately.

**Preliminary verdict:** CONDITIONAL. The rule is clear, but namespace scoping and exact preservation/normalization rules need definition.

**Proposed verification:** Import sources with same identifier value from different namespaces and sources with punctuation/case variants; verify exact source IDs remain available and no collision is hidden.

### SYS-065 — Sidecar mapping when source has no reliable ID

**Declaration:** If the source has no reliable identifier, NCVES must use an overlay registry or sidecar mapping.

**Evidence:** RFC 3986 notes that URI schemes do not inherently guarantee persistence; PROV-DM supports entity identity and provenance; the contract's proposed SRC/REV/LOC/ITEM namespaces provide candidate NCVES identities.

**Analysis:** Sidecar mapping is appropriate when source content cannot be modified. However, the mapping must bind to a source revision and location; a page number alone can become unstable after pagination changes.

**Failure modes:** sidecar maps only to a URL; source changes and the mapping silently points elsewhere; two sidecar entries map to the same unit without duplicate resolution; mapping is stored only in a local export and lost.

**Proposal:** Store sidecar mappings in the canonical registry with source revision, location, fingerprint/reference, item type, creation event and history. Re-map through a controlled event after source change.

**Preliminary verdict:** CONDITIONAL. The approach is appropriate, but mapping granularity, persistence, collision handling and revision binding need specification.

**Proposed verification:** Assign IDs to a source without native IDs; change pagination/revision; export/re-import the sidecar; verify mappings remain resolvable and stale mappings are flagged.

### SYS-066 — ID resolution to object, source revision, location, type, status and relation history

**Declaration:** An ID must resolve to its object, source revision, location, type, status and relation history.

**Evidence:** RFC 3986 describes identifiers as distinguishing resources, while not guaranteeing access; PROV-DM supports provenance chains and relations among entities.

**Analysis:** ID resolution is a registry service contract, not simply a database lookup. The resolver must distinguish current object data from historical metadata and must report missing, superseded, ambiguous, inaccessible and unavailable states distinctly.

**Failure modes:** ID resolves to title only; current status is returned but history lost; resolver redirects a superseded ID without exposing predecessor; inaccessible object is reported as nonexistent; location points to a different revision.

**Proposal:** Define a versioned resolver response schema with canonical object, revision/location, type, current status, external IDs, relation history, events and resolution status.

**Preliminary verdict:** CONDITIONAL. Required response dimensions are clear, but resolver states, access-denial behavior, tombstones and historical resolution are unspecified.

**Proposed verification:** Resolve current, superseded, tombstoned, unknown, ambiguous, inaccessible and unavailable IDs; verify distinct truthful outcomes and preserved relation history.

### SYS-067 — Deterministic assignment where feasible and collision-safe under concurrency/re-ingestion

**Declaration:** ID assignment must be deterministic where feasible and collision-safe under concurrent or repeated ingestion.

**Evidence:** RFC 9562 discusses UUID versions, practical uniqueness, collision resistance, local/global uniqueness and generation considerations. It warns that UUIDs are not access-control capabilities.

**Analysis:** Determinism requires stable canonical input and namespace. Collision safety requires registry enforcement, not merely a generator's claimed uniqueness. Concurrent imports and retries must converge on one object or create explicit candidate duplicates, not silently fork identity.

**Failure modes:** two workers allocate the same ID; repeated ingestion creates duplicate items; deterministic input changes due to path normalization; a UUID is treated as secret access token; collision is resolved by overwriting an existing object.

**Proposal:** Define generator policy, namespace, canonicalization, database uniqueness constraints, idempotency key and collision-resolution event. Keep authorization separate from ID secrecy.

**Preliminary verdict:** CONDITIONAL. The desired behavior is stated, but deterministic scope, concurrency transaction boundary and collision recovery are not defined.

**Proposed verification:** Run parallel/repeated ingestion of identical and distinct source units; inject ID collision; verify no overwrite, stable convergence and traceable conflict handling.

### SYS-068 — Preserve predecessor/successor links across split, merge, supersession and duplicate resolution

**Declaration:** Split, merge, supersession and duplicate resolution must preserve predecessor/successor links.

**Evidence:** PROV-DM supports derivation and relations among entities; the earlier PH-00 SYS-056/SYS-059 research distinguishes split/merge from duplicate resolution.

**Analysis:** These operations have different semantics and cardinalities. A single generic `related-to` edge is insufficient. Old IDs should remain resolvable; successor mappings should record rationale, mapping scope, event, actor and effect on evidence/coverage.

**Failure modes:** split deletes parent; merge deletes predecessors; duplicate resolution erases source identity; supersession overwrites old object; export includes only the latest successor.

**Proposal:** Use typed lineage relations and immutable operation events. Preserve predecessor/successor sets and source-range mappings. Do not recycle old IDs.

**Preliminary verdict:** CONDITIONAL. The preservation requirement is clear, but operation-specific relation schemas and evidence remapping rules are not defined.

**Proposed verification:** Split, merge, supersede and resolve duplicate objects separately; verify every predecessor and successor remains resolvable and mappings survive export/import.

### SYS-069 — Preserve stable IDs or provide verifiable crosswalk on export/import

**Declaration:** Export and re-import must preserve stable IDs or provide an explicit, verifiable crosswalk.

**Evidence:** RFC 3986 identifies URIs as resource identifiers but does not guarantee persistence by itself; PROV-DM supports provenance for transformations and collections.

**Analysis:** Export/import is a transformation boundary. A crosswalk must preserve both source and target identities and relation semantics. Merely exporting a CSV with ID strings does not prove that the imported objects or their relationships resolve to the same entities.

**Failure modes:** IDs are regenerated on import; crosswalk is one-way; many-to-one mapping loses predecessor identity; relations are imported but endpoints map to wrong records; export omits source namespace.

**Proposal:** Include ID and relation crosswalks in a versioned package with integrity digest, export/import event IDs, mapping cardinality, unresolved cases and round-trip validation results.

**Preliminary verdict:** CONDITIONAL. The preservation/crosswalk requirement is clear, but package schema, validation criteria and conflict policy need definition.

**Proposed verification:** Export a graph with split/merge/supersession relations, import into a clean registry, and verify IDs, endpoints, relation history and reverse lookups; then repeat with a target that cannot preserve native IDs and require a crosswalk.

### SYS-070 — Bidirectional traceability across source and downstream research objects

**Declaration:** Traceability must be bidirectional from source to requirement, question, finding, work item, scenario, evidence, review and decision as applicable.

**Evidence:** PROV-DM models provenance across entities and activities; contract §6.1 lists the relevant entity classes and relation types.

**Analysis:** Bidirectional traceability means navigable forward and reverse queries. It does not make all relations symmetric. The system must identify applicable path obligations by entity type and workflow stage, then expose missing edges and provenance. “As applicable” requires a matrix so the absence of an irrelevant relation is not misreported as a defect.

**Failure modes:** source links to finding but finding cannot trace back to source; review references a report but not the exact evidence revision; reverse lookup follows a wrong relation; all entity types are forced to connect to all others.

**Proposal:** Define a traceability matrix with required link types per entity/workflow state. Provide forward/reverse traversal, path completeness checks and provenance display.

**Preliminary verdict:** CONDITIONAL. The directionality goal is clear, but applicability matrix and minimum path rules are unspecified.

**Proposed verification:** Create complete and deliberately broken source-to-decision paths; query both directions; verify missing edges are identified and irrelevant edges are not demanded.

### SYS-071 — Detect and report broken, orphaned, cyclic and ambiguous traceability links

**Declaration:** Broken, orphaned, cyclic and ambiguous traceability links must be detected and reported.

**Evidence:** RDF/PROV graph models support explicit relation traversal; RFC 9562 and RFC 3986 explain why ID/URI syntax alone does not ensure correct resolution. The requirement explicitly names four defect classes.

**Analysis:** Detection is feasible only after defining link integrity rules. Not every cycle is invalid: a parent-child or dependency cycle may violate the model, while reciprocal references or mutual support may be legitimate. Orphan rules also depend on entity lifecycle; a newly created question may temporarily have no finding.

**Failure modes:** all cycles are rejected indiscriminately; invalid dependency cycle is missed; a link points to a retired but resolvable ID and is incorrectly called broken; ambiguous mapping is silently resolved by first-match behavior; orphaned item is hidden by a broad report.

**Proposal:** Define relation-specific integrity rules, lifecycle-aware orphan criteria, resolver outcomes and severity. Report defects with exact IDs, relation type, endpoints, detection rule, timestamp and remediation status.

**Preliminary verdict:** UNDERSPECIFIED. The defect classes are named, but relation-specific cycle rules, orphan thresholds, ambiguity criteria and severity model are missing.

**Proposed verification:** Inject dangling endpoints, retired IDs, required-path omissions, legal and illegal cycles, and multi-target ambiguous mappings; verify each is classified correctly with a reproducible report.

## 5. Cross-requirement risks and interactions

1. **SYS-063 / SYS-064:** NCVES IDs supplement source identifiers; replacing source IDs destroys interoperability and provenance.
2. **SYS-063 / SYS-067:** Stable ID assignment needs a clear namespace and collision-safe concurrent creation.
3. **SYS-065 / SYS-066:** Sidecar mappings must resolve through a registry and bind to exact source revision/location.
4. **SYS-066 / SYS-070:** A resolver that returns only current metadata cannot support historical bidirectional traceability.
5. **SYS-067 / SYS-069:** Export/import can introduce collisions or regenerated IDs; crosswalks must be collision-checked and round-trip validated.
6. **SYS-068 / SYS-070:** Split/merge/supersession must preserve traceability paths, not just object IDs.
7. **SYS-070 / SYS-071:** Bidirectional traversal requires relation-specific completeness and integrity rules.
8. **SYS-071 / SYS-051:** Cycle detection must honor relation semantics; a generic graph-wide acyclicity rule would create false positives.
9. **SYS-066 / SYS-048:** ID resolution must not become an access-control bypass; unguessable IDs are not permissions.
10. **SYS-064 / SYS-065:** External identifiers and sidecar IDs must remain separate so the overlay does not mutate or impersonate the source.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Stable ID assignment | SYS-063 | ID survives title/status/location change | ID reused or derived from mutable title |
| External ID preservation | SYS-064 | Original source ID and namespace preserved | Source ID overwritten by NCVES ID |
| Sidecar mapping | SYS-065 | No-ID source resolves via revision-bound overlay | Mapping drifts after source revision change |
| Resolver contract | SYS-066 | Current and historical ID resolution | Unknown/inaccessible/ambiguous all reported as same state |
| Collision-safe generation | SYS-067 | Parallel and repeated ingestion converge safely | Collision causes overwrite or silent fork |
| Lineage operations | SYS-068 | Split/merge/supersession/duplicate retain predecessor links | Old IDs disappear after operation |
| Export/import crosswalk | SYS-069 | Round-trip preserves IDs and relations | Regenerated IDs or wrong endpoint mapping |
| Bidirectional traceability | SYS-070 | Forward and reverse path navigation | One-way or wrong relation traversal |
| Link-integrity diagnostics | SYS-071 | Correctly classified link defects | All cycles treated same or ambiguous target auto-selected |

A complete acceptance plan must add exact fixtures, runner/environment, raw outputs, expected results, and evidence retention rules before execution.

## 7. Research limitations and unresolved decisions

- No frozen ID Standard or namespace registry was found.
- No approved generator/canonicalization/collision policy was found.
- No authoritative schema for source external IDs or sidecar mappings was found.
- No complete resolver response contract or access-denial behavior was approved.
- No operation-specific lineage schema for split, merge, supersession and duplicate resolution was frozen.
- No export/import crosswalk package format or round-trip test oracle was approved.
- No traceability applicability matrix or minimum path policy was found.
- No relation-specific cycle, orphan, ambiguity or severity rules were approved.
- UUID and URI standards do not by themselves guarantee registry correctness, persistence, authenticity or authorization.
- No code, executable tests or registry migration was performed.

## 8. Decision record

**Decision:** Is SYS-063–SYS-071 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-03 roadmap work items; IETF RFC 9562 UUIDs; IETF RFC 3986 URI syntax; W3C PROV-DM/PROV-O.

**Assumptions:** NCVES needs durable identities across local registries, external sources and export/import boundaries. This follows the contract's stated goals but does not select a particular ID generator.

**Material risks:** ID instability; source ID loss; sidecar drift; resolver ambiguity; concurrent collisions; lineage loss; broken crosswalks; one-way traceability; false cycle alarms; UUID-as-access-token misuse.

**Counterevidence considered:** Human-readable sequential IDs are easy to inspect but can be mutable or collision-prone under distributed assignment. UUIDs provide practical uniqueness but not semantic identity, registry correctness or authorization. URIs can identify and locate resources but do not inherently guarantee persistence. A generic edge table is easy to build but cannot express relation-specific lifecycle and cycle rules without a relation registry.

**Alternative:** Use opaque stable NCVES IDs backed by a canonical registry, preserve external IDs as metadata, use revision-bound sidecar mappings, and implement typed relation/crosswalk records. Choose the exact generator only after namespace and migration requirements are validated.

**Conditions to change verdict:** Owner-approved ID Standard; stable namespace/generator/collision policy; sidecar and resolver schemas; split/merge and crosswalk schemas; traceability applicability matrix; relation-specific integrity rules; automated collision/round-trip/integrity tests; independent review when requested.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary and authoritative sources

- **S-01 — IETF RFC 9562, Universally Unique IDentifiers (UUIDs), May 2024.** https://www.rfc-editor.org/rfc/rfc9562.html  
  Defines UUID formats and discusses practical uniqueness, collision resistance, local/global uniqueness, generation and security considerations.
- **S-02 — IETF RFC 3986, Uniform Resource Identifier (URI): Generic Syntax.** https://www.rfc-editor.org/rfc/rfc3986.html  
  Defines URI syntax and distinguishes identifier/name/locator characteristics; URI syntax alone does not guarantee persistence.
- **S-03 — W3C PROV-DM: The PROV Data Model.** https://www.w3.org/TR/prov-dm/  
  Supports provenance entities, activities, agents, derivation, collections and responsibility.
- **S-04 — W3C PROV-O: The PROV Ontology.** https://www.w3.org/TR/prov-o/  
  Provides a formal ontology representation of PROV-DM.
- **S-05 — IANA UUID registry.** https://www.iana.org/assignments/uuid  
  Provides the registry of UUID versions and namespace identifiers referenced by RFC 9562.

### Applicability note

These sources define identifier formats and provenance models. They do not guarantee global uniqueness in every application, make identifiers persistent without registry governance, or provide access control. The NCVES ID Standard and registry behavior remain owner-approved design decisions.
