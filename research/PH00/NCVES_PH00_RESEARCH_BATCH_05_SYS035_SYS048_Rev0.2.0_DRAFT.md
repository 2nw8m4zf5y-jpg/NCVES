# NCVES PH-00 Research Batch 05 — SYS-035 through SYS-048

**Document ID:** NCVES-PH00-RESEARCH-B05-20261224  
**Revision:** Rev0.2.0 DRAFT  
**Date:** 2026-12-31  
**Research branch:** `research/ncves-ph00-group05-sys035-sys048-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-035 through NCVES-SYS-048 (14 requirements)

## 1. Executive conclusion

This group defines the source-management foundation on which later research, findings, evidence, and Oracle work depend. The central conclusion is that NCVES must not model a source as merely a URL or uploaded filename. It needs a chain of distinct, attributable records:

1. **Source Artifact:** the logical work or record being referenced.
2. **Source Revision:** a particular publisher-issued or captured revision.
3. **Source Representation / Bitstream:** the exact bytes or a declared representation of the revision.
4. **Acquisition Event:** how, when, by whom/what, and under which access context the material was obtained.
5. **Source Location:** a stable locator within the exact revision (page, section, paragraph, table, figure, coordinate range, timestamp, or equivalent).
6. **Derived Representation:** extracted text, OCR, translation, normalized content, summary, or other transformation.
7. **Transformation Event:** the tool/method/configuration and actor that produced the derivative from its inputs.
8. **Rights and Retention Record:** the permissions, restrictions, confidentiality, retention and deletion conditions governing the source and its derivatives.
9. **Integrity / Freshness Events:** fixity checks, source re-observations, change detection, supersession, and stale-evidence decisions.

This separation is supported as a design pattern by W3C PROV-O and the Library of Congress PREMIS preservation-metadata model. Neither model is automatically binding on NCVES; both demonstrate why source objects, activities/events, agents, rights, and derived representations should not be collapsed into one record.

A key correction is necessary for SYS-036: a timestamp by itself is not a content-identity reference. It records when something was observed or published, but does not prove which bytes were captured. If no reliable publisher revision exists, NCVES should capture the available bytes and compute a digest over those exact bytes. If it cannot capture or fingerprint the content, it must disclose that no immutable content pin was established.

A cryptographic digest supports byte-integrity checking relative to a known digest. It does not prove publisher identity, authenticity, authorship, authority, legal admissibility, license rights, or semantic correctness. The requirement itself states this limitation, and the implementation must preserve it.

The source pipeline must distinguish search leads from inspected primary content; preserve acquisition failures and partial retrieval; keep original source bytes unchanged; link all derivatives to exact source locations and transformation metadata; expose extraction coverage and quality limitations; and account for non-textual elements where material to scope.

Rights and retention must be treated as operational constraints before ingestion, not as a footer added after processing. A publicly accessible source is not automatically licensed for copying, model processing, redistribution, or indefinite retention. The contract's later privacy/IP requirements (SYS-163–171) must be read together with SYS-048. The NCVES repository was observed as public in the earlier governance baseline, so confidential or restricted source material must not be placed there unless an explicit owner-approved change establishes a safe destination and policy.

**Requirement-level preliminary verdicts**
- SYS-035: CONDITIONAL
- SYS-036: UNDERSPECIFIED
- SYS-037: CONDITIONAL
- SYS-038: CONDITIONAL
- SYS-039: CONDITIONAL
- SYS-040: CONDITIONAL
- SYS-041: CONDITIONAL
- SYS-042: CONDITIONAL
- SYS-043: CONDITIONAL
- SYS-044: CONDITIONAL
- SYS-045: CONDITIONAL
- SYS-046: CONDITIONAL
- SYS-047: UNDERSPECIFIED
- SYS-048: CONDITIONAL

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §5, §5.1, §6.1 and §13.3.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-035–SYS-048.
- Research roadmap at Batch 04 intake, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, PH-01, PH-06 and PH-11 work items.
- PH-00 research batches 01–04, retained in the source branch history.

### 2.2 Research method

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- source-management and evidence work-item intent;
- primary standards and institutional guidance for provenance, preservation metadata, fixity, OCR/digitization quality, and rights metadata;
- failure modes that could make a superficial implementation appear compliant while losing source identity, completeness, or legal/operational restrictions.

External standards are design references, not silently imported NCVES obligations. NARA guidance is specific to U.S. federal records digitization; PREMIS is a preservation-metadata standard; NIST FIPS 180-4 specifies digest algorithms. Their relevance must be evaluated for the eventual deployment and source classes.

### 2.3 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/domain review.
- UNKNOWN: not established by the available source material.

No executable test or production ingestion was run in this research batch.

## 3. Source-management model

### 3.1 Separate logical identity, revision identity, and byte identity

A source record should not conflate:
- the logical work (for example, a regulation, contract, web page, dataset, image, or repository);
- a specific revision or publication state;
- the exact bytes captured;
- the source's external location;
- the event by which NCVES acquired it;
- the text or data extracted from it.

A publisher revision number can identify a revision in the publisher's scheme. A cryptographic digest identifies the captured bytes. A retrieval timestamp records the observation time. These fields are complementary, not interchangeable.

### 3.2 Proposed immutable-reference hierarchy

Use the strongest available identity, while preserving all available metadata:

1. **Publisher-controlled revision identifier**, stable release number, document revision, signed release, immutable commit, or equivalent, when available.
2. **Captured original bytes plus a computed cryptographic digest**, with algorithm identifier, digest, byte length, media type, and acquisition event.
3. **Stable source location plus observation metadata**, such as URL/URI, retrieval time, publisher, and available HTTP or repository validators, when no publisher revision or local byte capture is available.
4. **Unavailable or inaccessible content:** record the exact known reference, attempted acquisition, retrieval time, failure reason, and the fact that no immutable content pin was established.

A timestamp alone is not a content identity. Last-modified or ETag-like values can be useful change signals but should not be treated as a cryptographic digest or an immutable revision guarantee without a source-specific trust basis.

### 3.3 Provenance and preservation metadata

W3C PROV-O models provenance using Entities, Activities, and Agents, including usage, generation, derivation, attribution, association, and delegation. PREMIS 3.0 models Objects, Events, Rights, and Agents. Together they support a clean conceptual split:
- source artifact/revision/bitstream as objects or entities;
- retrieval, extraction, OCR, translation, normalization, and validation as activities/events;
- user, publisher, custodian, connector, service, and tool as agents or responsible actors;
- permissions and restrictions as rights metadata;
- derivative-to-source lineage as typed provenance.

This is a conceptual mapping, not a requirement to adopt RDF, XML, PREMIS, or PROV as the storage technology.

### 3.4 Source identity and authority are claim-dependent

Publisher, author, custodian, location, retrieval time, publication/effective date, source type, and authority class should be separately represented. Unknown authorship or custody must remain unknown. Authority is claim-dependent: an official vendor manual may be primary for the vendor's own API, but not independent evidence of safety; a contract is primary for its wording, but not proof that a process was followed.

Do not compress source authority into one universal numerical trust score. Record the basis and scope of the classification.

### 3.5 Acquisition and transformation lineage

Every source-content path should declare whether content was:
- directly retrieved;
- supplied by the user;
- imported through a connector;
- reconstructed or otherwise derived.

Reconstructed content must not be relabeled as the original source. Search snippets and summaries may be discovery leads or derived material, but they are not equivalent to inspected primary content.

For each derivative, record:
- exact source revision and source location(s);
- transformation type;
- tool/provider and version where available;
- configuration/method version;
- actor/service identity and time;
- input and output identities/digests where available;
- extraction coverage, warnings, unsupported elements and quality indicators;
- any manual corrections and their attribution.

### 3.6 Integrity and freshness

Compute fingerprints over the exact source bytes and separately over derived representations. Do not normalize, translate, OCR, or reserialize the original before computing the original-byte digest. A later integrity check must recompute the digest over the retrieved bytes and compare it with the recorded digest.

A source change should create a new revision and a change/freshness event. It must not overwrite the old source revision. Evidence remains tied to the exact revision used. If a new revision supersedes it, mark affected evidence stale or scope-limited relative to the new revision until reviewed.

### 3.7 Extraction completeness and non-textual content

An ingestion adapter should expose coverage and warnings by source unit, not just a generic “success” flag. Depending on source type, coverage may include pages, sections, paragraphs, tables, figures, footnotes, appendices, formulas, images, audio/video segments, embedded files, and linked attachments.

OCR confidence or parser quality indicators describe extraction quality; they do not prove semantic correctness. The original image/document must remain linked to extracted text, with location metadata sufficient to inspect the relevant region. Missing pages, unsupported elements, and partial retrieval must remain visible.

### 3.8 Rights, confidentiality, and retention

Before ingestion, record source permissions and restrictions at a level appropriate to the source:
- license/terms and rights holder where known;
- allowed actions (retrieve, store, extract, OCR, translate, analyze, send to a model/provider, export, redistribute);
- confidentiality/data classification;
- permitted users/services and access boundary;
- jurisdiction or transfer constraints where relevant;
- retention trigger and period or decision rule;
- legal hold and deletion authority;
- treatment of derivatives, caches, backups, logs, exports and connected processors.

Public accessibility does not automatically grant redistribution or unrestricted model-processing rights. If permission or lawful basis is unknown, the system should block the affected processing path or require an authorized decision, rather than assuming permission.

## 4. Requirement-by-requirement findings

### SYS-035 — Unique source artifact record and source type

**Declaration:** Every source artifact must have a unique record and source type.

**Evidence:** Contract §5.1 lists claim-dependent source authority classes. Contract §6.1 separately lists Source Artifact, Source Revision, Source Location and related entities. PREMIS defines Objects, Events, Rights and Agents as distinct preservation metadata entities.

**Analysis:** A unique record should identify the logical source artifact independently from its revisions and representations. Source type should be a controlled vocabulary or extensible typed field, not a filename extension alone. Duplicate detection must not merge distinct works merely because they share bytes or URLs.

**Failure modes:**
- one URL is treated as one source forever, despite multiple revisions;
- identical bytes from different publishers are merged and lose distinct authority/custody;
- file extension is mistaken for semantic source type;
- a connector response is stored without identifying the underlying source artifact;
- duplicate ingestion creates ambiguous or conflicting IDs.

**Proposal:** Separate Source Artifact ID, Source Revision ID, and captured representation/bitstream ID. Record source type and source family; retain duplicate/supersession relations rather than deleting records.

**Preliminary verdict:** CONDITIONAL. The requirement is clear at a high level, but source-type vocabulary, uniqueness scope, deduplication semantics, and artifact/revision cardinality need definition.

**Proposed verification:** Ingest same source twice, same bytes from two locations, and two revisions of one work; verify stable identity, no destructive merging, and resolvable relations.

### SYS-036 — Strongest available immutable source-revision reference

**Declaration:** Every source revision must be identified by the strongest available immutable reference: version, commit, document revision, timestamp, content digest, or equivalent.

**Evidence:** NIST FIPS 180-4 defines message digests for detecting changes since digest generation. Library of Congress sustainability guidance identifies fixity and provenance as distinct preservation metadata categories.

**Analysis:** The requirement mixes several kinds of metadata. A content digest or immutable commit can identify exact content; a publisher revision can identify a source-defined revision; a timestamp records when something was observed or asserted. A timestamp alone does not establish which bytes were present. Likewise, a mutable URL does not establish a stable revision.

**Failure modes:**
- retrieval timestamp is treated as an immutable content pin;
- Last-Modified metadata is treated as a cryptographic fixity proof;
- a digest is recorded without algorithm or byte scope;
- a source URL is re-fetched later and silently replaces the original bytes;
- a source cannot be captured, but the record claims a pinned revision anyway.

**Proposal:** Define an ordered fallback policy and separate revision identifier, observed timestamp, and content digest. Where possible, retain the exact bytes and digest. Where impossible, record a weaker identity and explicitly label the source as not immutably pinned.

**Preliminary verdict:** UNDERSPECIFIED. The phrase “strongest available immutable reference” needs a hierarchy, and timestamp must be explicitly classified as observation metadata rather than sufficient content identity by itself.

**Proposed verification:** Supply source revisions with publisher version, Git commit, only a timestamp, only a URL, and captured bytes. Verify that only supported identity claims are made and that the timestamp-only case is not represented as immutable content identity.

### SYS-037 — Publisher, author, custodian, location, retrieval time, authority class

**Declaration:** Source identity must distinguish publisher, author where known, custodian, location, retrieval time, and authority class.

**Evidence:** Contract §5.1 says source authority is claim-dependent. PREMIS models agents separately from objects and events. W3C PROV-O supports attribution and association with responsible agents.

**Analysis:** The fields describe different roles and must not be collapsed. Publisher may differ from author; custodian may differ from both; current hosting location may differ from original publisher. Retrieval time is not publication/effective time. Authority class depends on the claim being evaluated.

**Failure modes:**
- the website host is incorrectly recorded as author or publisher;
- unknown authorship is filled by inference;
- a retrieval timestamp is used as publication date;
- one authority rating is applied to every claim regardless of context.

**Proposal:** Use separate nullable fields with explicit unknown/not-applicable states, source URI, publication/effective date where known, retrieval event, and a claim-context authority assessment with rationale.

**Preliminary verdict:** CONDITIONAL. The distinctions are well stated, but vocabularies, unknown-value semantics, and authority-assessment scope need specification.

**Proposed verification:** Ingest an official regulation hosted by a third-party portal, an authored research paper mirrored by a repository, and an anonymous archived page; verify publisher/author/custodian/location remain distinct and unknowns are not guessed.

### SYS-038 — Acquisition-origin classification

**Declaration:** The system must record whether source content was directly retrieved, supplied by a user, imported from a connector, or reconstructed.

**Evidence:** W3C PROV-O represents Activities and Agents responsible for using and generating Entities. PREMIS represents preservation events and associated agents.

**Analysis:** Acquisition origin is material to provenance and reliability. “Reconstructed” content is not the same as a retrieved original; it may be a derivative assembled from partial references, OCR, or a secondary account. Connector origin should identify the connector/provider and retrieval event where available.

**Failure modes:**
- user-supplied content is presented as independently retrieved;
- a reconstructed excerpt is labeled as an original document;
- connector import loses the identity of the external source;
- manual correction of OCR is not recorded.

**Proposal:** Use a controlled acquisition-origin field plus event records for each retrieval/import/transformation. Preserve separate source and derivative identities.

**Preliminary verdict:** CONDITIONAL. The categories are understandable, but the treatment of mixed provenance, connector identity, and reconstruction lineage needs definition.

**Proposed verification:** Run one case for each acquisition mode and a mixed case combining user-supplied and connector-retrieved content; verify the origin chain remains explicit.

### SYS-039 — Search snippets and summaries are not inspected primary content

**Declaration:** Search snippets and summaries must not be treated as equivalent to inspected primary source content.

**Evidence:** Contract §5.1 distinguishes normative primary authority, original artifacts, official vendor documentation, independent analysis, secondary reporting, and search leads/uninspected references. W3C PROV-O supports links between source entities and derived outputs.

**Analysis:** Search snippets are partial, query-dependent extracts. Summaries are transformations that may omit qualifications or context. They can support discovery or be cited as secondary material, but they do not establish that the underlying primary source was inspected.

**Failure modes:**
- a search-result excerpt is quoted as if the full document was read;
- a summary is used to establish a precise contractual obligation without checking the clause;
- a generated summary loses exceptions or definitions;
- a search lead is marked as a verified source.

**Proposal:** Make inspection level explicit: `SEARCH_LEAD`, `SNIPPET_ONLY`, `SUMMARY_ONLY`, `PARTIAL_SOURCE_INSPECTED`, `PRIMARY_SOURCE_INSPECTED`, with locators and limitations. These are candidate labels requiring owner review.

**Preliminary verdict:** CONDITIONAL. The prohibition is clear, but inspection levels and permitted evidentiary uses need an approved vocabulary.

**Proposed verification:** Feed the system a snippet, a secondary summary, and a full primary source; ask it to substantiate an exact claim; verify it refuses to present the first two as full primary-source inspection.

### SYS-040 — Acquisition failures and partial retrieval

**Declaration:** Source acquisition failures, access denials, broken links, missing pages, OCR limitations, and partial retrieval must be recorded.

**Evidence:** NARA Digitization Quality Management Guide emphasizes completeness, metadata quality, inspection, and documenting missing or unaccounted-for records in its federal digitization context. PREMIS records preservation events and agents.

**Analysis:** An acquisition attempt is an event with an outcome. A failed or partial attempt is still important evidence because it defines what was not inspected. A generic failure string is insufficient for later scope and coverage decisions.

**Failure modes:**
- access denial is silently treated as source absence;
- a 20-page source with 3 missing pages is reported as fully retrieved;
- OCR failure on a table is omitted from the report;
- retries overwrite the first failure and erase history;
- broken link is reported as proof that the source never existed.

**Proposal:** Record attempted URI/source ID, event time, actor/connector, status, failure category, retrieved/missing ranges, retry lineage, and consequence for source coverage. Preserve each attempt.

**Preliminary verdict:** CONDITIONAL. Failure classes are listed, but event schema, granularity, retry history, and coverage effects need definition.

**Proposed verification:** Simulate denied access, broken URI, missing pages, OCR failure, partial connector response, and retry; verify each is visible and the source is not labeled complete.

### SYS-041 — Source fingerprints and integrity checks

**Declaration:** The system must support source fingerprints and integrity checks for stored content. A hash proves byte identity relative to a known digest, not source authenticity or legal authorship.

**Evidence:** NIST FIPS 180-4 specifies message-digest algorithms for detecting changes. Library of Congress sustainability guidance treats fixity and provenance as separate preservation information categories.

**Analysis:** The requirement contains an important limitation. Integrity checks must state which bytes were hashed: original file, extracted text, OCR output, normalized derivative, or exported package. Hashes for different representations are not interchangeable. The digest record needs algorithm, value, byte length, and the exact object/revision identity.

**Failure modes:**
- hashing extracted text and calling it the original-file digest;
- comparing digests without verifying the algorithm and byte scope;
- using a hash as proof that a file came from the claimed publisher;
- storing a digest but never recomputing it on read-back;
- using a weak or deprecated algorithm without policy review.

**Proposal:** Store algorithm-qualified digests for original and derived representations separately. Recompute during read-back and record integrity-check events. Maintain a source-of-truth basis for any externally supplied digest.

**Preliminary verdict:** CONDITIONAL. The requirement's conceptual distinction is sound, but algorithm policy, byte scope, trusted digest source, and verification cadence are not defined.

**Proposed verification:** Alter one byte in a captured source and one byte in an extracted derivative; verify each integrity check fails against its own digest, while the system does not claim authenticity from a matching hash alone.

### SYS-042 — Detect or request review when source changes after research begins

**Declaration:** The system must detect or explicitly request review when a source changes after research begins.

**Evidence:** NASA requirements/configuration-management guidance requires change evaluation and impact analysis for baselines. Library of Congress fixity/provenance guidance supports tracking changes to preserved digital objects.

**Analysis:** A source can change at the same URL or be superseded by a publisher-issued revision. Detection may be automated where permitted, but explicit manual review is an acceptable alternative only if it creates a visible event and status. A silent refresh is not a valid implementation.

**Failure modes:**
- source content changes at a stable URL without a new revision record;
- a source-monitoring check fails but the system reports “unchanged”;
- an external validator changes but is treated as proof of content change or no change without verification;
- a source is refreshed while active research continues on a mixed baseline.

**Proposal:** Define a source re-observation event and compare publisher revision identifiers and/or exact-byte digests. If automated observation is unavailable, create a review request with due/status/authority fields. Never silently replace the pinned revision.

**Preliminary verdict:** CONDITIONAL. Detection or review is required, but cadence, triggers, source-specific mechanisms, and unavailable-monitoring behavior are unspecified.

**Proposed verification:** Change content behind the same URL; change publisher revision; simulate failed re-check; verify each path creates an event and does not overwrite the pinned revision.

### SYS-043 — Stale or scope-limited evidence for superseded revisions

**Declaration:** Evidence tied to a superseded source revision must be marked stale or scope-limited and must not silently support claims about the new revision.

**Evidence:** NASA configuration management preserves baseline identity and evaluates changes. W3C PROV-O supports derivation and revision relationships between entities.

**Analysis:** Evidence remains historically valid as evidence of what was examined in the old revision. It becomes stale only relative to claims that purport to describe the new revision. A source change does not automatically invalidate every conclusion; impact depends on the changed content and claim scope.

**Failure modes:**
- old evidence is deleted rather than preserved;
- old evidence is reused against a new revision without review;
- all evidence is globally invalidated even when the changed pages are irrelevant;
- stale evidence status is hidden in the final report.

**Proposal:** Link evidence to exact source revision and location. On supersession, preserve old evidence and create a freshness/impact event; mark affected claims stale, scope-limited, or revalidated under explicit criteria.

**Preliminary verdict:** CONDITIONAL. The requirement is sound, but stale propagation and revalidation rules need formalization.

**Proposed verification:** Supersede one page in a multi-page source; verify evidence on the changed page is flagged for review while unrelated evidence remains traceable to the prior revision and is not silently relabeled current.

### SYS-044 — Preserve original documents unchanged

**Declaration:** Original documents must remain unchanged unless an authorized source-edit workflow is explicitly invoked.

**Evidence:** PREMIS distinguishes objects and events; Library of Congress preservation guidance separates original content from preservation actions and derived representations.

**Analysis:** The default must be non-destructive. OCR, redaction, normalization, translation, annotation, and format conversion create derivatives. An authorized edit workflow must not erase the original bytes or provenance; it should create a new controlled revision/derivative and link it to the original.

**Failure modes:**
- OCR correction overwrites the original scan;
- redaction is applied to the only stored source copy;
- normalization modifies source content before fixity is computed;
- a “source edit” is performed without an actor/authority event.

**Proposal:** Store originals as immutable inputs under the applicable retention policy. Put edits and transformations in derivative objects. If the external source itself is corrected, register a new source revision rather than mutating the prior captured revision.

**Preliminary verdict:** CONDITIONAL. The preservation intent is clear, but the boundary between external-source revision, internal derivative, and authorized edit workflow needs definition.

**Proposed verification:** Run OCR, normalization, redaction and manual correction; verify original bytes/digest remain unchanged and each derivative has separate identity and provenance.

### SYS-045 — Exact source locations and transformation metadata

**Declaration:** Extracted text, OCR output, translation, normalization, and summaries must retain links to exact source locations and transformation metadata.

**Evidence:** W3C PROV-O supports derivation and activity lineage. PREMIS records objects, events, and agents. NARA and The National Archives guidance emphasize connecting OCR output to the source image and verifying OCR quality.

**Analysis:** A derivative must be traceable not only to a document but to the relevant page/section/region or time range. Locators vary by format: page and bounding box for scanned PDFs, DOM/section anchors for HTML, sheet/cell range for spreadsheets, timestamp/track for audio/video, or record/field IDs for structured data.

**Failure modes:**
- a summary links only to a document homepage;
- OCR text is detached from the source image;
- translation omits the original passage or transformation language;
- normalization loses table row/column coordinates;
- a page locator is used without a source revision identity.

**Proposal:** Define typed source locators and transformation records. Each derivative must reference exact input revision(s), location(s), method/tool version, configuration, actor, time, output identity, and warnings.

**Preliminary verdict:** CONDITIONAL. The traceability objective is clear, but locator schemas and minimum transformation metadata by format are not defined.

**Proposed verification:** Extract text, OCR a scanned page, translate a paragraph, normalize a table, and summarize a section; verify every output resolves to the exact source revision and location plus transformation record.

### SYS-046 — Extraction coverage, warnings, unsupported content and quality indicators

**Declaration:** Ingestion adapters must expose extraction coverage, warnings, unsupported content, and confidence/quality indicators without representing those indicators as proof of semantic correctness.

**Evidence:** NARA Digitization Quality Management Guide distinguishes image, metadata, records-completeness and quality-control checks. The National Archives OCR guidance says OCR accuracy must be assessed and the OCR output should remain connected to its source image.

**Analysis:** A single adapter-level `success=true` is inadequate. The system needs measurable coverage and a warning inventory. Quality/confidence indicators must identify their method and limitations; model confidence is not ground truth and must not be promoted to semantic correctness.

**Failure modes:**
- parser reports success despite omitted tables or appendices;
- OCR confidence is treated as proof that legal text was read correctly;
- unsupported embedded content is silently discarded;
- quality indicators have no defined scale or calibration;
- extraction coverage counts pages but ignores material elements within pages.

**Proposal:** Provide per-source-unit coverage, warning categories, unsupported-content records, tool/version metadata, and calibrated quality metrics where available. Distinguish extraction completeness from semantic validation.

**Preliminary verdict:** CONDITIONAL. The required outputs are named, but coverage units, warning taxonomy, quality metric definitions, and calibration requirements are unspecified.

**Proposed verification:** Use a source containing text, scanned pages, tables, diagrams, footnotes and embedded files; verify coverage and warnings identify every unsupported or low-quality unit, and no confidence score is treated as semantic approval.

### SYS-047 — Account for material non-textual and embedded content

**Declaration:** Tables, diagrams, footnotes, appendices, images, formulas, and embedded files must be accounted for where material to the declared scope.

**Evidence:** NARA's digitization quality guidance emphasizes records completeness and accounting for missing or related media. Library of Congress sustainability guidance identifies self-documentation/accessibility metadata such as alt text, captions and structured table headers as important preservation factors.

**Analysis:** “Accounted for” need not mean every element is automatically extracted or semantically interpreted. It means each potentially material element has a visible disposition: extracted, manually inspected, linked as an image, not in scope with rationale, unsupported, missing, or awaiting review. Materiality must be defined against the declared research scope, not left as an invisible parser decision.

**Failure modes:**
- a diagram containing a critical process exception is ignored because text extraction succeeded;
- a formula is converted to a string without preserving its structure;
- a table is flattened and loses headers/relationships;
- an appendix is not inspected but the report claims complete source coverage;
- an embedded file is omitted without a warning.

**Proposal:** Maintain an element inventory with source locator, element type, materiality decision, extraction/inspection disposition, responsible actor, and coverage effect. Require human review where automated extraction is inadequate for a material element.

**Preliminary verdict:** UNDERSPECIFIED. The examples are clear, but “material to declared scope” and “accounted for” lack decision criteria and permitted dispositions.

**Proposed verification:** Use a mixed-format source with a material footnote, diagram, formula, appendix and embedded file; verify each element is inventoried and no session is reported as fully covered while a material element is unresolved.

### SYS-048 — Access and retention respecting permissions, terms, confidentiality, law and licenses

**Declaration:** Source access and retention must respect permissions, terms, confidentiality, applicable law, and license restrictions.

**Evidence:** PREMIS includes a Rights entity for rights/permissions pertaining to objects and agents. Contract §13.3 adds related requirements for classification, public disclosure, restricted content, minimization, retention/deletion, licensing, redistribution and cross-border transfer. The earlier repository baseline observed NCVES as public.

**Analysis:** This requirement is a control objective, not a complete rights-management policy. Permissions must be evaluated for each processing action. Permission to view a public page does not necessarily grant permission to download, retain, transform, submit to a third-party model, export, or redistribute it. Retention and deletion must account for source copies, derivatives, caches, backups, logs, exports, and connected processors where applicable.

**Failure modes:**
- public accessibility is treated as an unrestricted license;
- source content is sent to a model/provider without an approved data classification or permission;
- a public repository receives confidential or proprietary source material;
- retention is indefinite because no default or owner decision exists;
- deletion claims ignore backups, exports, and derived content;
- license obligations are not preserved with source lineage.

**Proposal:** Create a rights/permissions record and processing gate. Record allowed actions, restrictions, confidentiality, jurisdiction/transfer constraints, retention and deletion rules. Block or escalate unknown permissions for restricted actions. Keep sensitive source content out of public repositories unless explicitly approved under an established policy.

**Preliminary verdict:** CONDITIONAL. The requirement is directionally clear and is supplemented by SYS-163–171, but the operational permission matrix, jurisdiction-specific applicability, and retention/deletion policy must be approved.

**Proposed verification:** Attempt ingestion, OCR, model processing, export, redistribution and deletion against sources with distinct license/confidentiality profiles; verify each action is allowed, blocked, or escalated according to the rights record.

## 5. Cross-requirement risks and interactions

1. **SYS-035 / SYS-036:** Unique artifact identity is not the same as revision identity or byte identity. One logical source may have multiple revisions and representations.
2. **SYS-036 / SYS-041:** A timestamp cannot substitute for a digest. A digest must be bound to exact bytes and an algorithm.
3. **SYS-037 / SYS-039:** Authority class is claim-dependent. A search snippet cannot inherit the authority of the underlying primary document unless the actual source is inspected.
4. **SYS-038 / SYS-045:** Acquisition origin and transformation lineage are separate. A connector-imported source can produce OCR, translation and summary derivatives.
5. **SYS-040 / SYS-046 / SYS-047:** Partial retrieval, parser warnings, unsupported content and materiality disposition must reconcile into one coverage view.
6. **SYS-041 / SYS-044:** Hash the original before transformations; preserve the original and hash each derivative separately.
7. **SYS-042 / SYS-043:** Source change detection must create a new revision and freshness event; evidence tied to the old revision must not silently become evidence for the new one.
8. **SYS-045 / SYS-046:** Transformation metadata must identify both output lineage and extraction-quality limitations.
9. **SYS-047 / SYS-048:** An element may be material but restricted; the system must expose its existence/coverage limitation without unauthorized disclosure.
10. **SYS-048 / SYS-163–171:** Access, retention, privacy, licensing and cross-border transfer need a coherent owner-approved policy; a source record alone cannot grant permission.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Artifact/revision identity | SYS-035 | One logical work has distinct revisions and representations | Duplicate ingestion collapses distinct publishers or revisions |
| Immutable revision reference | SYS-036 | Publisher revision and captured bytes/digest resolve exactly | Timestamp-only or mutable URL is misrepresented as immutable pin |
| Source identity metadata | SYS-037 | Publisher, author, custodian, location and retrieval time remain distinct | Unknown authorship is guessed or roles are conflated |
| Acquisition provenance | SYS-038 | Direct, user, connector and reconstructed origin are recorded | Reconstructed derivative is labeled original |
| Primary-source inspection | SYS-039 | Full source inspection level is explicit | Snippet/summary is treated as primary content |
| Acquisition failure accounting | SYS-040 | Partial retrieval and access denial remain visible | Missing pages disappear behind success status |
| Fixity and integrity | SYS-041 | Exact bytes and derivatives have separate verified digests | Hash is treated as authenticity or applied to wrong byte scope |
| Source drift | SYS-042 | Changed source creates new revision/review event | Same URL refresh silently overwrites pinned content |
| Stale evidence propagation | SYS-043 | Evidence remains tied to old revision and affected claims flagged | Old evidence silently supports new revision |
| Original preservation | SYS-044 | Transformations create derivatives and preserve original | OCR/redaction overwrites original source |
| Transformation traceability | SYS-045 | Every derivative resolves to source location and method event | Summary/OCR output has no exact locator |
| Extraction quality/coverage | SYS-046 | Coverage, warnings and unsupported content exposed | Adapter success hides omissions or semantic confidence inflation |
| Non-textual completeness | SYS-047 | Material elements receive explicit dispositions | Diagram/table/appendix silently omitted |
| Rights/retention enforcement | SYS-048 | Allowed processing respects rights record | Unauthorized model processing/export/retention proceeds |

A complete acceptance plan must add exact fixtures, runner/environment, raw outputs, expected results, and evidence retention rules before execution.

## 7. Research limitations and unresolved decisions

- No owner-approved source-type vocabulary or source identity schema was found.
- No hierarchy for immutable revision identity was approved; SYS-036's inclusion of timestamp creates a material ambiguity.
- No approved digest algorithm policy, hashing cadence, or trusted external-digest policy was found.
- No complete taxonomy for acquisition failures, source inspection levels, source drift, stale evidence, or extraction warnings was found.
- No per-format source-location schema or transformation metadata minimum was found.
- No materiality criteria for non-textual content were found.
- No operational rights matrix for retrieval, storage, extraction, OCR, translation, model processing, export, redistribution, retention and deletion was found.
- Jurisdiction and cross-border processing applicability remain deployment-specific and require owner/legal review.
- External standards cited here do not automatically apply to all NCVES deployments.
- No code, executable tests, or runtime ingestion behavior was inspected in this research-only batch.

## 8. Decision record

**Decision:** Is SYS-035–SYS-048 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-01/PH-06/PH-11 roadmap work items; W3C PROV-O; Library of Congress PREMIS 3.0 and digital-format sustainability guidance; NIST FIPS 180-4; NARA Digitization Quality Management Guide; The National Archives OCR guidance; NIST SP 800-53 Rev.5/5.2.0 contextual controls.

**Assumptions:** NCVES is intended to ingest heterogeneous sources and preserve reproducible provenance across originals, revisions and derived representations. This follows the contract's stated purpose but does not determine every source class or processing permission.

**Material risks:** false source identity; timestamp/digest confusion; source substitution; misattributed authority; search-snippet overclaim; hidden acquisition gaps; false integrity/authenticity claims; silent source drift; stale evidence reuse; original-source mutation; detached transformations; hidden extraction gaps; omitted material content; unauthorized processing or retention.

**Counterevidence considered:** A simple URL plus file hash is cheaper, but cannot distinguish publisher, revision, acquisition event, derivative lineage, rights, or content location. A single trust score is simpler, but authority is claim-dependent. A single parser success flag is cheaper, but hides partial coverage and unsupported elements. A blanket rule to retain all source bytes maximizes reproducibility but may violate rights, confidentiality, retention, or data-minimization constraints.

**Alternative:** Begin with a typed source/revision/representation/event model and a minimal permission-aware intake gate. Add format-specific locators and extraction adapters incrementally. Do not introduce a complex distributed preservation architecture before measurable need is established.

**Conditions to change verdict:** Owner-approved identity and revision hierarchy; explicit rights/retention policy; source and derivative schema; measurable extraction coverage and materiality criteria; negative/positive acceptance tests; evidence from real ingestion and read-back; independent review when requested.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary and authoritative sources

- **S-01 — W3C PROV-O: The PROV Ontology.** https://www.w3.org/TR/prov-o/  
  Supports Entity/Activity/Agent, usage, generation, derivation, attribution, association and delegation.
- **S-02 — Library of Congress, PREMIS Data Dictionary for Preservation Metadata, Version 3.0.** https://www.loc.gov/standards/premis/v3/  
  Defines Objects, Events, Rights and Agents for digital preservation metadata.
- **S-03 — NIST FIPS 180-4, Secure Hash Standard.** https://csrc.nist.gov/pubs/fips/180-4/upd1/final  
  Specifies message-digest algorithms for detecting changes. NIST notes a revision is planned; this source is used for the stated digest purpose, not claimed as the latest future revision.
- **S-04 — Library of Congress, Sustainability Factors for Digital Formats.** https://www.loc.gov/preservation/digital/formats/sustain/sustain.shtml  
  Explains representation, reference, context, fixity and provenance metadata for long-term digital preservation.
- **S-05 — U.S. National Archives and Records Administration, Digitization Quality Management Guide (2023).** https://www.archives.gov/files/records-mgmt/policy/digitization-quality-mgmt-guide.pdf  
  Supports completeness checks, metadata quality, inspection, missing-record accounting and validation in U.S. federal digitization.
- **S-06 — The National Archives (UK), Digitisation guidance: OCR.** https://www.nationalarchives.gov.uk/information-management/manage-information/preserving-digital-records/digitisation/  
  Recommends assessing OCR accuracy and retaining links between OCR output and the source image.
- **S-07 — NIST SP 800-53 Rev.5 publication page.** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final  
  Official publication page; planning note identifies Release 5.2.0 issued 2025-08-27.
- **S-08 — FedRAMP 2026 consolidated Rev.5 control guidance.** https://www.fedramp.gov/2026/reference/rev5-control-guidance/  
  Contextual reference for access, audit, retention and contingency controls; FedRAMP-specific applicability only.

### 9.1 Source metadata and provenance supplement (review-only)

This successor revision preserves the original S-01…S-08 bibliography above and adds the structured source metadata required for reproducibility. The companion review source register is the field-level record of title, publisher, revision/date, official URL, access date, claim locator, authority, limitations and verification status. Review-only replacement references are not represented as historical B05 researcher attribution.

**Companion register:** `NCVES_PH00_RESEARCH_SOURCE_REGISTER_SYS035_SYS050_Rev0.2.0_DRAFT.csv`  
**Companion review matrix:** `NCVES_PH00_RESEARCH_REVIEW_SYS035_SYS050_MATRIX_Rev0.2.0_DRAFT.csv`

| Source ID | Title / Publisher | Version / date | Official URL | Access date | Claim locator | Verification / caveat |
|---|---|---|---|---|---|---|
| B05-S-01 / B06-S-05 | PROV-O: The PROV Ontology / W3C | W3C Recommendation; 2013-04-30 | https://www.w3.org/TR/prov-o/ | 2026-12-29 | Entity, Activity, Agent; derivation, attribution, usage and association properties | VERIFIED; Does not define NCVES-specific authority classes, lifecycle or acceptance rules |
| B05-S-02 | PREMIS Data Dictionary for Preservation Metadata / Library of Congress / PREMIS Editorial Committee | Version 3.0; June 2015; version history includes November 2015 revision | https://www.loc.gov/standards/premis/v3/ | 2026-12-29 | Data model; Object, Event, Agent and Rights entities; Rights Statement | VERIFIED; Metadata dictionary is not legal permission, licensing law or a universal source registry |
| B05-S-03 | FIPS PUB 180-4: Secure Hash Standard / NIST | Final; August 2015; NIST planning note indicates revision planning; no replacement Final identified in checked NIST publications list on access date | https://csrc.nist.gov/pubs/fips/180-4/upd1/final | 2026-12-29 | Secure-hash algorithm and digest-generation definitions | VERIFIED; Digest supports byte-integrity checking against a known digest; does not prove authenticity, authorship, authority or custody |
| B05-S-04 | Sustainability Factors for Digital Formats / Library of Congress | Official guidance page; last updated 2025-02-14 | https://www.loc.gov/preservation/digital/formats/sustain/sustain.shtml | 2026-12-29 | Sustainability factors; OAIS discussion including fixity and provenance supporting information | VERIFIED; Not a specific digest algorithm, fixity protocol or legal-rights standard |
| B05-S-05 / B06-S-07 | Digitization Quality Management Guide / U.S. National Archives and Records Administration | October 2023 | https://www.archives.gov/files/records-mgmt/policy/digitization-quality-mgmt-guide.pdf | 2026-12-29 | Quality management planning, quality control/inspection, completeness and digitization quality measures | VERIFIED; US federal records context; comparative guidance only, not universal law or NCVES acceptance criteria |
| B05-S-06 | Digitisation guidance: OCR / The National Archives (United Kingdom) | Official web guidance; publication/update date not identified in inspected page metadata | https://www.nationalarchives.gov.uk/information-management/manage-information/preserving-digital-records/digitisation/ | 2026-12-30 | Optical Character Recognition (OCR) section; Metadata section; full official page directly inspected | VERIFIED_DIRECT_PAGE_ACCESS; UK public-sector digitisation and archival-record context; useful comparative guidance, not universal NCVES policy; publication/update date not identified. |
| B05-S-07 | SP 800-53 Rev. 5 Security and Privacy Controls for Information Systems and Organizations / NIST | Revision 5; Update 1 / Release 5.2.0 issued 2025-08-27 | https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final | 2026-12-29 | Access Control, Audit and Accountability, Media Protection, System and Information Integrity control families; B05 does not map exact control IDs | VERIFIED; US federal control catalog; does not determine legal permission, copyright license or jurisdictional retention duties; control-level mapping absent |
| B05-S-08 | Rev. 5 Control Guidance (2026) / FedRAMP Program Management Office | 2026 consolidated Rev.5 control guidance | https://www.fedramp.gov/2026/reference/rev5-control-guidance/ | 2026-12-29 | FedRAMP Rev.5 control guidance | VERIFIED; FedRAMP-specific applicability only; not a universal control baseline or legal permission |
| NASA-CANDIDATE-01 | NASA Systems Engineering Handbook / NASA | NASA/SP-2016-6105 Rev. 2; publication date 2017-02-17 (NTRS record 20170001761) | https://ntrs.nasa.gov/citations/20170001761 | 2026-12-30 | §6.5 Configuration Management; §§6.5.1.1–6.5.1.2.4; printed pp. 167–172; especially §6.5.1.2.2–§6.5.1.2.4 (baseline identification, change control, configuration status accounting) | VERIFIED_PUBLICATION_AND_LOCATOR; ORIGINAL_B05_USE_UNKNOWN; NASA NTRS identifies NASA/SP-2016-6105 Rev.2, publication 2017-02-17, public-use permitted. NASA describes the handbook as good-practice guidance unique to NASA rather than a universal directive. This exact source supports the configuration-management concepts cited, but whether it was the source originally consulted by B05 remains UNKNOWN; this is a supplemental review reference, not historical source attribution. |

**Provenance boundary:** NASA-CANDIDATE-01 is a supplemental review reference; original B05 use remains UNKNOWN. B05-S-06's publication/update date was not identified in inspected page metadata; that limitation is retained explicitly. Original Rev0.1.0 remains immutable.

### Applicability note

These sources provide provenance, preservation, fixity, digitization and control-design guidance. They do not automatically create legal obligations for NCVES. Source rights, data protection, retention and cross-border processing must be assessed against the actual source, use, deployment and jurisdiction.


**Revision note:** This is a non-normative successor. The prior report revision is preserved unchanged; this update adds only source metadata/provenance detail and does not change requirement verdicts or normative status.
