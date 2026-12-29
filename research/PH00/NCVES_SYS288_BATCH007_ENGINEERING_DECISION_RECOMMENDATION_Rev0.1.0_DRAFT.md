# NCVES PH-00 / FND-008 Batch007 — Engineering Decision Recommendation
**Artifact ID:** NCVES-FND008-B007-ENGINEERING-DECISION-RECOMMENDATION-001  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-29  
**Status:** ENGINEERING RECOMMENDATION / NON-NORMATIVE / NOT AN OWNER DECISION  
**Normative effect:** NONE  
**Scope:** ORQ-001…014 and ODQ-NEG006-01…07  
**Governing authority:** NCVES Engineering Mandate Rev0.7.1; Owner retains final decision authority.

## 1. Purpose and decision boundary

This document records the Engineering Assistant's recommended technical dispositions in response to the Owner's request to select the best course for NCVES. It is a decision-support artifact, not an Owner decision, approval, delegation instrument, or amendment to any contract, roadmap, gate, register, or acceptance criterion.

The active mandate reserves Owner decisions and acceptance to the Owner and prohibits Engineering from marking work OWNER_ACCEPTED or approving requirements on the Owner's behalf. Accordingly:
- recommendations below may guide reversible engineering preparation and fail-closed interim behavior;
- no controlled Owner Decision Register row is changed;
- no requirement, policy, topology, module hierarchy, data owner, risk threshold, retention period, jurisdiction, or production schema is approved by this document;
- where an authoritative decision or source is absent, the result remains UNKNOWN / PENDING_OWNER.

## 2. Cross-cutting recommendation

Adopt the following engineering posture as the default recommendation for all unresolved PH-00 matters:

1. **Fail closed at authority boundaries.** Missing, ambiguous, expired, conflicting or unverifiable authority does not grant permission.
2. **Preserve UNKNOWN.** Do not infer owners, origin, applicability, risk, priority, acceptance, scope completeness, or legal applicability from wording, filenames, IDs, dates or thematic similarity.
3. **Prefer reversible design.** Use draft schemas, explicit extension points and bounded pilots until the source and decision authority are established.
4. **Separate lifecycle states.** Proposed, accepted, rejected, superseded, withdrawn, revoked, effective, executed, verified, audited and owner-accepted are not interchangeable.
5. **Pin evidence.** Bind conclusions to exact source revisions, snapshots, methods, environments and evidence artifacts. A digest proves byte identity only relative to a trusted baseline; it does not alone prove custody, immutability or correctness.
6. **No self-acceptance.** Engineering CI is not an independent Oracle, Independent Audit or Owner acceptance.
7. **No invented numeric policy.** Do not set risk thresholds, expiry windows, RTO/RPO, retention periods, freshness limits, cost ceilings or performance targets without workload evidence and authorized approval.

## 3. ORQ-001…014 — recommended direction

| Question | Recommended direction | Interim engineering consequence |
|---|---|---|
| ORQ-001 Risk and incident lifecycle | Define separate risk-acceptance and incident-response lifecycles. High-impact residual risk requires an exact, scoped, time-bounded Owner decision; Engineering cannot accept it. Incident records must preserve detection, triage, containment, evidence, notification decision, recovery, corrective action and effectiveness review. | No numeric severity threshold or notification deadline is invented. Unknown authority blocks release/acceptance. |
| ORQ-002 Threat model and data classification | Maintain an asset/actor/data-flow/entry-point/trust-boundary inventory. Classify mixed or unknown material at the most restrictive plausible class until reviewed. Require a pre-processing gate and explicit clearance. | Unknown, personal, confidential and restricted material is not admitted to public processing by default. |
| ORQ-003 Identity and authorization | Use least privilege with explicit principal, effective actor, role, operation, object, context and delegation scope. Missing, ambiguous, expired or revoked permission denies the action. Delegation must be scoped, time-bounded, auditable and revocable. | No implicit Owner, Auditor or administrator authority; no self-promotion or self-acceptance. |
| ORQ-004 Secrets and evidence trust | Keep secrets out of source, logs and evidence; redact before publication and define controlled rotation/exception handling. Bind evidence to exact source/run/configuration and trusted baselines. | Do not claim WORM, external custody, trusted timestamp or tamper-proof storage without direct evidence. |
| ORQ-005 External content and supply chain | Treat external documents, pages, tool outputs, model outputs and connector data as untrusted data, never as authority. Inventory dependencies/extensions/connectors and apply least privilege, provenance, vulnerability review and approved egress. | No connector/service is approved for a data class merely because it is technically available. |
| ORQ-006 Security testing | Use risk-proportionate coverage over all material assets and entry points, including negative, abuse, boundary and regression tests. Material changes trigger impact-based retesting. Waivers require explicit authority, rationale, scope and expiry. | Engineering may prepare test plans; independent review and waiver authority remain unassigned until approved. |
| ORQ-007 Public disclosure | Require explicit approval bound to the exact commit/tree/artifact set, destination, scope and conditions. Compare the final publication set with the approved set immediately before release. | No public release or disclosure is authorized by a general project instruction. |
| ORQ-008 Purpose, retention and deletion | Minimize data by purpose and field. Define retention by object class and store, including replicas, exports, caches, backups, Git history and processors. Separate legal holds and restore suppression. Verify deletion per store and disclose residual-copy limits. | No universal deletion claim or arbitrary retention period. Unmapped stores remain UNKNOWN. |
| ORQ-009 Provenance, IP and licenses | Record source, author/publisher where known, retrieval/revision, license/rights evidence, modifications and distribution constraints. Review compatibility before copying, bundling or redistribution. | Unresolved rights block redistribution; thematic similarity does not prove origin or license permission. |
| ORQ-010 Residency and processors | First inventory actual deployment, backup, support, telemetry, processor/subprocessor and transfer routes. Then obtain qualified jurisdiction-specific legal/privacy assessment. | Do not infer a jurisdiction or transfer permission from user location, repository location or provider headquarters. Unknown transfer routes remain blocked for restricted data. |
| ORQ-011 Architecture topology | Keep modular monolith as a provisional starting hypothesis only. Compare it with distributed/hybrid alternatives against representative workload profiles, security boundaries, operability, cost and measurable quality-attribute scenarios. | Do not freeze topology or workload targets until evidence and Owner decision exist. |
| ORQ-012 Module population | Retain the 13 Roadmap §7 names as source-backed candidates. Keep the five additional §14.1 responsibilities unclassified until source-backed hierarchy evidence exists. Do not assign module IDs or parent/child relations prematurely. | Preserve the current 13-to-18 crosswalk and UNKNOWN hierarchy; no module population is accepted. |
| ORQ-013 Module contracts | Prepare one generic edge-contract model covering identity/version, operation, input/output schema, authorization, data scope, timeout, retry/idempotency, failure semantics, compatibility/deprecation and observability. Require explicit negative controls against undocumented internal state. | Treat this as a draft design candidate; no production interface or edge inventory is approved. |
| ORQ-014 Data authority and transactions | Model authority at canonical aggregate/entity/field scope. Require exact source-of-truth identity, accepted authority evidence and explicit transaction/consistency/conflict/reconciliation rules before asserting no conflict. Multiple handlers are not automatically prohibited; competing authoritative truth is. | Do not infer physical writer count, ownership, transaction semantics or runtime conflict behavior. Keep real map NOT VERIFIABLE. |

