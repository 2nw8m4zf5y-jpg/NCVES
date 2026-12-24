# NCVES PH-00 Research Batch 12 — SYS-140 through SYS-147

**Document ID:** NCVES-PH00-RESEARCH-B12-20261224  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Research branch:** `research/ncves-ph00-group12-sys140-sys147-20261224`  
**Normative effect:** NONE  
**Primary verdict:** CONDITIONAL  
**Scope:** NCVES-SYS-140 through NCVES-SYS-147 (8 requirements)

## 1. Executive conclusion

This group defines evidence transformation lineage, integrity verification, custody, reviewer-inspectable evidence bundles, reproduction packages, freshness and lawful retention exceptions.

The core conclusion is that evidence must be treated as a lifecycle of identifiable objects and activities. Every transformation must link its exact input and output, method/version, actor, time and integrity reference. A transformed artifact is not the original observation. The record must preserve the lineage between them.

Integrity checking must be scoped to a declared threat model and detect more than byte modification. It must also detect truncation, substitution and missing records. A digest can detect changes relative to a trusted baseline, but a digest alone does not establish who created the artifact, whether the source was authentic, who held it, whether custody was uninterrupted, or whether it is legally admissible.

Evidence custody, storage, access, export and deletion need governed and auditable workflows. A reviewer bundle must be inspectable without undocumented chat/session context. It should include a manifest, source pins, method versions, relevant inputs, procedures, outputs, integrity data, provenance, Oracle and review records where applicable, plus known limitations and access restrictions.

Reproduction packages should preserve the inputs and procedures necessary to repeat or meaningfully reconstruct the work, subject to lawful access constraints. Where restricted material cannot be included, the package must state why, identify an authorized reference and provide retrieval instructions only where permitted. A missing artifact must never be silently replaced with a summary.

Evidence freshness is not a fixed age threshold for every artifact. It must be evaluated against source revisions, tool/model changes and applicable validity periods. A change may invalidate some evidence, leave other evidence applicable, or require revalidation. Freshness decisions need explicit rules and event history.

**Requirement-level preliminary verdicts**
- SYS-140: CONDITIONAL
- SYS-141: CONDITIONAL
- SYS-142: CONDITIONAL
- SYS-143: CONDITIONAL
- SYS-144: CONDITIONAL
- SYS-145: CONDITIONAL
- SYS-146: CONDITIONAL
- SYS-147: CONDITIONAL

The group is not ready for acceptance. The register rows remain `PROPOSED_CANDIDATE`, `DRAFT_INPUT_ONLY`, and `INCOMPLETE_DRAFT`. This research does not change those statuses.

## 2. Baseline, authority, and method

### 2.1 Pinned inputs

