# NCVES Source and Evidence Provenance Specification

**Document ID:** NCVES-STD-EVD-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Prepared:** 2026-12-24

## 1. Purpose

Define how NCVES identifies sources, captures revisions, records transformations, links claims to evidence and detects staleness. No real-source connector is authorized by this specification. Until PH-00 data policy and connector-specific controls are approved, use synthetic or explicitly publishable fixtures only.

## 2. Source artifact and revision

A SourceArtifact record identifies the logical source and includes:
- stable source ID and source type;
- title/description and publisher/author/custodian where known;
- canonical locator and acquisition channel;
- authority class and claim applicability;
- data classification, permitted purpose and access restrictions;
- retention/deletion policy reference;
- creation and change history.

A SourceRevision is immutable and includes:
- source ID and revision ID;
- publisher revision/version/commit/ETag where available;
- retrieval timestamp and retrieval method;
- media type, encoding and byte length;
- SHA-256 digest of exact acquired bytes, when retention and access permit;
- raw object reference or authorized immutable source reference;
- acquisition tool/version and warnings;
- partial/missing-page/OCR limitations;
- authority and authenticity limitations.

A digest establishes byte identity relative to a known digest. It does not establish publisher authenticity, authorship, legal authority, custody or admissibility.

## 3. Source fidelity and transformation chain

Original bytes/content, extracted text, OCR, normalization, translation, summary and interpretation are separate entities. Every transformation records:
- input and output identities;
- transformation type and exact tool/parser/model version;
- configuration and relevant prompts/templates;
- actor and time;
- output digest and length;
- warnings, unsupported content and quality limitations.

A normalized text digest never replaces the raw-source digest. Tables, figures, footnotes, appendices, images, formulas and embedded objects must be accounted for when material to declared scope.

Search snippets and summaries are leads, not primary-source inspection. User-supplied, connector-retrieved, directly retrieved and reconstructed content are distinct acquisition modes.

## 4. Evidence record

Every material evidence record binds:
- stable evidence ID and type;
- exact claim/requirement and scope;
- relation: SUPPORTS, REFUTES, QUALIFIES, CONTEXT_ONLY or NEUTRAL;
- source artifact/revision/location;
- observation or protected raw pointer;
- acquisition/execution timestamps;
- method/tool/model/version and configuration;
- run, scenario and Oracle binding where applicable;
- raw and derived digests with algorithms;
- transformation history;
- limitations, uncertainty, classification and retention;
- custodian and trust boundary where known.

Commentary about evidence is stored separately from evidence itself.

## 5. Freshness and invalidation

Evidence is stale or requires re-evaluation when a material dependency changes, including:
- source bytes/revision or applicable source location;
- parser, OCR, normalization or translation version;
- schema or method pack;
- model/provider, prompt/template, tool or retrieval configuration;
- expected-result source, Oracle, fixture, evaluator or scoring rule;
- policy, scope or applicability conditions.

Invalidation is an append-only event. Old evidence remains historical and must not be silently relabeled as current. A new evaluation creates a new record linked to the prior attempt.

## 6. Evidence bundle and reproducibility

A reproducibility bundle should include:
- session/scope manifest;
- source and revision manifest;
- itemization and ID registry snapshot;
- method/schema/configuration versions;
- scenarios, Oracle bindings and expected-result authority;
- raw observations and output references;
- evidence graph and claim map;
- run environment, dependencies and tool versions;
- limitations, exclusions and unresolved questions;
- report snapshot watermark and checksums.

When raw retention is prohibited, record the reason, authority, permitted retrieval reference, available revision token and reproducibility limitation. Do not claim full reproducibility when source bytes cannot lawfully be retained.

## 7. Storage and custody boundaries

The authoritative evidence store, access controls, retention, backup, restore, export and deletion semantics remain architecture decisions. Git is suitable for versioned public specifications and synthetic fixtures, but a public Git repository is not automatically a secure evidence vault, WORM store, trusted timestamp service or independent custodian.

## 8. Requirement and roadmap trace

Primary requirements: NCVES-SYS-035–048, 137–147, 276–279, 293–298.  
Primary work items: PH-01-WI-001, PH-01-WI-003–005; PH-06-WI-001–006.  
Related gates: NCVES-GATE-01 and NCVES-GATE-05.

## 9. Acceptance criteria

- Source identity and revision are distinct.
- Exact bytes and derived content are separately represented.
- Every transformation is attributable and reproducible within declared limits.
- Claim-to-evidence relation and scope are explicit.
- Source/method/Oracle drift invalidates affected evidence.
- Hash type is never confused with Git object identity.
- Access, retention, deletion and custody limitations are visible.
- Synthetic tests cover tampering, truncation, substitution, stale evidence and failed read-back.

**Status:** DRAFT / NOT VERIFIED / OWNER REVIEW REQUIRED.