## 4. ODQ-NEG006-01…07 — recommended direction

| Decision question | Recommended option | Rationale and interim status |
|---|---|---|
| ODQ-01 Scope denominator | **C now; B for any bounded pilot; A only after completeness is evidenced.** | The 35 conceptual rows are not a complete approved denominator. A bounded pilot must state exact inclusions/exclusions and cannot support a system-wide no-conflict claim. Current status: DENOMINATOR_UNKNOWN. |
| ODQ-02 Canonical scope identity | **C now**, with exact-key comparison only where keys already have authoritative provenance. Reuse an applicable approved standard if one is found; do not invent a grammar. | Aliases, prefixes, parent/child identity and normalization remain UNKNOWN. |
| ODQ-03 Claim record | **A as a minimal documentary candidate**, not a production schema. Include immutable claim ID/revision, exact canonical scope ID and scope-model revision, logical authority identity/source, exact acceptance-decision reference, evidence/provenance and pinned assessment reference. Add temporal/supersession fields only after lifecycle semantics are decided. | Smallest useful record avoids premature lifecycle design. Current status: CLAIM_SCHEMA_UNKNOWN; candidate fields are not approved. |
| ODQ-04 Acceptance authority | **D until verified authority exists.** Later use explicit Owner decision, formally approved governance authority or a versioned, scoped and independently verifiable delegation. | A self-labelled ACCEPTED state, module name, author identity or status string is not acceptance evidence. Current status: ACCEPTANCE_UNKNOWN. |
| ODQ-05 Lifecycle vocabulary | **C until transition authority is approved.** Prepare a candidate vocabulary (proposed, accepted, rejected, superseded, withdrawn, revoked) with explicit transitions, but do not treat it as authoritative. | Lifecycle must be distinct from effective time. Unknown states remain CLAIM_LIFECYCLE_UNKNOWN. |
| ODQ-06 Effective state and simultaneity | **A: immutable assessment snapshot**, listing exact claim and decision revisions and snapshot authority. | Do not infer simultaneity from row order, file timestamps or unqualified dates. Current status: SIMULTANEITY_UNKNOWN. |
| ODQ-07 Overlap/inheritance | **A: no implicit inheritance or precedence.** Exact canonical-scope equality only; non-identical possible overlap remains OVERLAP_REVIEW / UNKNOWN. | No inheritance from names, prefixes, graph adjacency or candidate module affinity. More complex rules require a separate explicit approved contract. |

## 5. Dependency order and work permitted now

Recommended ODQ dependency order remains 01 → 02 → 03 → 04 → 05 → 06 → 07. Engineering may prepare schemas, negative tests, evidence requirements and bounded synthetic fixtures, but must not populate the controlled Owner Decision Register or convert these recommendations into accepted authority claims.

For ORQ-001…014, engineering may continue source reconciliation, gap decomposition, alternative comparison and draft test design. It must not assign accountable owners, risk/priority values, legal conclusions, retention periods, topology, module hierarchy or publication authority.

## 6. Decisions deliberately not made

This recommendation does not:
- approve any of the 14 ORQ or seven ODQ questions;
- create or modify ODR decision IDs;
- assign a real owner to any entity, field, module, risk or process;
- declare the 35-row authority map complete;
- assert the absence or presence of conflicting accepted claims;
- establish physical writer cardinality or runtime transaction behavior;
- approve System Contract Rev0.3.0 or Roadmap Rev1.2.0;
- change PH-00, GATE-00, Batch007, FND-008 or PH-01 status.

## 7. Current disposition

**Engineering recommendation:** CONSERVATIVE / FAIL-CLOSED / REVERSIBLE.  
**Owner decision status:** PENDING; no Owner decision is recorded by this artifact.  
**Normative effect:** NONE.  
**Use:** decision support and safe engineering preparation only.

**End of recommendation.**
