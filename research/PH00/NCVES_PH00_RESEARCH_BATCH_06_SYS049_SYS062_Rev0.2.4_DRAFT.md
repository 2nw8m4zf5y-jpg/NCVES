# NCVES PH-00 Research Batch 06 — SYS-049 through SYS-062

**Document ID:** NCVES-PH00-RESEARCH-B06-20261224  
**Revision:** Rev0.2.4 DRAFT  
**Date:** 2027-01-01  
**Original research branch (baseline):** `research/ncves-ph00-group06-sys049-sys062-20261224` (Rev0.1.0 baseline only as of 2027-01-01)  
**Current successor publication branch:** `engineering/ncves-ph00-layer00-rev050-20261226`  
**Dedicated B06 branch successor sync:** NOT PERFORMED; no promotion to the dedicated research branch is claimed.  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-049 through NCVES-SYS-062 (14 requirements)

## 1. Executive conclusion

This group defines the domain-neutral information model and the completeness rules for converting source material into traceable research items. The main finding is that the system needs to preserve the distinction between **what a source says**, **what an analyst interprets**, **what requirement is derived**, **what research item is tracked**, and **what roadmap work is scheduled to do**. These are related records, not interchangeable labels for the same object.

The proposed architecture should use typed entities and typed relations with explicit endpoints, provenance, creation events and lifecycle status. Relationship names such as `conflicts-with`, `supports`, `derives-from`, `supersedes`, `split-from` and `merged-from` need precise direction, endpoint constraints, cardinality, inverse/closure behavior and lifecycle semantics. Without those rules, the same graph can be interpreted differently by different modules and reviewers.

The system must allow unresolved interpretations to coexist. A conflict is not automatically an error to be deleted or resolved by whichever interpretation was entered last. Competing interpretations should retain their source basis, assumptions, applicability and status until an authorized resolution event occurs.

Applicability must be modeled as a scoped relation, not a global property of a statement. Jurisdiction, operating context, effective dates, triggering conditions and exceptions can determine whether a statement applies. Original language and translation must remain separate, with aligned source locations and translation provenance.

Itemization completeness requires an authoritative inventory of in-scope addressable source units. Each unit must either have a stable item record or an explicit unitemized disposition and reason. Counts must reconcile by source section, item type, extraction status and exclusion reason. Duplicate detection may propose candidates but must not delete items automatically. Repeated itemization against the same pinned source and method version must expose differences. Completion denominators must not be reduced by invisible or unauthorized exclusions.

**Requirement-level preliminary verdicts**
- SYS-049: CONDITIONAL
- SYS-050: CONDITIONAL
- SYS-051: UNDERSPECIFIED
- SYS-052: CONDITIONAL
- SYS-053: CONDITIONAL
- SYS-054: CONDITIONAL
- SYS-055: CONDITIONAL
- SYS-056: CONDITIONAL
- SYS-057: UNDERSPECIFIED
- SYS-058: CONDITIONAL
- SYS-059: CONDITIONAL
- SYS-060: CONDITIONAL
- SYS-061: CONDITIONAL
- SYS-062: CONDITIONAL

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §6.1–§6.2 and §7.1.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-049–SYS-062.
- Historical research roadmap at Batch 05 intake, Git blob e908783993bedc1ef781f1721a6b0d036ea9d4ab, retained as original research baseline.
- Current candidate alignment target: Roadmap Rev1.2.0, Git blob dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7, DRAFT / Owner review required / non-normative.
- PH-00 research batches 01–05, retained in the source branch history.

### 2.2 Research method

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-02 domain-neutral modeling and taxonomy work items;
- PH-03 identity, registries, split/merge/duplicate and traceability work items;
- W3C RDF, OWL 2, SKOS, SHACL and PROV recommendations/specifications;
- counterexamples showing where an apparently valid data model could still lose semantic distinctions or produce false completeness.

External standards are design references. They do not require NCVES to adopt RDF, OWL, SKOS, SHACL, or any particular graph database. The same semantics can be implemented in relational tables, document stores, or another architecture if the invariants and conformance tests are preserved.

### 2.3 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/domain review.
- UNKNOWN: not established by the available source material.

No executable test or production data-model validation was run in this research batch.

## 3. Domain-neutral model and relation semantics

### 3.1 Separate source statement, interpretation, requirement, research item and roadmap work item

A source statement is an exact or faithfully located expression in a source revision. An interpretation is an analytical assertion about what that statement means in a defined context. A derived requirement is a normative or proposed obligation created from one or more interpretations and approved/derived under an explicit process. A research item is an object of investigation. A roadmap work item is an action/task intended to produce a deliverable or resolve work.

A minimum lineage should allow:

`Source Revision + Source Location -> Source Statement -> Interpretation -> Derived Requirement`

and separately:

`Research Item -> Work Package / Roadmap Work Item -> Evidence / Finding / Decision`

The arrows are provenance relationships, not proof that each step is correct. A requirement derived from a source statement must retain the statement, interpretation, derivation rationale, author/actor and status.

### 3.2 Relations need semantics, not just labels

For every relation type, define:
- stable relation type ID and version;
- source and target endpoint entity types;
- direction and inverse, if any;
- cardinality and whether multiple relations may coexist;
- whether the relation is transitive, symmetric, reflexive, or none of these;
- temporal/effective scope;
- provenance and creation event;
- lifecycle state and permitted transitions;
- constraints against contradictory or invalid combinations;
- deletion, supersession, merge and migration behavior.

