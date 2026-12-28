# ORQ-011 Synthetic Workload Dataset and Profile Specification

**Artifact ID:** NCVES-SYS288-B007-ORQ011-SYNTHETIC-DATASET-SPEC-001  
**Revision:** Rev0.3.0 DRAFT  
**Status:** ENGINEERING SPECIFICATION / NOT ACCEPTED / NOT EXECUTED  
**Normative effect:** NONE  
**Canonical Owner question:** ORQ-011  
**Related scenarios:** WLS-001…WLS-008 (artifact-local IDs)

## 1. Purpose and limits

Define a deterministic, privacy-safe synthetic dataset format for future workload measurements. This specification supports reproducible scenario construction; it does not implement a generator, establish production workload distributions, approve numeric workload tiers or authorize runtime benchmarks.

## 2. Determinism, identity and serialization

A dataset identity is the tuple of:
- generator specification revision;
- generator implementation revision;
- PRNG algorithm identifier and version;
- explicit seed;
- canonical serialization version;
- complete parameter manifest digest;
- scenario ID/revision;
- source fixture catalogue revision.

All fields above must be pinned. A missing generator implementation or PRNG algorithm is NOT_AVAILABLE/UNKNOWN and prevents reproducibility claims.

Canonical serialization candidate for generated manifests and structured fixtures:
- UTF-8 encoding;
- LF line endings;
- object keys sorted lexicographically;
- arrays sorted by an explicitly defined stable key unless order is semantically significant;
- explicit null/sentinel policy;
- no locale-dependent formatting;
- integer values serialized without locale separators;
- decimal values use a fixed decimal representation;
- no implicit whitespace trimming or case folding.

Logical timestamps inside generated data must be deterministic from the seed/profile or omitted. Wall-clock timestamps must not be embedded in dataset content. Run timestamps are captured separately in the run manifest.

Fixture content digests use SHA-256, recorded with the algorithm identifier. Git blob SHA and commit SHA are separate repository identities and must not be substituted for content SHA-256.

Same generator revision, PRNG identifier/version, seed, parameter manifest, scenario revision and serialization version must produce byte-identical dataset bytes. If any of these inputs differ, the datasets are distinct and cannot be treated as identical.

## 3. Detached content digests

A profile manifest must not contain a field that stores the digest of the same profile manifest. That would create a self-reference.

- The profile file is serialized according to the pinned canonical serialization version.
- Compute SHA-256 over the exact canonical profile bytes as a detached digest.
- Store that detached value in the workload run manifest field `parameter_manifest_sha256` or in a separately controlled sidecar record; do not embed it in the profile file.
- Dataset manifest and raw output digests are also detached and referenced from the run manifest; a manifest must not contain its own digest.
- The profile readiness matrix may record the detached digest state as NOT_CALCULATED, but this status is external metadata and is not part of the profile file content.
- Git blob SHA and commit SHA remain repository identities and are not substitutes for detached content SHA-256.

## 4. Synthetic identifiers

Use fixture-local identifiers with the form `SYNTH-<FAMILY>-<SEQUENCE>`, where:
- FAMILY is an explicit family token from the generator's pinned family catalogue;
- SEQUENCE is a deterministic zero-padded sequence;
- identifiers are unique across the complete dataset, not merely within a family;
- identifiers are fixture-only and do not allocate production module, entity, source or requirement namespaces.

A duplicate-ID fault scenario must preserve both source rows using distinct fixture occurrence identifiers and explicitly mark the dataset as intentionally invalid. The generator must never silently overwrite, merge or discard duplicate rows.

## 5. Synthetic object families

A dataset may contain:
- subjects and isolated research sessions;
- source artifacts and source revisions;
- extracted sections/items and typed relations;
- requirements, questions, findings, decisions and evidence records;
- work packages, invocations, checkpoints and event records;
- methods/functions/extensions with synthetic contract and permission metadata;
- reports, projections and export bundles.

These are fixture object families only. They do not create production module ownership, module IDs or approved domain schemas.

## 6. Profile parameter manifest

A profile is a fully explicit parameter manifest, not a label such as SMALL/MEDIUM/LARGE. Each field has a type and unit:
- object counts: non-negative integers per family;
- sizes: integer bytes, with explicit min/max or exact target;
- revision depth: positive integer, with explicit branch policy;
- relation density: exact relation count or a rational numerator/denominator; do not use an unqualified percentage;
- source-format mix: exact counts per format;
- malformed/unsupported inputs: explicit fixture IDs and fault types, not percentages alone;
- session/subject partitioning: exact counts and ownership/isolation declarations;
- concurrency: exact actors, sessions, workers and execution schedule;
- resource budgets: explicit units and enforcement policy;
- event/checkpoint history: exact counts and ordering;
- retention/export scope: explicit included object families and revisions.

Distribution parameters must name the algorithm, version, parameters and seed. A missing unit, missing count, negative count, non-integer count, unspecified distribution algorithm or blank required value makes the profile INVALID. No default numeric values are established here.

## 7. Scenario mapping

- WLS-001: one subject, one standard session, complete end-to-end object chain.
- WLS-002: parameterized source sizes/formats, revisioned sources, parse failures and retry cases.
- WLS-003: controlled growth of items, requirements, findings, evidence and typed relations.
- WLS-004: multiple separate sessions with disjoint subject partitions and explicit concurrency.
- WLS-005: function/extension fixtures with declared grants, scope, budgets, failure and cancellation profiles.
- WLS-006: fixed evidence watermark, evaluation cases, reports and exports.
- WLS-007: deterministic checkpoints and interruption points, with replay/reconciliation fixtures.
- WLS-008: separately scoped cross-subject comparison with explicit source manifests and no implicit session sharing.

Every scenario requires a complete parameter manifest before dataset generation. Scenario intent does not itself define numeric profile sizes.

## 8. Referential and integrity invariants

The generator and any later validator must verify:
1. all IDs use the fixture-local synthetic namespace and are dataset-wide unique, except an explicit duplicate-ID fault fixture;
2. every relation endpoint resolves to an existing object revision;
3. every source-derived object points to an exact source revision;
4. every revision chain is acyclic and has explicit parent/supersession links;
5. every intentional duplicate is preserved with distinct occurrence IDs and declared as a fault;
6. cross-session/subject links are absent unless the scenario explicitly declares a comparison relation;
7. each event/checkpoint refers to the exact session, subject and work-item revision;
8. each fault injection has a unique fault ID, target, precondition, injection point and expected fixture-level result;
9. generated outputs are SHA-256 hashed and read-back verifiable;
10. no synthetic fixture is represented as real source or production evidence.

## 9. Privacy and content safety

- Use generated text from deterministic templates and invented identifiers only.
- Do not copy real customer data, personal data, secrets, credentials, proprietary source documents or copyrighted corpora.
- Avoid names, addresses, account numbers and realistic personal identifiers.
- Synthetic source content must be clearly labeled as synthetic.
- Any future use of externally sourced test data requires separate licensing, privacy and provenance review.

## 10. Dataset profiles and execution state

The generator may support parameterized profiles for smoke, baseline, sustained, burst and recovery workloads. These labels do not define numeric sizes or acceptance thresholds. Each profile must provide exact parameter values before generation.

Current status:
- generator implementation: NOT AVAILABLE;
- PRNG/serialization implementation: NOT AVAILABLE;
- profile parameter sets: NOT APPROVED;
- dataset generation: NOT EXECUTED;
- benchmark runs: NOT EXECUTED;
- production representativeness: NOT ESTABLISHED.

**End of specification.**
