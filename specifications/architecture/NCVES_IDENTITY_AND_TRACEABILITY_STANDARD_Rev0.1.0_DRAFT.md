# NCVES Identity and Traceability Standard

**Document ID:** NCVES-STD-ID-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Prepared:** 2026-12-24

## 1. Purpose

Define stable identity and traceability rules for the new NCVES platform. Namespace proposals remain provisional until collision, import/export, storage, readability and migration tests pass and the owner approves the standard.

## 2. Identity principles

- IDs are unique within an explicitly declared namespace.
- IDs are immutable and never reused.
- Mutable title, status, owner, priority or location must not be encoded as identity.
- Original source identifiers are preserved as metadata.
- Source documents are not modified to insert NCVES IDs; use a sidecar/overlay registry by default.
- ID creation is deterministic where feasible and collision-safe under retries/concurrency.
- Split, merge, duplicate and supersession preserve all predecessor/successor relations.
- Export/import must preserve IDs or provide a verifiable crosswalk.
- A human-readable label is not a substitute for a machine-resolvable ID.

## 3. Proposed namespaces

| Prefix | Object | Example (illustrative only) |
|---|---|---|
| PRJ | Research project | PRJ-<project-key>-<sequence> |
| RS | Research session | RS-<project-key>-<sequence> |
| SRC | Source artifact | SRC-<session-key>-<sequence> |
| REV | Source revision | REV-<source-key>-<sequence> |
| LOC | Source location | LOC-<source-key>-<sequence> |
| ITEM | Source item | ITEM-<session-key>-<sequence> |
| REQ | Requirement record | REQ-<session-key>-<sequence> |
| CAP | User/system capability | CAP-<domain>-<sequence> |
| FN | Executable function | FN-<domain>-<sequence> |
| FREV | Immutable function revision | FREV-<function-key>-<revision> |
| INV | Function invocation | INV-<run-key>-<sequence> |
| RUN | Bounded run | RUN-<session-key>-<sequence> |
| WPA | Work-package activation | WPA-<roadmap-key>-<sequence> |
| Q | Research question | Q-<session-key>-<sequence> |
| ASM / HYP | Assumption / hypothesis | ASM-<session-key>-<sequence> |
| FND | Finding | FND-<session-key>-<sequence> |
| RSK | Risk | RSK-<project-key>-<sequence> |
| DEC | Decision | DEC-<project-key>-<sequence> |
| RM / PH / WI | Roadmap / phase / work item | Exact roadmap-qualified ID |
| SCN | Scenario | SCN-<suite-key>-<sequence> |
| EVAL | Evaluation method/run | EVAL-<session-key>-<sequence> |
| ORC | Oracle | ORC-<domain>-<sequence> |
| EVD | Evidence record | EVD-<run-key>-<sequence> |
| REVW | Review | REVW-<session-key>-<sequence> |
| DEF | Defect | DEF-<project-key>-<sequence> |
| CHG | Change event | CHG-<project-key>-<sequence> |
| EXT | Extension | EXT-<family>-<name>-<version> |
| RPT | Report | RPT-<session-key>-<sequence> |

Examples are proposals, not allocated IDs. Project/session key encoding and sequence allocation remain open pending validation.

## 4. Allocation and collision control

ID allocation must be atomic within the authoritative registry. The allocator must:
1. validate namespace and object type;
2. obtain a monotonic or collision-safe allocation token;
3. create the object and ID in one durable transaction or an equivalent recoverable protocol;
4. reject duplicate IDs and idempotency-key payload mismatches;
5. record actor, time, allocator version, namespace and allocation event;
6. support retry without creating a second logical object.

A content hash may assist duplicate detection but must not be the sole identity: identical content can occur in different sources, locations, contexts or revisions.

## 5. Identity lifecycle

- **CREATE:** assign a new immutable ID.
- **REVISE:** retain ID when the same logical object changes; record a revision/change event.
- **SPLIT:** retire or supersede the predecessor as appropriate and link every successor using SPLIT_FROM.
- **MERGE:** preserve all predecessors and link the successor using MERGED_FROM.
- **DUPLICATE:** retain both records until authorized resolution; link DUPLICATES and record rationale.
- **SUPERSEDE:** preserve predecessor and successor with effective scope/time.
- **RETIRE:** never recycle the ID; retain tombstone/redirect metadata subject to retention policy.

## 6. Traceability graph

The minimum applicable path is:
SourceArtifact → SourceRevision → SourceLocation → SourceItem → ResearchItem → (Requirement / Question / Assumption / Hypothesis) → WorkItem / Scenario / Evaluation → Finding → EvidenceRecord → Review → Decision → Report.

Not every item requires every node. Missing mandatory links must be explicit BLOCKED/UNKNOWN states, not fabricated edges.

Traceability must be bidirectional. The registry must detect:
- orphan nodes and dangling edges;
- duplicate IDs and duplicate allocation events;
- invalid relation endpoint types;
- cycles in relations declared acyclic;
- ambiguous many-to-many mappings;
- missing provenance or creation events;
- links to stale/superseded source revisions;
- exported IDs that do not round-trip.

## 7. Graph invariants

1. Every edge has relation ID, relation type, source ID, target ID, provenance, creation event and lifecycle state.
2. Endpoints must exist and have types allowed by the relation registry.
3. A relation cannot silently change meaning; corrections append a new event and supersede the prior relation.
4. A source-derived record must resolve to an exact source revision and location or declare why it cannot.
5. No requirement or finding may claim source support without an explicit relation and evidence reference.
6. A report snapshot must identify the graph watermark and schema versions.
7. Cross-session reuse must cite the original record and record a new applicability assessment.

## 8. Round-trip and stability tests

Required tests include collision under concurrent allocation, retry with same idempotency key and payload, retry with same key/different payload, split/merge preservation, duplicate resolution, source revision change, export/import, Unicode and punctuation, very long IDs, namespace version migration, orphan detection, invalid edge types and cycle detection.

## 9. Requirement and roadmap trace

Primary requirements: NCVES-SYS-049–071 and the applicable capability/function identity requirements in the pinned Rev0.3.0 contract. Exact row-level mapping remains subject to semantic review of the contract traceability companion.  
Primary work items: PH-03-WI-001 through PH-03-WI-007.  
Related gates: NCVES-GATE-03 and NCVES-GATE-04.

## 10. Acceptance criteria

No namespace is frozen until:
- collisions are tested under concurrency and retry;
- stable IDs survive export/import;
- split/merge/supersession history is preserved;
- every edge resolves and conforms to endpoint typing;
- no silent orphaning or identity reuse occurs;
- owner approves the versioned standard.

**Status:** DRAFT / NOT VERIFIED / OWNER REVIEW REQUIRED.