Do not infer transitivity or symmetry from an English label. For example, `supports` is not automatically transitive; `conflicts-with` may be symmetric but the underlying conflict record still needs a reason and scope; `parent-child` direction must be consistent; `split-from` and `merged-from` require explicit predecessor/successor mapping.

### 3.3 Typed provenance and relation assertions

RDF represents statements as subject-predicate-object triples and supports graph datasets. PROV-O provides provenance concepts for entities, activities and agents. These models demonstrate how typed relations and provenance can be represented, but a bare binary edge is not sufficient for NCVES when the relation itself has status, evidence, creation time, author, scope or a decision history.

A practical implementation may represent a relation as a first-class record with its own ID and metadata, rather than storing only two endpoint IDs and a relation name.

### 3.4 Open-world knowledge versus completeness checks

OWL 2 uses an open-world assumption: absence of a statement does not automatically mean the statement is false. OWL is not a database schema-validation language and does not by itself enforce that a required field is present in every stored record.

This matters for SYS-057–SYS-062. NCVES must not infer “all source units have been itemized” merely because the graph contains no known missing item. Completeness needs an explicit source-structure inventory and a reconciliation process with a declared expected set. SHACL can validate graph structure against declared shapes, but SHACL conformance does not prove that the inventory itself is complete or that an interpretation is semantically correct.

### 3.5 Unresolved and disputed interpretations

Allow multiple interpretations to coexist, each with:
- unique ID and status;
- author/actor and creation event;
- supporting/challenging source statements and evidence;
- assumptions and rationale;
- applicable subject, jurisdiction, operating context and effective period;
- confidence/uncertainty dimensions where defined;
- conflict relations to other interpretations;
- resolution decision, if later reached.

Do not overwrite one interpretation with another. Resolution should create a decision event that preserves the competing positions and explains why one was accepted, rejected, narrowed, or left unresolved.

### 3.6 Applicability context

Applicability is not a single Boolean attached to a requirement globally. It may depend on jurisdiction, entity type, contract type, product version, operating environment, role, date, triggering condition, exception or threshold. Model the relevant context and effective period explicitly.

A requirement can be applicable in one context, inapplicable in another, and uncertain in a third. The model must preserve that distinction rather than forcing one universal answer.

### 3.7 Language and translation

Preserve the exact source-language text and locator. A translation is a derivative with its own language tag, translator/tool, version, date, method, and source alignment. Where a translation is disputed or uncertain, retain alternative translations and review status. Never silently replace the source-language text with a translation.

### 3.8 Split, merge and many-to-many mappings

Source items may be split into several smaller items, combined into a synthesized item, or mapped across boundaries. Preserve predecessor/successor IDs and mapping granularity. A merge must not imply that the original items ceased to exist. A split must not imply that each child fully inherits every property of its parent. Record which source ranges, clauses, paragraphs, or concepts map to which resulting items.

### 3.9 Itemization and completeness

Define a source-unit inventory from the pinned source structure and declared scope. Every in-scope addressable unit must be:
- itemized with a stable item ID; or
- explicitly recorded as unitemized with a reason and visible coverage effect.

The system should count by source section, item type, extraction status and exclusion reason. Duplicate candidates remain visible until a traceable resolution event determines whether they are exact duplicates, overlapping items, equivalent concepts, or separate obligations.

Repeatability requires the same pinned source revision and method version, plus comparable configuration and execution context. If extraction is nondeterministic, the method must state which differences are expected and how they are reviewed. The output must not pretend identical results if repeated runs differ.

A completeness reconciliation compares the source structure inventory to the item registry and reports missing, extra, duplicate, unresolved, unitemized and excluded units. The reconciliation itself needs provenance, method/version, actor, time, and result.

## 4. Requirement-by-requirement findings

### SYS-049 — Distinguish source statement, interpretation and derived requirement

**Declaration:** The model must distinguish a source statement from its interpretation and from a requirement derived from it.

**Evidence:** Contract §6.1 identifies source/research entities and §6.1 names the distinction. RDF and OWL 2 distinguish resources, classes, individuals and properties; PROV-O supports derivation and attribution.

**Analysis:** A source statement is not the same as the analyst's interpretation. A requirement derived from that interpretation is another object with its own authority/status. If all three are stored in one text field, later reviewers cannot determine whether a phrase came from the source or was added by analysis.

**Failure modes:** paraphrase represented as quotation; interpretation silently treated as source wording; derived requirement assigned the source's authority; changes to the requirement erase the original interpretation.

**Proposal:** Use separate records with typed provenance links, exact source locators, interpretation rationale, derivation activity, author and status.

**Preliminary verdict:** CONDITIONAL. The distinction is clear, but minimum fields and allowed transitions between source statement, interpretation and derived requirement are not defined.

**Proposed verification:** Store a source clause, two competing interpretations, and a proposed requirement; verify the UI/export/API never conflates their text or authority.

### SYS-050 — Distinguish research item from roadmap work item

**Declaration:** The model must distinguish a research item from a roadmap work item.

**Evidence:** Contract §6.1 lists both as distinct concepts. PH-02 and PH-03 separate domain model and roadmap/task identity.

**Analysis:** A research item represents an object or question to be investigated; a roadmap work item represents a task undertaken to produce an outcome. One research item may require multiple work items; one work item may address several research items. Their statuses and completion criteria are different.

**Failure modes:** item status is changed when a task completes; a task is treated as a research finding; one task ID is reused for different source items; dashboards count work packages as source coverage.

**Proposal:** Use distinct entity types and typed links such as `addresses`, `produces`, `blocks`, and `verifies`, with explicit cardinalities and provenance.

