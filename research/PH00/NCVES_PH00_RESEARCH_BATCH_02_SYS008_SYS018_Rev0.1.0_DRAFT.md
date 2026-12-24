# NCVES PH-00 Research Batch 02 — SYS-008 through SYS-018

**Document ID:** NCVES-RES-PH00-B02-001  
**Revision:** 0.1.0  
**Status:** PRELIMINARY RESEARCH / DRAFT / OWNER AND DOMAIN REVIEW REQUIRED  
**Normative effect:** NONE  
**Research date:** 2026-12-24  
**Target:** NCVES Universal Research Platform  
**Research branch:** `research/ncves-ph00-group02-sys008-sys018-20261224`  
**Research base SHA:** `6df0e3afe4338d2065d7df13d88978081f9ab624`  
**Prior batch:** `research/ncves-ph00-group01-sys001-sys007-20261224`, HEAD `6df0e3afe4338d2065d7df13d88978081f9ab624`  
**Contract input:** `specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.3.0.md`, blob `e6a0bf2f11ac32467db93595202566b9e96cc575`  
**Requirement register input:** `specifications/requirements/NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv`, blob `48ba9c818ce27ba001fef303e790782f726b39fe`  
**Traceability input:** `specifications/traceability/NCVES_UNIVERSAL_SYSTEM_CONTRACT_TRACEABILITY_Rev0.3.0.csv`, blob `05ba18d3297d5ca7704c451868cb8a361de22b81`  
**Roadmap input:** `2nw8m4zf5y-jpg/Documents/ncves отчеты/дорожные карты/NCVES_UNIVERSAL_ROADMAP_Rev1.2.0.md`, branch `docs/ncves-universal-roadmap-rev1.2.0-20261224`, commit `aa3dddb8358e4bca99c5c4003619daccf807d611`, blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`.

## 1. Executive conclusion

**Scope:** NCVES-SYS-008 through NCVES-SYS-018, exactly as declared in Contract Rev0.3.0. The source contract and roadmap are both DRAFT / NON-NORMATIVE; this research does not approve either.

**Preliminary group verdict: CONDITIONAL.** All eleven principles have a defensible systems-engineering rationale, but several need operational definitions, explicit boundary conditions, and acceptance criteria before they can serve as implementation-ready requirements.

Most important conclusions:

1. **Domain neutrality is not an empty or unconstrained core.** The core needs a small stable domain-independent metamodel and typed extension points. The test is whether materially different subject families can be represented without adding domain-specific core fields or code.
2. **Method-pack extensibility creates a trust boundary.** Versioning and conformance tests alone are insufficient. Packs also need declared capabilities, least-privilege permissions, compatibility constraints, provenance, dependency and licensing declarations, isolation, revocation, and failure containment.
3. **Human authority, independent challenge, and independence assurance are three different controls.** SYS-010 allocates decision authority; SYS-011 guarantees an effective opportunity to challenge; SYS-016 tests whether the claimed independence is real and records common-mode limitations.
4. **Reproducibility is not necessarily deterministic replay.** Record the source baseline, method and tool versions, configuration, environment, inputs, relevant outputs, and limitations. Separate exact replay, procedural reproducibility, and independent reproduction. Do not promise replay where privacy, IP, source availability, or stochastic services prevent it.
5. **Append-only history is a logical property, not automatically tamper-proof storage.** Hash chains or Merkle proofs can make alteration detectable relative to a trusted checkpoint, but do not alone prove authorship, prevent truncation, or prevent split views. Append-only history must coexist with lawful retention and deletion.
6. **Least complexity and visible failure need measurable tests.** “Simplest” is not a standalone metric. Compare viable alternatives against verified needs, coupling, failure modes, operational burden, security, cost, and maintainability. Failure reporting must expose enough for recovery without leaking secrets or sensitive data.
7. **Reversibility is not always possible.** Require versioning, migration, compatibility, tested rollback where feasible, and a documented compensating/recovery strategy for irreversible or externally visible changes.
8. **SYS-018 is unusually broad.** Privacy, confidentiality, data retention, copyright, licensing, database rights, trade secrets, and permitted AI processing are related but not identical. A universal core should represent policy and restrictions without embedding one jurisdiction’s law or one license model.

No normative contract, requirement register, traceability mapping, roadmap, acceptance suite, or Owner Decision was modified. Recommendations remain PROPOSED research findings only. No independent audit was performed, as requested.

## 2. Research charter and method

### Objective
Evaluate whether SYS-008–SYS-018 are distinct, well-founded, universal-platform appropriate, operationally testable, and consistent with the current proposed roadmap.

### Research questions
- RQ-08: What belongs in a domain-neutral core, and what belongs in extensions?
- RQ-09: What governance and technical controls make a method pack safely extensible?
- RQ-10: How should owner and professional authority be preserved?
- RQ-11: What makes a challenge process meaningful and independent?
- RQ-12: What evidence is needed to reproduce material research?
- RQ-13: What guarantees and limitations attach to append-only decision history?
- RQ-14: How can architectural simplicity be evaluated without reducing it to a slogan?
- RQ-15: What must a visible failure state expose, and what must it conceal?
- RQ-16: How should independence be assessed across common-mode dimensions?
- RQ-17: What does reversibility require for schemas, interfaces, methods, and persisted data?
- RQ-18: How should privacy and IP constraints be represented across jurisdictions and source types?

### Method
Primary-source review of official standards-body material, technical RFCs, W3C specifications, NIST guidance, and applicable legislation. Findings are assessed for source scope, status, applicability, counterexamples, and limitations. Full paywalled standards are not represented as fully inspected where only official abstracts/previews were available.

### Roadmap alignment
The current Roadmap Rev1.2.0 identifies PH-00-WI-003 and WI-005 for supported subjects, exclusions, measurable outcomes, and stopping rules; PH-02-WI-001–005 for the universal domain model; PH-05-WI-004 for append-only status events; PH-06-WI-001–006 for evidence and reproducibility; PH-07-WI-001–005 for extension architecture; PH-08-WI-004 for Oracle independence; PH-09-WI-001 and WI-006 for service boundaries and bounded execution; PH-11 for security/privacy/permissions. These are roadmap-level relationships, not approved requirement-to-WI assignments.

## 3. Source inventory and applicability

### E-01 — ISO/IEC/IEEE 42010:2022, Architecture Description
Publisher: ISO / IEC / IEEE. Edition 2, November 2022.  
Official source: https://www.iso.org/standard/74393.html  
Inspected: official scope and abstract only.  
Supports: architecture descriptions can apply across software, systems, enterprises, product lines, services, technologies, and business domains; distinguishes an entity’s architecture from its architecture description.  
Limit: full normative text was not inspected; do not claim conformity. It does not prescribe NCVES’s core data model or extension architecture.

### E-02 — NIST SP 800-160 Vol. 1 Rev. 1, Engineering Trustworthy Secure Systems
Publisher: NIST. 2022.  
Official PDF: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v1r1.pdf  
Inspected: structured decomposition and composition; modularity, layering, partially ordered dependencies.  
Supports: complexity management through cohesive modules, well-defined interfaces, and dependency structures.  
Limit: systems-security engineering guidance, not a universal proof that more modularity is always better.

### E-03 — NIST SP 800-53 Rev. 5, Security and Privacy Controls for Information Systems and Organizations
Publisher: NIST. 2020, with subsequent updates.  
Official PDF: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf  
Inspected: security/privacy engineering principles discussion of modularity and partially ordered dependencies.  
Supports: decomposition and layering can help manage complexity, privilege, trust boundaries, and dependencies.  
Limit: control catalogue is risk- and organization-tailored; it is not automatically mandatory for NCVES.

### E-04 — W3C, Architecture of the World Wide Web, Volume One
Publisher: W3C. W3C Recommendation, 2004.  
Official source: https://www.w3.org/TR/webarch/  
Inspected: orthogonal specifications, extensibility, error-recovery principles.  
Supports: separating concerns allows independent evolution; extensibility can promote evolution while preserving interoperability; error recovery should not silently choose on a user’s behalf where consent is required.  
Limit: Web architecture principles are informative analogies, not a complete plugin-security standard.

### E-05 — NIST Privacy Framework 1.1
Publisher: NIST. Published 2026-12-08.  
Official PDF: https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.40.pdf  
Official practice pages: https://www.nist.gov/privacy-framework/privacy-framework-11-privacy-risk-management-practices  
Inspected: introduction and privacy-risk management overview.  
Supports: voluntary, scalable, technology-, sector-, law-, and jurisdiction-agnostic privacy-risk management; privacy should be considered during system/product/service design.  
Limit: voluntary framework, not law or certification; a framework profile does not itself establish legal compliance.

### E-06 — Regulation (EU) 2016/679 (GDPR), Article 5
Publisher: European Union.  
Official text: https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/  
Inspected: Article 5 principles, including purpose limitation, data minimisation, accuracy, and storage limitation.  
Supports: where GDPR applies, personal-data processing must be purpose-bound and limited to what is necessary; storage must be limited under the regulation.  
Limit: only relevant where the regulation applies. This research is not a jurisdiction-specific legal determination and does not apply GDPR globally.

### E-07 — RFC 9162, Certificate Transparency Version 2.0
Publisher: IETF. December 2021. Experimental RFC.  
Official source: https://www.rfc-editor.org/rfc/rfc9162.html  
Inspected: append-only Merkle tree, consistency proofs, signed tree heads, and limitations concerning inconsistent views.  
Supports: a technical pattern for proving consistency between earlier and later append-only log states.  
Limit: the RFC is designed for public TLS certificate transparency; adapting its mechanisms to NCVES requires a separate threat model. Merkle structures do not by themselves prove truth, authorization, authorship, or non-truncation against all adversaries.

### E-08 — RFC 8785, JSON Canonicalization Scheme
Publisher: IETF. June 2020. Informational RFC.  
Official source: https://www.rfc-editor.org/rfc/rfc8785.html  
Inspected: canonical JSON serialization for repeatable hashing/signing.  
Supports: canonicalization helps producer and consumer obtain consistent byte representations for cryptographic operations.  
Limit: canonicalization does not authenticate the author, establish correctness, or protect a key.

### E-09 — W3C Privacy Principles
Publisher: W3C. 2024 Note.  
Official source: https://www.w3.org/TR/2024/DNOTE-privacy-principles-20240218/  
Inspected: privacy principles overview and distinction between platform architecture and jurisdictional law.  
Supports: privacy is shaped by both technical architecture and applicable laws; neither substitutes for the other.  
Limit: W3C Note, not a binding legal instrument.

### E-10 — NIST Glossary, “Minimization”
Publisher: NIST CSRC.  
Official source: https://csrc.nist.gov/glossary/term/minimization  
Inspected: glossary definition and cited source context.  
Supports: limit collection, use, processing, storage, and disclosure of PII to what is relevant and necessary for a legally authorized purpose.  
Limit: glossary definition is source-context dependent and should not be treated as a complete privacy program.

### E-11 — NIST AI Risk Management Framework 1.0
Publisher: NIST. NIST AI 100-1, January 2023.  
Official PDF: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf  
Inspected in Batch 01; reused here only for the already-reviewed themes of governance, documented measurement, transparency, and evaluation.  
Limit: voluntary AI risk framework; not a universal delegation-of-authority standard. Draft SI RMF 2.0 was released in December 2026 and is not substituted silently for the 1.0 source used here.

## 4. Requirement-by-requirement findings

### NCVES-SYS-008 — Domain neutrality
**Preliminary verdict: CONDITIONAL / WELL-FOUNDED.**

A universal core should not encode one domain’s ontology, legal vocabulary, or workflow as mandatory. However, complete absence of a common model is not neutrality; it would prevent reliable identity, provenance, status, and traceability. The appropriate design is a small stable core of generic entities and relations, with domain semantics carried by explicit, versioned extensions.

**Proposed operational criteria**
- Define a minimum domain-independent core and a list of prohibited domain-specific assumptions.
- Test at least three materially different subject families, including one non-contract and one non-software subject.
- Run the same core operations (ingest, identify, link, scope, status, export) against each fixture.
- Require that adding a new family does not require adding family-specific fields or branches to the core.
- Record where a family cannot be represented without extension; do not force a false fit.

**Counterexample / risk:** A “universal” schema that merely renames NCGS concepts into generic-sounding labels remains domain-specific. Conversely, an empty schema with arbitrary JSON blobs is technically flexible but loses typed validation and meaningful interoperability.

### NCVES-SYS-009 — Controlled specialization
**Preliminary verdict: CONDITIONAL / WELL-FOUNDED.**

Versioned method packs are a sound separation mechanism, but versioning and conformance tests do not control executable trust or permissions. A pack may parse untrusted content, invoke models, access data, or produce decisions. It therefore needs an explicit trust and capability boundary.

**Proposed operational criteria**
- Immutable pack identity and revision; publisher/maintainer identity; provenance and integrity.
- Manifest declaring supported core/API/schema versions, subject families, capabilities, inputs/outputs, dependencies, resource needs, and limitations.
- Explicit permissions and least-privilege grants; no implicit access to unrelated project data, secrets, network, or filesystem.
- Isolation and resource limits appropriate to pack risk.
- Conformance, compatibility, negative-permission, malformed-input, and failure-containment tests.
- Revocation, deprecation, update, rollback, and session pinning rules.
- License/IP declarations and restrictions for pack code, data, and bundled methods.

**Counterexample / risk:** An extension interface that allows a pack to modify core records or grant itself privileges defeats controlled specialization. A purely declarative pack may not need the same isolation as executable code; controls should be risk-proportionate.

### NCVES-SYS-010 — Human authority
**Preliminary verdict: CONDITIONAL / WELL-FOUNDED.**

The requirement correctly reserves owner-controlled decisions and professional judgments to authorized humans, but “authorized humans” is underspecified. The system needs an authority model, not a generic human-confirmation button.

**Proposed operational criteria**
- Identify decision classes (normative approval, scope, risk acceptance, professional interpretation, release, access, deletion).
- For each class define the authorized role, required competence where relevant, scope, delegation limits, conflict rules, expiry/revocation, and appeal/escalation path.
- Keep automated recommendations separate from authorized decisions.
- Require explicit evidence and exact revision identity for approvals.
- Permit bounded automation only where the owner has explicitly delegated the action under a recorded policy; no self-granting authority.
- Test unauthorized, expired, out-of-scope, conflicting, and revoked authority.

**Counterexample / risk:** A human can be present but lack competence, authority, independence, or relevant information. A confirmation click is not proof of informed or valid judgment.

### NCVES-SYS-011 — Independent challenge
**Preliminary verdict: CONDITIONAL / WELL-FOUNDED.**

A critical conclusion must be challengeable by a reviewer who did not produce it. “Open to challenge” must mean effective access to relevant source, method, evidence, assumptions, and limitations, not merely permission to leave a comment.

**Proposed operational criteria**
- Define risk tiers and which claims require challenge.
- Provide reviewer access to the exact claim, source pins, method version, raw observations, evidence, and known limitations.
- Record reviewer identity, declared role/competence, authorship relation, conflict disclosures, scope, and evidence examined.
- Preserve challenge, response, unresolved objection, adjudication, and disposition as separate events.
- Keep review read-only against the target baseline where required.
- Do not require a separate reviewer for every low-risk or trivial claim; apply proportionality and document exceptions.

**Counterexample / risk:** An independent reviewer without access to the decisive evidence cannot meaningfully challenge a conclusion. A comment-only process can become ceremonial.

### NCVES-SYS-012 — Reproducibility
**Preliminary verdict: CONDITIONAL / WELL-FOUNDED; SHOULD strength is defensible.**

The SHOULD wording is appropriate because full reproduction may be impossible or unlawful when sources are removed, access is revoked, confidential data cannot be redistributed, or an external model/service changes. Reproducibility must not be equated with deterministic identical output.

**Proposed operational criteria**
Define at least three assurance levels:
1. **Replayable procedure:** sufficient pinned inputs, instructions, tool/method versions, configuration, environment, and execution record to rerun the procedure.
2. **Reproducible process:** an authorized independent operator can follow the documented method and produce comparable observations.
3. **Independently reproduced result:** another qualified operator obtains materially equivalent results under declared comparison criteria.

Record source revision and access constraints, method and schema versions, tool/provider/model versions where available, configuration, relevant seeds, timestamps, environment, dependencies, raw outputs, transformations, and known nondeterminism. Where exact replay is prohibited or unavailable, state which level is not achievable and why.

**Counterexample / risk:** Recording a prompt and model name alone does not reproduce an AI-assisted research result. A replay may fail because the provider model or source content has changed; that failure must remain visible.

### NCVES-SYS-013 — Append-only decision history
**Preliminary verdict: CONDITIONAL / WELL-FOUNDED.**

Append-only history is valuable for reconstructing status and decisions, but the phrase does not specify whether it means logical event semantics, immutable storage, or cryptographic tamper evidence. These are different properties.

**Proposed operational criteria**
- Define event types, actor, authority context, timestamp, target revision, prior state, new state, reason, and evidence references.
- Corrections and reversals create new events linked to the prior event; no silent overwrite.
- Define ordering, idempotency, duplicate handling, clock limitations, and concurrency semantics.
- If cryptographic tamper evidence is required, define canonical serialization, hash algorithm, event-chain/tree structure, signed checkpoints, key custody/rotation, and verification procedure.
- Protect against truncation and inconsistent views through trusted checkpoints, independent witnesses, or external retention as justified by the threat model.
- Separate event metadata from payloads that may require retention expiry or deletion; record deletion/erasure as an attributable event without retaining unnecessary personal data in the immutable log.

**Counterexample / risk:** A hash chain without a trusted retained head can be rewritten or truncated as a whole. A Merkle tree can prove consistency relative to a checkpoint, but a log can still present different views unless monitoring/witnessing addresses that threat.

### NCVES-SYS-014 — Least complexity
**Preliminary verdict: UNDERSPECIFIED / SOUND DESIGN INTENT.**

“Simplest structure” is directionally useful but cannot be verified without defining the needs and comparison criteria. A simplistic monolith can have lower component count yet greater coupling, security risk, and change cost. Distributed services can be unjustified overhead, but can also be warranted by isolation, scale, availability, or ownership constraints.

**Proposed operational criteria**
- Compare at least one simpler viable alternative with the selected design for material architecture decisions.
- State verified needs and constraints first.
- Evaluate coupling, dependency depth/cycles, component count only as a secondary indicator, operational burden, failure modes, security boundaries, observability, testability, resource cost, maintainability, and migration cost.
- Record why added complexity is necessary and what measurable need it satisfies.
- Revisit the decision when workload or risk assumptions materially change.

**Counterexample / risk:** “Fewer services” is not synonymous with simpler. An unstructured monolith can have hidden complexity; excessive microservices can create distributed failure and operational complexity.

### NCVES-SYS-015 — Fail visibly
**Preliminary verdict: CONDITIONAL / WELL-FOUNDED.**

Failure visibility is necessary for recovery and truthful status, but the requirement should distinguish user-facing state from protected diagnostics. Revealing detailed errors, credentials, source contents, or security controls to every user may create a new risk.

**Proposed operational criteria**
- Model at least failed, interrupted, partially completed, unavailable, timed out, cancelled, degraded, and outcome-unknown states where applicable.
- Record operation/run identity, stage, affected objects, last durable checkpoint, completed side effects, retry safety, dependency failure, and recovery action.
- Never represent partial success as full success.
- Define fail-open/fail-closed behavior per operation and risk.
- Bound retries and make retry/idempotency behavior explicit.
- Present safe user-facing diagnostics and role-protected technical detail separately.
- Exercise interruption, partial-write, duplicate invocation, dependency outage, and recovery with fault-injection tests.

**Counterexample / risk:** A security-sensitive service may need to return a generic external error while retaining detailed protected diagnostics. “Visible” must not mean disclosing sensitive internals to an unauthorized actor.

### NCVES-SYS-016 — No fabricated independence
**Preliminary verdict: CONDITIONAL / WELL-FOUNDED; DISTINCT FROM SYS-011.**

SYS-011 asks whether critical work can be challenged. SYS-016 asks whether the claimed independence of that challenge is real. A separate name, plugin, model, chat, or organization label is not sufficient evidence.

**Proposed operational criteria**
Assess independence across applicable dimensions:
- authorship and decision ownership;
- source corpus and data selection;
- reasoning logic, prompt, rubric, and expected-result construction;
- model/provider and toolchain;
- execution environment and credentials;
- evidence custody and write permissions;
- reviewer authority, reporting line, and conflicts.

Represent each dimension as separated, shared, unknown, or not applicable, with evidence and rationale. Record common-mode failure risks and compensating controls. Use stronger separation for higher-consequence claims; do not require impossible total separation for every ordinary review.

**Counterexample / risk:** Two evaluators using the same contaminated dataset, same hidden assumptions, same model, or same expected-result author may reproduce the same error. Independence is a qualified property, not a binary badge.

### NCVES-SYS-017 — Reversible evolution
**Preliminary verdict: CONDITIONAL / WELL-FOUNDED; wording needs a feasibility boundary.**

Versioning, compatibility, migration, and recovery planning are necessary. But not every change is fully reversible, particularly after external side effects, irreversible data transformation, deletion, or third-party interaction.

**Proposed operational criteria**
- Version schemas, APIs, method packs, and persisted formats; pin versions in active sessions.
- Define compatibility windows and deprecation/supersession rules.
- Provide migration plans with preconditions, data-loss analysis, backups, integrity checks, and post-migration validation.
- Test rollback where technically safe; otherwise define forward-fix or compensating recovery.
- Preserve old readers or export paths for a declared period where needed.
- Test upgrade, downgrade, interrupted migration, partial rollback, and restoration from backup.
- Require explicit authorization for irreversible or externally visible changes.

**Counterexample / risk:** Rolling back application code after a schema migration may make data unreadable. A compensating action may be safer than a literal rollback.

### NCVES-SYS-018 — Privacy and IP by design
**Preliminary verdict: UNDERSPECIFIED / IMPORTANT BUT OVER-BROAD.**

The intent is essential, but privacy, confidentiality, IP, licensing, retention, and deletion are distinct policy domains. The universal core should provide a generic policy/control model; jurisdiction-specific legal rules and source-license terms should be supplied as reviewed applicability profiles rather than hard-coded globally.

**Proposed operational criteria**
- Classify data and source material: personal, sensitive, confidential, public, copyrighted, licensed, open-licensed, trade secret, third-party restricted, and unknown rights status.
- Record purpose, data controller/processor roles where applicable, permitted operations, access scope, sharing/export restrictions, retention trigger, deletion rule, and applicable jurisdiction.
- Minimize data collection, processing, retention, and exposure to what is necessary for the recorded purpose.
- Track source license/terms, attribution, permitted derivative use, redistribution restrictions, and whether model/provider processing is allowed.
- Apply controls at ingestion, parsing, embedding, inference, storage, export, backup, and deletion.
- Record unknown legal or license applicability as a blocker for affected uses rather than inventing permission.
- Test least privilege, purpose boundaries, retention, deletion, export, and prohibited processing paths.

**Counterexample / risk:** Public availability does not automatically grant permission for every form of copying, redistribution, derivative work, or model processing. Conversely, GDPR must not be embedded as a universal rule for every jurisdiction and data subject.

**Potential decomposition proposal:** Consider separating the privacy/data-governance obligation from the intellectual-property/licensing obligation, or retain one parent SYS-018 with two independently testable child requirements. This is a proposal only; do not split or renumber the existing requirement without owner-controlled change.

## 5. Cross-requirement analysis

| Relationship | Finding |
|---|---|
| SYS-008 ↔ SYS-009 | Complementary: neutral core plus controlled domain specialization. The boundary must be explicit. |
| SYS-010 ↔ SYS-011 ↔ SYS-016 | Three separate controls: authority allocation, challenge opportunity, and independence evidence. |
| SYS-011 ↔ SYS-016 | Overlap but not duplication. A reviewer can challenge without being fully independent; independence limitations must be visible. |
| SYS-012 ↔ SYS-013 | Reproduction requires retained history and provenance, but event history alone is insufficient to reproduce a method. |
| SYS-013 ↔ SYS-018 | Tension: immutable event history can conflict with privacy, retention, deletion, and IP restrictions. Separate metadata and payload retention. |
| SYS-014 ↔ SYS-009/SYS-015 | Extensions and resilience add complexity; justify each control by measurable need and risk. |
| SYS-015 ↔ SYS-010 | Failure recovery must not silently make decisions reserved to the owner or authorized human. |
| SYS-017 ↔ SYS-013 | Schema migration and event history need versioned event schemas, preserved old interpretation, and controlled upcasting. |
| SYS-018 ↔ SYS-012 | Reproducibility is constrained by lawful access, licensing, confidentiality, and retention. Record the limit rather than bypass it. |

## 6. Proposed acceptance-test families

These are test proposals, not executed tests.

- **AT-008-A:** run core operations against three materially different subject fixtures; assert no domain-specific core schema/code branch is required.
- **AT-009-A:** install a valid method pack; reject incompatible, unsigned/untrusted (where signatures are required), over-privileged, revoked, or malformed packs; prove session pinning.
- **AT-010-A:** attempt every protected decision with missing, expired, revoked, out-of-scope, or unauthorized actor; all must be rejected and logged.
- **AT-011-A:** provide a reviewer with the exact evidence and a challenge workflow; verify challenge, response, unresolved objection, and disposition are preserved.
- **AT-012-A:** replay a pinned research package in a clean environment; report reproducibility level and compare outputs using declared equivalence rules.
- **AT-013-A:** append, correct, and supersede events; verify old events remain retrievable and consistency proofs/checkpoints validate; test truncation and split-view threat assumptions.
- **AT-014-A:** compare two viable architecture alternatives against stated criteria; ensure no added complexity lacks a documented need.
- **AT-015-A:** inject interruption, timeout, partial write, duplicate request, and dependency failure; verify truthful state, checkpoint, retry safety, and recovery.
- **AT-016-A:** create nominally separate reviewers with shared model/data/prompt/credentials; verify the system reports those common-mode dependencies and does not label the review fully independent.
- **AT-017-A:** migrate and rollback representative schema/interface versions; test interrupted migration, data integrity, and compensating recovery.
- **AT-018-A:** test data-purpose restrictions, license restrictions, prohibited export/model processing, retention expiry, deletion, and unknown-rights blockers.

## 7. Risk register

- **R-008-01:** “Universal” model is only a disguised single-domain ontology. Mitigation: cross-family fixtures and core-schema invariance tests.
- **R-009-01:** extension can exceed granted permissions or corrupt core state. Mitigation: manifest, least privilege, isolation, conformance, revocation.
- **R-010-01:** authority is represented as a UI confirmation instead of enforceable authorization. Mitigation: role/scope/competence state and negative tests.
- **R-011-01:** reviewer access is ceremonial or insufficient. Mitigation: exact evidence access and challenge lifecycle.
- **R-012-01:** replay claims overstate reproducibility despite external nondeterminism or access limits. Mitigation: assurance levels and declared limits.
- **R-013-01:** immutable event design prevents lawful deletion or creates false integrity claims. Mitigation: separate event metadata/payload, retention controls, trusted checkpoints.
- **R-014-01:** subjective “simplicity” becomes a justification after the fact. Mitigation: documented alternatives and measurable tradeoffs.
- **R-015-01:** verbose failure details leak secrets or sensitive content. Mitigation: safe user message and protected diagnostics.
- **R-016-01:** shared data, tools, or assumptions create common-mode failure. Mitigation: independence matrix and blinded/held-out challenge where proportionate.
- **R-017-01:** rollback corrupts migrated or externally changed state. Mitigation: migration testing, backups, compensating strategy, irreversible-change gate.
- **R-018-01:** universal policy assumes one jurisdiction/license; or immutable evidence conflicts with privacy/IP constraints. Mitigation: applicability profiles, rights metadata, data minimization, retention/deletion tests.

## 8. Preliminary verdict matrix

| Requirement | Verdict | Principal gap |
|---|---|---|
| SYS-008 | CONDITIONAL | Define core invariants and cross-domain acceptance corpus. |
| SYS-009 | CONDITIONAL | Add extension trust, permissions, isolation, lifecycle, and license controls. |
| SYS-010 | CONDITIONAL | Define authority classes, scope, competence, delegation, revocation, and evidence. |
| SYS-011 | CONDITIONAL | Define risk trigger, evidence access, challenge/adjudication lifecycle. |
| SYS-012 | CONDITIONAL | Define reproducibility levels and capture manifest; preserve SHOULD. |
| SYS-013 | CONDITIONAL | Define event schema, tamper model, checkpoints, and deletion compatibility. |
| SYS-014 | UNDERSPECIFIED | “Simplest” needs measurable comparison criteria and recorded alternatives. |
| SYS-015 | CONDITIONAL | Define failure states, recovery metadata, retry rules, and disclosure boundary. |
| SYS-016 | CONDITIONAL | Define independence dimensions, evidence, and common-mode classification. |
| SYS-017 | CONDITIONAL | Distinguish rollback from forward recovery/compensation for irreversible changes. |
| SYS-018 | UNDERSPECIFIED | Separate privacy/data policy from IP/licensing or define independently testable children. |

## 9. Research limitations and confidence

- The source contract and roadmap are draft inputs, not approved normative baselines.
- ISO/IEC/IEEE 42010:2022 was inspected through the official abstract/scope, not the full licensed standard.
- NIST, W3C, and RFC sources are engineering guidance/specifications; their applicability varies. None automatically certifies NCVES.
- GDPR Article 5 is relevant only where GDPR applies; this report does not determine territorial or material applicability.
- No implementation, acceptance test, legal review, domain-expert review, or independent audit was performed.
- Conclusions are preliminary research judgments, not proof of compliance or owner approval.

## 10. Change-control disposition

- Contract Rev0.3.0: unchanged.
- Requirement register Rev0.1.0 DRAFT: unchanged.
- Traceability companion Rev0.3.0: unchanged.
- Roadmap Rev1.2.0 DRAFT: unchanged.
- Owner Decisions: none created or approved.
- Proposed changes: retain in this report only, status PROPOSED.
- Independent audit: NOT EXECUTED by instruction.
- Implementation: NOT AUTHORIZED / NOT PERFORMED.

## 11. Next research batch

Next planned group: **NCVES-SYS-019 through NCVES-SYS-025** (roles, permissions, separation of duties, auditor access, owner decisions, delegation, and conflicts of interest). Exact wording must be re-read from the pinned contract before that batch begins.

**End of Batch 02 report.**