- Universal System Contract Rev0.3.0, Git blob `e6a0bf2f11ac32467db93595202566b9e96cc575`, §12.1.
- System Requirements Register Rev0.1.0 DRAFT, Git blob `48ba9c818ce27ba001fef303e790782f726b39fe`, rows SYS-140–SYS-147.
- Roadmap at Batch 11 intake, Git blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`, PH-06 work items.
- PH-00 research batches 01–11, retained in the source branch history.

### 2.2 Research questions

- RQ-01: What minimum metadata makes transformations traceable?
- RQ-02: What integrity checks detect modification, truncation, substitution and missing records?
- RQ-03: What can a digest prove, and what must remain a separate authenticity/custody claim?
- RQ-04: What custody, access, export and deletion events must be auditable?
- RQ-05: What makes an evidence bundle independently inspectable?
- RQ-06: What must a reproduction package contain under access restrictions?
- RQ-07: How should evidence freshness respond to source, tool/model and validity changes?
- RQ-08: What is required when evidence cannot lawfully or practically be retained?

### 2.3 Research method and sources

Each requirement was assessed against:
- exact declaration in Contract Rev0.3.0 and the pinned register;
- PH-06 evidence-record, transformation, integrity, custody, bundle and reproduction work items;
- IETF RFC 8493 BagIt packaging specification;
- PREMIS preservation metadata data dictionary;
- NIST SP 800-86 digital-forensics guidance;
- Library of Congress digital-preservation and fixity guidance;
- NIST SP 800-53 audit, access and retention controls.

These sources are design references. RFC 8493 defines a packaging format, not a chain-of-custody or authenticity guarantee. PREMIS describes preservation metadata, not legal admissibility. NIST SP 800-86 is guidance for forensic activities and is not automatically a legal evidence standard in every jurisdiction.

### 2.4 Evidence classes

- FACT: exact contract/register declaration or directly retrieved authoritative source.
- OBSERVATION: directly inspected repository or source content.
- INFERENCE: reasoned conclusion from identified facts.
- PROPOSAL: design or acceptance-test direction requiring owner/legal review.
- UNKNOWN: not established by the available source material.

No evidence store, custody workflow, integrity scanner or reproduction package was executed in this research batch.

## 3. Evidence lifecycle and assurance model

### 3.1 Transformation lineage

Represent each transformation as an activity linking:
- exact input object(s) and revisions;
- exact output object(s) and revisions;
- method/tool ID and version;
- actor identity and role/delegation context;
- timestamp and timezone basis;
- parameters/configuration;
- integrity references for inputs and outputs;
- transformation result, warnings and limitations.

A transformation record must not replace its inputs. Parsing, OCR, normalization, redaction, translation, summarization and conversion produce derivative artifacts with their own identities and provenance.

### 3.2 Integrity checks and declared threat model

Integrity checks should address:
- modification of retained bytes;
- truncation of files, logs, event streams or evidence bundles;
- substitution of one artifact for another;
- omission or loss of expected records;
- manifest alteration;
- duplicate/reordered records where order matters;
- partial transfer or incomplete export.

A file digest alone detects byte changes only relative to a trusted expected digest. Bundle completeness requires a manifest with expected objects, sizes/counts, identifiers and checksums. Event-stream completeness may also require sequence/cursor reconciliation and explicit gap detection.

The threat model should declare adversaries, failure modes, trust boundaries, storage/transport assumptions, key management and residual risks. A passing digest check does not prove that the original input was authentic or that no record was omitted before the baseline was created.

### 3.3 Digest versus authorship, authenticity, custody and admissibility

A digest can support fixity: the current bytes match the bytes represented by a previously recorded digest. It does not by itself prove:
- who created or submitted the artifact;
- whether the artifact came from the claimed source;
- whether the source was authoritative;
- whether the artifact was continuously controlled by an authorized custodian;
- whether the timestamp is trustworthy;
- whether legal rules for admissibility have been satisfied.

Authorship, authenticity and custody need separate evidence such as attributable acquisition events, identity records, custody-transfer logs, trusted timestamps, signatures where appropriate, access controls and documented procedures. Even these controls do not automatically determine legal admissibility; that depends on jurisdiction, context and applicable rules.

### 3.4 Custody, storage, access, export and deletion

The evidence lifecycle should record:
- acquisition and source authority;
- custodian and custody transfers;
- storage location/classification and integrity checks;
- access grants, denials and material access events;
- export package, recipient, purpose, authorization and manifest;
- retention schedule, legal hold and expiry;
- deletion request, authority, scope, execution result and verification;
- backups, replicas and deletion propagation limits.

Deletion must be an authorized event. The system should distinguish logical deletion, access revocation, cryptographic erasure and physical/media-level deletion where relevant. It must not claim complete deletion if backups, replicas or external copies remain outside its control.

### 3.5 Reviewer-inspectable evidence bundles

A bundle should contain a manifest and enough context for a qualified reviewer to inspect the work without relying on undocumented session state:
- bundle ID/version and creation event;
- source pins and exact source locators;
- evidence object IDs and integrity references;
- methods, tools and versions;
- relevant inputs, procedures and configurations;
- raw observations and derived outputs;
- Oracle definition/run and comparison where applicable;
- claim/evidence links and scope;
- verdict, reviewer and owner decision records where applicable;
- known limitations, unresolved items and access restrictions;
- instructions for validating package integrity and navigating its contents.

A bundle may reference restricted artifacts instead of copying them, but must disclose that limitation and the authorized retrieval route where permitted.

### 3.6 Reproduction packages

A reproduction package is more than a report or source-code snapshot. It should preserve the source pins, method versions, configuration, relevant inputs, procedure, outputs and known limitations. Include environment/tool versions and expected-result authority where they materially affect the result.

Where lawful or contractual restrictions prevent inclusion of data, provide a controlled reference, access conditions and retrieval instructions where allowed. If retrieval instructions themselves are restricted, state that fact and identify the responsible custodian or authorization process without disclosing protected details.

### 3.7 Evidence freshness

Freshness should be evaluated by evidence type and claim scope:
- source revision changed;
- method/tool/model version changed;
- configuration or environment changed;
- validity period expired;
- authority or jurisdiction changed;
- evidence was superseded or withdrawn;
- new contradictory evidence appeared.

Not every change invalidates every evidence item. The system needs an impact rule that classifies evidence as current, requires review, stale, superseded or unknown. Each decision must record the trigger, affected claim scope, rule version and revalidation result.

### 3.8 Evidence cannot be retained

When raw evidence cannot be retained, preserve:
- reason for non-retention;
- applicable legal/contractual/policy basis where known;
- authorizing role or decision;
- authorized reference and custodian;
- retrieval instructions where permissible;
- integrity/reference metadata that can lawfully be retained;
- limitation statement describing what the reviewer cannot independently inspect.

A reference to unavailable evidence is not equivalent to possession of the evidence. The report must not imply that the missing artifact was independently inspected if it was not.

## 4. Requirement-by-requirement findings

### SYS-140 — Every transformation identifies input/output/method/version/actor/time/integrity reference

**Declaration:** Every transformation must identify input, output, method/version, actor, time and integrity reference.

**Evidence:** Contract §12.1; W3C PROV-DM/PROV-O; PREMIS preservation events; RFC 8493 manifests.

**Analysis:** Transformation is an activity with identifiable inputs and outputs. A single “processed file” record is insufficient if the original, intermediate and final artifacts cannot be distinguished. Method version and actor/time bind the transformation to an accountable event.

**Failure modes:** output overwrites input; method revision omitted; actor inferred from a filename; output digest recorded but input identity missing; transformation time ambiguous.

**Proposal:** Use an immutable transformation event linking exact input/output object IDs, method/tool version, actor, timestamp, parameters and integrity references.

**Preliminary verdict:** CONDITIONAL. Required fields are explicit, but event schema, actor semantics and integrity-reference format need definition.

**Proposed verification:** Run parsing, OCR, normalization and redaction transformations; verify each input/output pair and method/actor/time record.

### SYS-141 — Integrity checks detect modification, truncation, substitution and missing records

**Declaration:** Evidence integrity checks must detect modification, truncation, substitution and missing records within the declared threat model.

**Evidence:** RFC 8493 defines payload/tag manifests and checksums for package validation; Library of Congress fixity guidance recommends periodic integrity checking; NIST SP 800-86 discusses evidence integrity and forensic handling.

**Analysis:** Hashing a file can detect modification relative to a trusted digest, but truncation, substitution and missing-record detection require expected manifests, sizes/counts, identifiers and sequence or inventory reconciliation. The threat model determines what can be detected and what remains outside scope.

**Failure modes:** file digest verified but expected file omitted; truncated log still has a digest; wrong artifact substituted with its own valid digest; missing records not represented in manifest; integrity check trusts manifest that was altered with payload.

**Proposal:** Validate both payload fixity and manifest completeness; protect manifest integrity separately; reconcile expected versus observed IDs/counts and sequence gaps.

**Preliminary verdict:** CONDITIONAL. Threat-model framing is explicit, but algorithms, manifest authority, coverage and residual-risk reporting need definition.

**Proposed verification:** Modify, truncate, substitute and omit artifacts/records independently; verify each defect is detected and reported under the declared threat model.

### SYS-142 — Digest alone is not proof of authorship/authenticity/custody/admissibility

**Declaration:** A digest alone must not be represented as proof of authorship, authenticity, custody or legal admissibility.

**Evidence:** RFC 8493 uses checksums for package fixity; NIST SP 800-86 treats forensic integrity as a process involving acquisition and handling, not merely a hash; PREMIS records agents and events.

**Analysis:** Digest equality establishes byte-level consistency against a known reference, not the origin or authority of that reference. A hash created after an untrusted artifact was substituted does not authenticate the artifact. Legal admissibility is jurisdiction- and context-specific.

**Failure modes:** “SHA-256 verified” presented as proof of author; no acquisition record; no custody chain; untrusted digest baseline; legal admissibility asserted from checksum.

**Proposal:** Separate fixity, source authenticity, authorship, custody and admissibility claims. Each claim needs its own authority and evidence.

**Preliminary verdict:** CONDITIONAL. The prohibition is clear, but the claim taxonomy and acceptable supporting evidence need definition.

**Proposed verification:** Create a digest-valid artifact with unknown author/source/custody; verify the system reports only fixity and does not infer other claims.

### SYS-143 — Govern and audit custody, storage, access, export and deletion

**Declaration:** Evidence custody, storage, access, export and deletion must be governed and auditable.

**Evidence:** NIST SP 800-53 AU-9/AU-11 and access-control families; NIST SP 800-86 forensic evidence handling; PREMIS events and agents.

**Analysis:** Custody and lifecycle are separate from file integrity. Every meaningful custody transfer, access decision, export and deletion should have actor, time, object, purpose/authority and outcome. Deletion claims must account for backups and replicas.

**Failure modes:** evidence exported without authorization; custody transfer not recorded; deletion is silent; backups remain but report claims total deletion; access logs are modifiable by the same actor without detection.

**Proposal:** Define evidence lifecycle states and event records for acquisition, custody transfer, storage, access, export, retention, legal hold and deletion. Include backup/replica scope and deletion limitations.

**Preliminary verdict:** CONDITIONAL. Governance domains are named, but retention, access roles, deletion semantics and audit protection need owner/legal policy.

**Proposed verification:** Attempt unauthorized access/export/deletion; perform authorized transfer and deletion; verify event history, backup limitations and outcome reporting.

### SYS-144 — Reviewer-inspectable evidence bundles without undocumented session context

**Declaration:** Evidence bundles must be inspectable by another reviewer without undocumented session context.

**Evidence:** RFC 8493 BagIt packaging; PREMIS preservation metadata; PH-06 evidence-bundle work items.

**Analysis:** A bundle must be self-describing enough to reconstruct what was examined and how. It should not depend on private chat memory, hidden tool state, temporary URLs or undocumented filenames. Restricted artifacts may be referenced, but the limitation must be explicit.

**Failure modes:** missing README/manifest; referenced file not included or resolvable; tool output depends on hidden session state; no source pins; no integrity verification instructions; reviewer cannot reproduce the claim chain.

**Proposal:** Define a bundle schema with manifest, navigation guide, source/method pins, evidence objects, transformations, claims, limitations and access restrictions. Validate the bundle in a clean reviewer context.

**Preliminary verdict:** CONDITIONAL. The objective is clear, but bundle schema, required contents and clean-context inspection criteria are not frozen.

**Proposed verification:** Export a bundle, open it in a separate clean workspace with no original chat context, and verify all non-restricted evidence and provenance links resolve.

### SYS-145 — Reproduction package contents subject to access restrictions

**Declaration:** Reproduction packages must include source pins, method versions, configuration, relevant inputs, procedure, outputs and known limitations, subject to access restrictions.

**Evidence:** RFC 8493 package manifests; PREMIS preservation metadata; NASA verification/validation record requirements.

**Analysis:** Reproduction requires exact inputs and procedures. If access restrictions prevent copying an input, the package should preserve an authorized reference and retrieval path where allowed. It must state what cannot be reproduced and why.

**Failure modes:** source link points to “latest”; configuration omitted; procedure missing; output lacks digest; restricted input omitted without disclosure; report claims full reproduction despite inaccessible inputs.

**Proposal:** Create a reproduction manifest with all required components and an explicit restriction/availability status per item. Define reproducibility level and known limitations.

**Preliminary verdict:** CONDITIONAL. Required components are clear, but manifest schema, access states and reproduction-level terminology need definition.

**Proposed verification:** Reproduce from a package in a clean environment; then repeat with restricted inputs and verify limitation reporting is accurate.

### SYS-146 — Evaluate evidence freshness against source revisions, tool/model changes and validity periods

**Declaration:** Evidence freshness must be evaluated against source revisions, tool/model changes and applicable validity periods.

**Evidence:** PREMIS records preservation events and object relationships; NIST AI RMF lifecycle measurement and change-management guidance; PH-06 freshness work items.

**Analysis:** Freshness is claim-specific. A source update may invalidate a legal interpretation; a tool/model update may require rerunning generated analysis; a method update may require review; an unrelated tool update may have no impact. Validity periods vary by evidence type and authority.

**Failure modes:** old evidence shown as current; every model update automatically invalidates all evidence; source revision changes but dependent claims not flagged; no validity period or trigger rule.

**Proposal:** Define freshness policies by evidence type and dependency. Record trigger, affected scope, rule/version, assessment and required revalidation.

**Preliminary verdict:** CONDITIONAL. The dimensions are explicit, but freshness thresholds, dependency propagation and status vocabulary need definition.

**Proposed verification:** Change source revision, model/tool version and validity period independently; verify affected evidence is classified correctly and unrelated evidence is not unnecessarily invalidated.

### SYS-147 — Non-retainable evidence preserves reason, authorized reference, retrieval instructions and limitation

**Declaration:** When evidence cannot be retained, the system must preserve a reason, authorized reference, retrieval instructions where permissible and a limitation statement.

**Evidence:** PREMIS rights/agent/event metadata; NIST SP 800-86 forensic handling; RFC 8493 package manifests can record referenced content and package scope.

**Analysis:** Non-retention may be due to privacy, licensing, confidentiality, security or retention policy. The record must be transparent about what is absent and whether the reviewer can lawfully retrieve it. A reference does not prove current availability or that the evidence was inspected.

**Failure modes:** artifact omitted without reason; unauthorized retrieval instructions disclosed; inaccessible link treated as retained evidence; limitation omitted; reviewer assumes raw source was inspected.

**Proposal:** Use a non-retention exception record with reason, authority, custodian, reference, permitted retrieval instructions, integrity metadata and limitation statement.

**Preliminary verdict:** CONDITIONAL. The required elements are clear, but authority classes, reference validation and handling of prohibited retrieval instructions need policy.

**Proposed verification:** Test privacy/licensing/confidentiality restrictions and unavailable references; verify the exception is transparent and does not overstate evidence availability.

## 5. Cross-requirement risks and interactions

1. **SYS-140 / SYS-141:** Transformation lineage and integrity validation are separate: a digest without input/output mapping is incomplete provenance.
2. **SYS-141 / SYS-142:** Fixity does not prove authorship, authenticity or custody; do not overstate hash evidence.
3. **SYS-143 / SYS-144:** A reviewer bundle must respect custody/access controls and disclose restricted references.
4. **SYS-144 / SYS-145:** An inspectable bundle may not contain all restricted inputs; reproduction package must state exact limitations.
5. **SYS-145 / SYS-146:** Reproduction depends on source/method/tool versions; freshness changes can require a new package or revalidation.
6. **SYS-146 / SYS-147:** If evidence cannot be retained, freshness checks may depend on authorized external retrieval and must disclose availability limitations.
7. **SYS-140 / SYS-139:** Raw observations and normalized derivatives require explicit transformation lineage.
8. **SYS-143 / SYS-132:** Failed/invalid evidence and evaluations cannot be silently deleted; deletion requires governed lifecycle events and retention policy.
9. **SYS-142 / SYS-089:** Owner acceptance of a digest-bearing artifact does not automatically establish authorship or legal admissibility.
10. **SYS-144 / SYS-138:** Bundle navigation must preserve exact claim/scope links, including evidence that challenges the claim.

## 6. Proposed acceptance-test families

These are test proposals only. No test execution is claimed.

| Test family | Target | Minimum positive test | Minimum negative/adversarial test |
|---|---|---|---|
| Transformation lineage | SYS-140 | Exact input/output/method/actor/time/integrity record | Input overwritten or method version missing |
| Integrity completeness | SYS-141 | Manifest and payload pass with complete inventory | Modification/truncation/substitution/omission injected |
| Digest claim boundary | SYS-142 | Digest proves fixity only | Digest presented as authorship/custody proof |
| Evidence lifecycle | SYS-143 | Authorized custody/access/export/deletion events | Unauthorized access/export/delete or incomplete backup deletion |
| Reviewer bundle | SYS-144 | Clean-context reviewer inspects bundle | Hidden chat/session dependency or unresolved reference |
| Reproduction package | SYS-145 | Reproduction from pinned package | Missing source/config/procedure or false full-reproduction claim |
| Evidence freshness | SYS-146 | Source/tool/model/validity changes trigger scoped review | Stale evidence remains current or unrelated evidence invalidated |
| Non-retention exception | SYS-147 | Reason/authority/reference/limits recorded | Missing artifact represented as available evidence |

A complete acceptance plan must add exact fixtures, runner/environment, raw outputs, integrity algorithm/version, threat model and evidence-retention rules before execution.

## 7. Research limitations and unresolved decisions

- No frozen transformation-event schema or integrity-reference standard was found.
- No declared threat model, hash algorithm policy, manifest authority or completeness oracle was approved.
- No policy distinguishes fixity, authenticity, authorship, custody and admissibility claims.
- No evidence custody role matrix, retention schedule, legal-hold policy or deletion semantics were frozen.
- No reviewer-bundle schema or clean-context inspection acceptance criteria were approved.
- No reproduction-level taxonomy or restricted-input reference schema was frozen.
- No freshness thresholds, trigger taxonomy or impact-propagation rules were approved.
- No non-retention authority taxonomy or reference validation policy was approved.
- RFC 8493 is a package format, not proof of authenticity or custody.
- PREMIS is preservation metadata, not a legal admissibility standard.
- NIST SP 800-86 is forensic guidance; jurisdiction-specific legal rules were not researched.
- No integrity scanner, evidence repository, custody workflow or reproduction package was executed.

## 8. Decision record

**Decision:** Is SYS-140–SYS-147 sufficiently specified for acceptance or implementation?

**Primary verdict:** CONDITIONAL.

**Evidence basis:** Pinned Contract Rev0.3.0 and register rows; PH-06 roadmap work items; IETF RFC 8493 BagIt; PREMIS Data Dictionary; NIST SP 800-86; Library of Congress digital-preservation/fixity guidance; NIST SP 800-53 audit and retention controls.

**Assumptions:** NCVES must preserve inspectable, reproducible and integrity-checked evidence across transformations and controlled access boundaries. This follows the contract and Oracle/evidence workstream, but does not select a storage or custody technology.

**Material risks:** transformed artifact replaces raw source; missing/truncated/substituted records go undetected; digest overstated as authenticity; ungoverned access/export/deletion; reviewer bundles depend on hidden session context; reproduction package omits key inputs; stale evidence remains current; non-retained evidence is represented as inspected.

**Counterevidence considered:** Full retention of every raw artifact may be prohibited or disproportionate; the requirement permits authorized references and explicit limitations. A hash is valuable for fixity but insufficient for authenticity/custody. A package manifest can prove package completeness relative to its own inventory, but not that the inventory included every expected record.

**Alternative:** Use immutable evidence-object IDs, transformation events, package manifests, explicit custody/access events and freshness policies. Keep legal admissibility and authenticity claims separate from technical fixity checks.

**Conditions to change verdict:** Owner/legal-approved evidence lifecycle and threat model; transformation and integrity schemas; custody/access/export/deletion policies; reviewer-bundle and reproduction manifest; freshness and non-retention policies; representative integrity and clean-context tests; independent review when requested.

**Current status:** PRELIMINARY RESEARCH COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.

## 9. Sources

### Primary and authoritative sources

- **S-01 — IETF RFC 8493, The BagIt File Packaging Format (V1.0).** https://www.rfc-editor.org/rfc/rfc8493.html  
  Defines package structure, payload manifests and checksum validation; it does not establish source authenticity or legal chain of custody.
- **S-02 — PREMIS Data Dictionary for Preservation Metadata, Version 3.0.** https://www.loc.gov/standards/premis/v3/  
  Defines preservation metadata for Objects, Events, Agents and Rights.
- **S-03 — NIST SP 800-86, Guide to Integrating Forensic Techniques into Incident Response.** https://csrc.nist.gov/pubs/sp/800/86/final  
  Provides guidance on forensic acquisition, examination, analysis and reporting, including evidence integrity considerations.
- **S-04 — Library of Congress, Digital Preservation and Fixity.** https://www.loc.gov/preservation/digital/formats/fdd/fixity.html  
  Explains fixity/integrity checking and the role of checksums in digital preservation.
- **S-05 — NIST SP 800-53 Rev.5, Audit and Accountability / Media Protection controls.** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final  
  Provides controls relevant to audit information protection, retention, access and media handling.
- **S-06 — Library of Congress, Recommended Formats Statement and Sustainability of Digital Formats.** https://www.loc.gov/preservation/digital/formats/  
  Provides preservation context for format sustainability and long-term access.

### Applicability note

These sources support packaging, preservation metadata, fixity and forensic handling. None alone proves legal admissibility, continuous custody or authenticity. Those claims require jurisdiction- and process-specific evidence and review.