**Preliminary verdict:** CONDITIONAL. The conceptual distinction is strong, but the permitted relations and status boundaries need formalization.

**Proposed verification:** Map one research item to multiple tasks and one task to multiple items; complete one task while leaving the research item unresolved; verify no false completion propagation.

### SYS-051 — Required relation vocabulary

**Declaration:** The model must support parent-child, references, conflicts-with, depends-on, derives-from, supersedes, duplicates, split-from, merged-from, and supports/challenges relations.

**Evidence:** W3C RDF models graph statements; SKOS distinguishes hierarchical, associative and mapping relations and defines different semantics for broader/narrower, related, closeMatch and exactMatch; PROV-O provides typed derivation relations.

**Analysis:** A relation list is not yet a relation ontology. The listed labels mix hierarchy, dependency, provenance, equivalence, conflict, and evidentiary support. They cannot safely share one generic behavior. For example, `duplicates` is not the same as `exactMatch`; `supports` is not a taxonomy relation; `depends-on` may be directional and cyclicity-sensitive; `supersedes` needs temporal semantics.

**Failure modes:** a broad relation is treated as exact equivalence; dependency edges are traversed as provenance; a duplicate candidate deletes its source; a parent-child relation is reversed in one module; conflict is treated as an invalid database state and erased.

**Proposal:** Create a versioned relation registry with endpoint types, direction, inverse, cardinality, transitivity/symmetry rules, applicability, provenance and lifecycle. Use narrower relation types where the semantics differ.

**Preliminary verdict:** UNDERSPECIFIED. The vocabulary names are provided, but their semantics and endpoint constraints are not.

**Proposed verification:** Construct a relation conformance suite for every relation type, including invalid endpoints, reversed direction, cycles, duplicate-vs-equivalence, conflicting mappings and supersession across versions.

### SYS-052 — Every relation has type, endpoints, provenance, creation event and lifecycle status

**Declaration:** Every relation must have a type, endpoints, provenance, creation event and lifecycle status.

**Evidence:** RDF graph triples provide typed subject-predicate-object structure; PROV-O records entities, activities, agents and derivation; SHACL validates graph structure against shapes.

**Analysis:** The required metadata is a sound minimum, but relation provenance must include who asserted it, based on which evidence, by which process, and under which model/schema version. Relation lifecycle status needs explicit states and transitions. If a relation is a first-class record, it can have its own ID and history.

**Failure modes:** edge exists without evidence; endpoints are deleted or re-identified; relation status changes in place; creation event is missing; a relation is imported without provenance.

**Proposal:** Give relations stable IDs and immutable creation events; maintain current status as a projection of append-only status events. Validate required fields and endpoint types.

**Preliminary verdict:** CONDITIONAL. Minimum fields are listed, but relation identity, lifecycle vocabulary, event semantics and endpoint integrity rules need definition.

**Proposed verification:** Insert malformed relations, remove endpoint records, alter status, and import a relation without provenance; verify all defects are detected and history remains recoverable.

### SYS-053 — Coexistence of unresolved/disputed interpretations

**Declaration:** The model must allow unresolved or disputed interpretations to coexist without forcing premature resolution.

**Evidence:** OWL 2 can represent assertions and entities under formal semantics; PROV-O can attribute interpretations to agents and activities. The standards do not prescribe NCVES dispute-resolution policy.

**Analysis:** The system must permit disagreement without collapsing it into a single “truth” field. Competing interpretations need separate identities, supporting and challenging evidence, applicability and uncertainty. A later resolution is a separate decision, not a destructive update.

**Failure modes:** last-write-wins removes the earlier view; one model-generated interpretation overwrites a human view; a disputed item is reported as resolved because only one current field exists; no owner can see the evidence for the minority interpretation.

**Proposal:** Store interpretations as separate records with conflict relations and independent statuses. Resolution creates a decision event with rationale and authority; unresolved status remains a legitimate outcome.

**Preliminary verdict:** CONDITIONAL. Coexistence is required, but dispute states, resolution authority, and how competing views appear in reports need specification.

**Proposed verification:** Create conflicting interpretations from different actors and methods; verify both remain queryable and the system cannot mark the conflict resolved without an explicit decision.

### SYS-054 — Applicability scope, jurisdiction, context, effective dates and conditions

**Declaration:** The model must support applicability scope, jurisdiction or operating context where relevant, effective dates and conditions.

**Evidence:** OWL 2 supports formal vocabularies and relations; the contract's source authority section says classification is claim-dependent. The requirement itself names the necessary contextual dimensions.

**Analysis:** Applicability must be attached to a statement, interpretation, requirement or finding as appropriate. A global Boolean is insufficient where jurisdiction, time, entity type, version, or trigger conditions differ. Effective dates must distinguish publication, enactment, commencement, expiry and retrieval time when relevant.

**Failure modes:** an expired requirement is treated as current; one jurisdiction's rule is generalized globally; conditional obligation is treated as unconditional; an exception is lost in a normalized statement.

**Proposal:** Define an applicability record with context dimensions, valid-time interval, conditions, exceptions, rationale, source links and unresolved status.

**Preliminary verdict:** CONDITIONAL. The dimensions are named, but the applicability logic, temporal semantics and context taxonomy remain undefined.

**Proposed verification:** Apply one statement across two jurisdictions, two effective periods and a condition-triggered case; verify applicability results differ and retain their evidence.

### SYS-055 — Preserve original language and distinguish translation

**Declaration:** The model must preserve original language and distinguish translation from source text.

**Evidence:** RDF supports language-tagged literals; PROV-O supports derivative lineage; the preceding source-fidelity group SYS-045 requires transformation metadata and exact source locations.

**Analysis:** Translation is a derivative, not a replacement for the source. It may be literal, interpretive, machine-generated, human-reviewed or disputed. Language tags alone do not preserve translation method or alignment to the source passage.

**Failure modes:** translated wording replaces the original; translation is quoted as if it were the source; alternative translations are overwritten; a clause's defined term is translated inconsistently.

**Proposal:** Store original text and translation as separate linked records, with language tags, source locators, translator/tool/version, method, date, review status and alignment.

**Preliminary verdict:** CONDITIONAL. The core rule is clear, but translation provenance, review and alignment requirements need definition.

**Proposed verification:** Store source text in multiple languages, machine and human translations, and a disputed phrase; verify original text remains immutable and each translation is separately attributable.

### SYS-056 — One-to-many and many-to-one mappings for split/combined items

**Declaration:** The model must support one-to-many and many-to-one mappings when source items are split, combined or interpreted across boundaries.

**Evidence:** PROV-O supports derivation between entities; SKOS distinguishes hierarchical and mapping relations. The Requirements Register candidate set is retained; no additional Roadmap work-item mapping is asserted.

**Analysis:** Split and merge operations must preserve history. The model needs explicit mapping granularity: entire source item, clause range, sentence, table row, or concept. A merged research item may synthesize several source units but should not erase them or imply that each source unit independently states the full merged interpretation.

**Failure modes:** split children lose parent links; merged item has no source-level decomposition; duplicate is confused with merge; source item split after evidence exists but evidence is not remapped or reviewed.

**Proposal:** Record split/merge events with predecessor/successor IDs, mapping ranges, rationale, actor, time and impact on findings/evidence. Preserve original IDs as non-reusable historical records.

**Preliminary verdict:** CONDITIONAL. Mapping cardinality is explicit, but lineage, coverage and post-split evidence rules are not.

**Proposed verification:** Split one source item into three, merge two items into one interpretation, and re-import the source; verify predecessor/successor traceability and no loss of evidence or denominator accounting.

### SYS-057 — Every in-scope addressable source unit itemized or explicitly unitemized

**Declaration:** Every in-scope addressable source unit must be itemized or explicitly recorded as unitemized with a reason.

**Evidence:** Contract §5.1 and §5.2 establish source scope and source authority; NARA digitization guidance uses inventory/completeness checks for source records. RM-NCVES-PH-02-WI-002 covers source-item taxonomy; RM-NCVES-PH-03-WI-004 covers traceability.

**Analysis:** This requirement depends on the definition of “addressable source unit.” A page, clause, table row, figure, footnote, embedded file or paragraph may be addressable depending on source type and scope. If the granularity is not declared, completeness cannot be measured consistently.

**Failure modes:** an entire document is counted as one item despite many in-scope clauses; material table rows are not itemized; a unit is not captured and therefore never enters the denominator; unitemized units have no reason or source locator.

**Proposal:** Define source-unit types and itemization granularity per format/domain. Build a source-structure inventory first, then reconcile every in-scope unit to an item or unitemized disposition.

**Preliminary verdict:** UNDERSPECIFIED. “Addressable” and itemization granularity are not defined, so the completeness denominator cannot yet be reproduced.

**Proposed verification:** Use heterogeneous sources (contract, spreadsheet, PDF with tables/figures, web page and structured data); compare source inventory to item registry and verify every in-scope unit is accounted for.

### SYS-058 — Itemization counts by section, type, extraction status and exclusion reason

**Declaration:** Itemization must report counts by source section, item type, extraction status and exclusion reason.

**Evidence:** NARA digitization guidance emphasizes completeness and metadata quality; SHACL can validate required structural fields; contract §6.2 defines the required reporting dimensions.

**Analysis:** Counts require stable categories and a clear denominator. Each dimension should be queryable and cross-filterable. A report that shows only totals may hide a missing appendix or a high unitemized count in one section.

**Failure modes:** section totals do not add to global total; items appear in multiple categories without clear rules; exclusion reasons are free text and cannot be reconciled; extraction status conflates unavailable, unsupported and not attempted.

**Proposal:** Define controlled vocabularies and deterministic aggregation rules. Expose both item counts and source-unit counts; include unknown/uncategorized values explicitly.

**Preliminary verdict:** CONDITIONAL. Required dimensions are specified, but taxonomies, aggregation semantics and denominator treatment are not.

**Proposed verification:** Generate counts for a known inventory with deliberately mixed sections, item types, extraction statuses and exclusion reasons; independently recompute and compare all totals.

### SYS-059 — Duplicate detection must not automatically delete items

**Declaration:** Duplicate detection must not automatically delete items; candidate duplicates require traceable resolution.

**Evidence:** SKOS distinguishes exactMatch and closeMatch and defines integrity conditions; RDF/OWL do not make lexical similarity equivalent to identity. No additional Roadmap work-item mapping is asserted beyond the Requirements Register candidate set.

**Analysis:** Similarity is a candidate-generation signal, not a deletion decision. Two items may have identical wording but different source locations, applicability, effective dates or legal authority. Conversely, two differently worded items may be semantically equivalent. Exact duplicates, overlapping items, near duplicates and equivalent concepts must be distinguished.

**Failure modes:** identical text from two source revisions is collapsed and provenance lost; a near duplicate is deleted; a duplicate candidate is auto-merged; a duplicate decision cannot be reversed or traced.

**Proposal:** Preserve every original item; generate duplicate candidates with similarity rationale and evidence; require an authorized resolution event that may classify exact duplicate, overlap, equivalent, distinct, or unresolved.

**Preliminary verdict:** CONDITIONAL. The non-destructive rule is clear, but duplicate classes, resolution authority and merge semantics need specification.

**Proposed verification:** Test exact duplicates across sources, near-duplicates with different effective dates, and same-meaning paraphrases; verify no item disappears before traceable resolution.

### SYS-060 — Repeatable itemization on same pinned source/method, differences reported

**Declaration:** Itemization must be repeatable against the same pinned source and method version, with differences reported.

**Evidence:** No external source in B06 §9 supports the NIST reference used in Rev0.2.1; that reference is removed. Source pinning requirements SYS-036/041 and method versioning are related prerequisites. RDF/OWL formal data models do not guarantee deterministic execution; repeatability must be specified and verified by NCVES-specific run manifests and comparison rules.

**Analysis:** Repeatability requires more than the same document and method name. It also depends on exact source bytes, method revision, configuration, parser/OCR/tool versions, parameters, and any nondeterministic model behavior. If the method is stochastic, differences must be measured and reported rather than hidden.

**Failure modes:** method pack version is pinned but configuration changes; OCR engine upgrade changes item boundaries; randomized model output differs but the run is reported as identical; comparison normalizes away meaningful differences.

**Proposal:** Define an itemization run manifest with source revision, method version, configuration, adapter/tool versions, execution context, and output digest. Compare outputs by stable IDs and content/locator mappings; classify differences.

**Preliminary verdict:** CONDITIONAL. The repeatability goal is clear, but the reproducibility envelope and difference taxonomy need definition.

**Proposed verification:** Run itemization twice with identical inputs; then change one parameter, tool version and source revision separately; verify differences are detected and attributed to the changed dimension.

### SYS-061 — Completeness reconciliation between source structure and item registry

**Declaration:** The system must provide a completeness reconciliation between source structure and item registry.

**Evidence:** NARA digitization quality guidance calls for checking that records have been accounted for and comparing source records with digitized outputs. SHACL provides structural validation reports but does not prove the source inventory itself is complete.

**Analysis:** The source-structure inventory is the expected set; the item registry is the observed set. Reconciliation must identify missing, extra, duplicate, unitemized, excluded and unresolved units. If the source structure itself is incomplete, the reconciliation must disclose that limitation rather than claiming 100% completeness.

**Failure modes:** item registry is compared only to itself; unextracted pages are missing from both source inventory and item registry; reconciliation ignores embedded files; an item count matches while locations or content do not.

**Proposal:** Maintain an independently inspectable source-structure inventory and a reconciliation result with method/version, actor, time, expected/observed counts, exceptions, and evidence references. Use SHACL-like validation for structural constraints where suitable, supplemented by visual/manual review for semantic completeness.

**Preliminary verdict:** CONDITIONAL. The required reconciliation is clear, but source-inventory authority, matching rules and treatment of inaccessible structure need definition.

**Proposed verification:** Introduce missing, extra, duplicate, unitemized and unsupported source units; verify reconciliation reports each category and cannot declare complete with unresolved gaps.

### SYS-062 — No denominator omission without visible authorized exclusion

**Declaration:** No item may be omitted from completion denominators without a visible, authorized exclusion rule.

**Evidence:** Contract §6.2 requires visible authorized exclusions; SYS-034 already addresses exclusion reasons, authority and coverage effect. The original B06 package's NASA waiver analogy has no corresponding source record in §9 and is not relied on in this revision.

**Analysis:** This requirement protects against denominator manipulation. Exclusion must be an explicit, authorized disposition linked to the exact baseline/scope revision and item ID. The report must expose gross and adjusted totals and the reason/authority for every exclusion. An exclusion is not equivalent to satisfaction of the underlying requirement.

**Failure modes:** excluded item is deleted from registry; denominator shrinks without disclosure; a user without authority excludes a difficult item; an exclusion is retroactive and hides an earlier failure; report displays only adjusted coverage.

**Proposal:** Reuse the controlled exclusion model from SYS-034 and require a visible exclusion register in every completion/coverage report. Preserve original denominator and show any adjusted denominator separately.

**Preliminary verdict:** CONDITIONAL. The control objective is clear, but authority and denominator semantics must be aligned with SYS-034 and the completion model.

**Proposed verification:** Attempt unauthorized exclusion, missing rationale, retroactive exclusion and denominator-only filtering; verify all are rejected or visibly blocked and gross coverage remains available.

## 5. Cross-requirement risks and interactions

1. **SYS-049 / SYS-055:** Source statement and translation are distinct entities; a translation must not replace the original statement.
2. **SYS-050 / SYS-057:** Research item and roadmap work item must not share identity or denominator semantics.
3. **SYS-051 / SYS-052:** A relation vocabulary without formal semantics makes relation metadata incomplete even when type/endpoints are populated.
4. **SYS-053 / SYS-054:** Competing interpretations may differ because applicability contexts differ; a conflict may disappear when scope is made explicit, or persist within the same scope.
5. **SYS-056 / SYS-059:** Split, merge and duplicate are different operations; duplicate resolution must not erase source lineage.
6. **SYS-057 / SYS-061:** Completeness requires a source-structure inventory independent enough to reveal units omitted by extraction and itemization.
7. **SYS-058 / SYS-062:** Counts and denominators must expose exclusions, unitemized units and unknown statuses.
8. **SYS-060 / SYS-061:** Repeatability compares itemization runs; completeness reconciliation compares the source inventory to a particular run's item registry. They are separate checks.
9. **SYS-051 / SYS-054:** Relation semantics may be context- and time-dependent; a static edge may be insufficient for applicability, supersession or support.
10. **SYS-062 / SYS-034:** Both requirements must use one coherent authorization and reporting model; separate implementations risk inconsistent exclusion handling.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Statement/interpretation/requirement separation | SYS-049 | Trace source statement to interpretation to derived requirement | Paraphrase appears as source quotation |
| Research item vs roadmap task | SYS-050 | Many-to-many mapping with separate statuses | Completing task falsely completes research item |
| Relation vocabulary semantics | SYS-051 | Every relation conforms to typed endpoint/direction rules | Invalid endpoint, transitivity or equivalence inference |
| Relation metadata integrity | SYS-052 | Stable relation ID with provenance/event/status | Missing endpoint or creation event |
| Disputed interpretation coexistence | SYS-053 | Two conflicting interpretations remain visible | Last-write-wins deletes earlier interpretation |
| Applicability context | SYS-054 | Same rule evaluated across dates/jurisdictions/conditions | Global Boolean overrides local scope |
| Original language and translation | SYS-055 | Translation linked to unchanged source text | Translation replaces source wording |
| Split/merge lineage | SYS-056 | One-to-many and many-to-one crosswalk | Split/merge loses predecessor evidence |
| Itemization granularity | SYS-057 | All in-scope units itemized or explicitly unitemized | Addressable unit silently absent |
| Multidimensional counts | SYS-058 | Counts reconcile by all required dimensions | Section/item totals do not reconcile |
| Duplicate resolution | SYS-059 | Candidate duplicate resolved with traceable decision | Similarity auto-deletes item |
| Repeatability | SYS-060 | Same pinned inputs produce comparable run | Tool/config drift hidden as identical result |
| Completeness reconciliation | SYS-061 | Source inventory matches item registry with exceptions resolved | Inventory omits source units and self-validates |
| Denominator/exclusion control | SYS-062 | Authorized exclusion visible in gross/adjusted coverage | Unauthorized or hidden denominator reduction |

A complete acceptance plan must add exact fixtures, runner/environment, raw outputs, expected results, and evidence retention rules before execution.

## 7. Research limitations and unresolved decisions

- No owner-approved universal entity schema or relation registry was found.
- No formal endpoint/cardinality/direction/transitivity semantics for SYS-051 relations were found.
- No approved vocabulary for interpretations, disputes, applicability, translation, itemization, extraction status or exclusion reasons was found.
- “Addressable source unit” and source-item granularity are not defined.
- No source-structure inventory method or independent completeness oracle is approved.
- No exact reproducibility envelope or nondeterministic-run comparison policy is defined.
- No duplicate taxonomy or resolution authority is approved.
- No single authoritative denominator/exclusion policy is established across SYS-034 and SYS-062.
- RDF/OWL/SKOS/SHACL are candidate conceptual references, not chosen implementation technologies.
- No code, executable tests or runtime data-model validation was performed.

## 8. Decision record

**Decision:** Is SYS-049–SYS-062 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-02/PH-03 roadmap work items; W3C RDF 1.1, OWL 2, SKOS, SHACL and PROV recommendations/specifications; NARA digitization completeness guidance as a domain-specific analogy.

**Assumptions:** NCVES requires a domain-neutral graph of source statements, interpretations, requirements, research items, roadmap tasks and evidence. This follows the contract's stated goals but does not imply a graph database implementation.

**Material risks:** semantic conflation; relation-type ambiguity; accidental inference of equivalence or transitivity; premature dispute resolution; context-insensitive applicability; translation replacing original language; split/merge lineage loss; incomplete source itemization; duplicate deletion; non-repeatable runs; self-referential completeness checks; hidden denominator manipulation.

**Counterevidence considered:** A simpler generic record/edge model may be cheaper initially, but it does not enforce endpoint semantics or preserve relation provenance. OWL alone is insufficient for required-field and closed-world completeness checks. SHACL can validate structure but cannot prove semantic truth or that the source inventory is exhaustive. A graph store is not mandatory if relational constraints and traceability provide equivalent guarantees.

**Alternative:** Begin with a domain-neutral relational model and explicit relation registry, then evaluate graph/RDF interchange only where interoperability or reasoning justifies it. Use structural validation plus independent source-to-item reconciliation.

**Conditions to change verdict:** Owner-approved entity/relation schemas; source-unit granularity; applicability and dispute policy; translation and split/merge semantics; duplicate and exclusion authority; deterministic/reproducibility rules; representative multi-domain conformance tests; independent review when requested.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 10. Rev0.2.1 correction record

- This revision supersedes the original B06 report Rev0.1.0 for source-identity metadata while preserving the original unchanged.
- The SHACL title/URL mismatch is split into the historical reported record, the URL-identified 2017 Recommendation, and the separate SHACL 1.2 Working Draft.
- The matrix Rev0.2.0 cites B06-S-04-STABLE for SYS-052, SYS-058 and SYS-061. The original researcher's intent remains UNKNOWN.
- The unpinned NASA waiver analogy in SYS-062 is not relied upon. The original Rev0.1.0 text remains historical and unaltered.
- The original roadmap Rev1.0.0 remains the historical research baseline; Roadmap Rev1.2.0 is a current candidate alignment target only.
- This report is the corrected B06 report revision. A separate artifact-identity correction addendum records a mislabelled publication at the Rev0.2.0 filename; that file is not this report and must not be relied upon.

**End of B06 Research Batch 06 Rev0.2.1 DRAFT.**

## 9. Sources

### Primary and authoritative sources

- **S-01 — W3C RDF 1.1 Concepts and Abstract Syntax.** https://www.w3.org/TR/rdf11-concepts/  
  Defines RDF graph/triple concepts, resource identity and language-tagged literals.
- **S-02 — W3C OWL 2 Web Ontology Language Primer, Second Edition.** https://www.w3.org/TR/owl2-primer/  
  Explains ontology classes, individuals, properties, formal semantics, and the open-world assumption; explicitly notes OWL is not a syntax-validation schema or database framework.
- **S-03 — W3C SKOS Simple Knowledge Organization System Reference.** https://www.w3.org/TR/skos-reference/  
  Defines hierarchical, associative and mapping relations, including broader/narrower, related, closeMatch and exactMatch, with distinct semantics and integrity conditions.
- **B06-S-04-REPORTED — Historical mismatch.** B06 Rev0.1.0 titled this source “SHACL 1.2 Core” but supplied https://www.w3.org/TR/shacl-core/, which identifies the 2017 SHACL Recommendation. This historical record is not treated as one coherent source identity.
- **B06-S-04-STABLE — Shapes Constraint Language (SHACL).** W3C Recommendation; 2017-07-20. https://www.w3.org/TR/2017/REC-shacl-20170720/  
  This is the publication identified by the URL printed in B06 Rev0.1.0 and used for the corrected matrix rows SYS-052, SYS-058 and SYS-061.
- **B06-S-04-WD — SHACL 1.2 Core.** W3C Working Draft; 2026-12-17. https://www.w3.org/TR/shacl12-core/  
  Separate non-final publication. No evidence establishes that the original B06 researcher consulted this Working Draft; it is not substituted for the 2017 Recommendation.
- **S-05 — W3C PROV-O: The PROV Ontology.** https://www.w3.org/TR/prov-o/  
  Supports provenance among entities, activities and agents, including derivation, attribution, association and delegation.
- **S-06 — W3C PROV-DM: The PROV Data Model.** https://www.w3.org/TR/prov-dm/  
  Defines provenance concepts, collections, derivation and responsibility.
- **S-07 — U.S. National Archives and Records Administration, Digitization Quality Management Guide (2023).** https://www.archives.gov/files/records-mgmt/policy/digitization-quality-mgmt-guide.pdf  
  Domain-specific guidance for record inventory, completeness, missing records, metadata quality and validation.

### 10.1 Source metadata and provenance supplement (review-only)

This successor revision preserves the original B06 source list and adds a structured metadata view across the two companion source registers. The tables are a traceability supplement; they do not retroactively attribute review sources to the original researcher. The reported SHACL mismatch, stable Recommendation and Working Draft remain separate records.

**Companion registers:**  
- `NCVES_PH00_RESEARCH_SOURCE_REGISTER_SYS035_SYS050_Rev0.2.0_DRAFT.csv` (SYS-049/SYS-050 source scope)  
- `NCVES_PH00_RESEARCH_SOURCE_REGISTER_SYS051_SYS062_Rev0.1.0_DRAFT.csv` (SYS-051…SYS-062 source scope)

**Companion review matrices:**  
- `NCVES_PH00_RESEARCH_REVIEW_SYS035_SYS050_MATRIX_Rev0.2.0_DRAFT.csv`  
- `NCVES_PH00_RESEARCH_REVIEW_SYS051_SYS062_MATRIX_Rev0.1.0_DRAFT.csv`

| Source ID | Title / Publisher | Version / date | Official URL | Access date | Claim locator | Verification / caveat |
|---|---|---|---|---|---|---|
| B05-S-01 / B06-S-05 | PROV-O: The PROV Ontology / W3C | W3C Recommendation; 2013-04-30 | https://www.w3.org/TR/prov-o/ | 2026-12-29 | Entity, Activity, Agent; derivation, attribution, usage and association properties | VERIFIED; Does not define NCVES-specific authority classes, lifecycle or acceptance rules |
| B05-S-05 / B06-S-07 | Digitization Quality Management Guide / U.S. National Archives and Records Administration | October 2023 | https://www.archives.gov/files/records-mgmt/policy/digitization-quality-mgmt-guide.pdf | 2026-12-29 | Quality management planning, quality control/inspection, completeness and digitization quality measures | VERIFIED; US federal records context; comparative guidance only, not universal law or NCVES acceptance criteria |
| B06-S-01 | RDF 1.1 Concepts and Abstract Syntax / W3C | W3C Recommendation; 2014-02-25 | https://www.w3.org/TR/rdf11-concepts/ | 2026-12-29 | RDF graph/triple concepts; resources and literals | VERIFIED; Does not require NCVES to implement RDF as its storage technology |
| B06-S-02 | OWL 2 Web Ontology Language Primer, Second Edition / W3C | W3C Recommendation; 2012-12-11 | https://www.w3.org/TR/owl2-primer/ | 2026-12-29 | Classes, properties, individuals, reasoning and open-world semantics | VERIFIED; Does not prescribe NCVES-specific entity types or implementation |
| B06-S-03 | SKOS Simple Knowledge Organization System Reference / W3C | W3C Recommendation; 2009-08-18 | https://www.w3.org/TR/skos-reference/ | 2026-12-29 | Concept schemes and semantic/mapping relations | VERIFIED; SKOS is a taxonomy vocabulary, not a complete requirement/provenance ontology |
| B06-S-04-REPORTED | SHACL 1.2 Core (as titled in B06 source list) / W3C | Reported as SHACL 1.2 Core; URL resolves to SHACL 2017 Recommendation | https://www.w3.org/TR/shacl-core/ | 2026-12-29 | SHACL 2017 Recommendation, not SHACL 1.2 Core | IDENTITY_MISMATCH; Title/version and URL do not identify the same publication |
| B06-S-04-STABLE | Shapes Constraint Language (SHACL) / W3C | W3C Recommendation; 2017-07-20 | https://www.w3.org/TR/2017/REC-shacl-20170720/ | 2026-12-29 | SHACL validation shapes and constraints | VERIFIED; Not SHACL 1.2 Core |
| B06-S-04-WD | SHACL 1.2 Core / W3C | Working Draft; 2026-12-17 | https://www.w3.org/TR/shacl12-core/ | 2026-12-29 | Current SHACL 1.2 Core Working Draft | VERIFIED_DRAFT; Working Draft, not a W3C Recommendation; do not treat as normative acceptance basis |
| B06-S-06 | PROV-DM: The PROV Data Model / W3C | W3C Recommendation; 2013-04-30 | https://www.w3.org/TR/prov-dm/ | 2026-12-29 | PROV data model: Entity, Activity, Agent and provenance relations | VERIFIED; Does not prescribe NCVES workflow or lifecycle |
| INT-SC-0.3.0 | NCVES Universal System Contract / NCVES | Rev0.3.0; Git blob e6a0bf2f11ac32467db93595202566b9e96cc575 | https://github.com/2nw8m4zf5y-jpg/NCVES/blob/engineering/ncves-ph00-layer00-rev050-20261226/specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md | 2026-12-30 | §5.1 and §6.1 | PINNED_DRAFT_INTERNAL_SOURCE; Working contract copy is DRAFT / Owner approval required; used only as pinned source text, not as approved normative authority. |
| INT-RM-1.2.0 | NCVES Universal Roadmap / NCVES | Rev1.2.0; Git blob dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7 | https://github.com/2nw8m4zf5y-jpg/NCVES/blob/engineering/ncves-ph00-layer00-rev050-20261226/specifications/NCVES_UNIVERSAL_ROADMAP_Rev1.2.0.md | 2026-12-30 | PH-02 and PH-03 work-item definitions; exact RM-NCVES-PH-02-WI-* and RM-NCVES-PH-03-WI-* identifiers | PINNED_DRAFT_INTERNAL_SOURCE; Working roadmap is DRAFT / Owner review required / non-normative; candidate mapping only. |
| B06-S-05 | PROV-O: The PROV Ontology / W3C | W3C Recommendation; 2013-04-30 | https://www.w3.org/TR/prov-o/ | 2026-12-30 | Entity, Activity, Agent; wasDerivedFrom, wasAttributedTo, wasGeneratedBy, wasAssociatedWith | VERIFIED_DIRECT_OFFICIAL_SOURCE; Provides a provenance vocabulary, not complete NCVES relation lifecycle or mandatory metadata rules. |
| B06-S-07 | Digitization Quality Management Guide / National Archives and Records Administration | 2023-10 | https://www.archives.gov/files/records-mgmt/policy/digitization-quality-mgmt-guide.pdf | 2026-12-30 | pp. 12–14; Records completeness: inventory-based accounting, source/output comparison, missing-page documentation | VERIFIED_DIRECT_OFFICIAL_SOURCE; Domain-specific NARA guidance; useful analogy only, not universal NCVES policy. |

**Provenance boundary:** B06-S-04-REPORTED preserves the original title/URL mismatch; B06-S-04-STABLE and B06-S-04-WD are distinct publications. The WD is not a Recommendation. The NASA analogy and NIST repeatability claims removed in Rev0.2.2 remain disavowed; no source is retroactively attributed. Original Rev0.2.2 remains immutable.

### Applicability note

These sources provide modeling and validation patterns. They do not mandate a particular NCVES storage engine or data serialization. W3C OWL semantics, SHACL structural validation, and source-to-item completeness reconciliation solve different problems and must not be treated as substitutes for one another.


## 11. Rev0.2.4 source and mapping correction record

- The unreferenced NIST claim in SYS-060 has been removed. No NIST source is claimed or relied upon in this revision.
- The SYS-057 roadmap references use exact IDs RM-NCVES-PH-02-WI-002 and RM-NCVES-PH-03-WI-004.
- ODR-REQ-003 Option B is applied. The additional RM-NCVES-PH-03-WI-003 candidate for SYS-056/SYS-059 is rejected. This successor removes WI-003 from active evidence and candidate-mapping claims; the prior Rev0.2.3 references are preserved as historical context only. Requirements Register and Roadmap remain unchanged. Candidate mappings remain those in the Requirements Register and are still proposed/unapproved.
- Rev0.2.4 is a working-branch successor. The dedicated B06 research branch remains at the original Rev0.1.0 baseline; no dedicated-branch publication or promotion is claimed.
- The corrected B06 evidence matrix Rev0.2.1 carries explicit source IDs and removes the unsupported NIST claim.

**End of B06 Research Batch 06 Rev0.2.4 DRAFT.**


**Revision note:** This is a non-normative successor. It applies ODR-REQ-003 Option B by removing WI-003 from active SYS-056/SYS-059 evidence and candidate-mapping claims; the prior Rev0.2.3 is preserved unchanged as history. Requirement verdicts and normative status are unchanged.
