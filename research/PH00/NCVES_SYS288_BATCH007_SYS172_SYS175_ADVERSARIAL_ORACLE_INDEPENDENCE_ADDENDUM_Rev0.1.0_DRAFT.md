# NCVES FND-008 Batch 007 — SYS-172–SYS-175 Adversarial Oracle-Independence Addendum

**Artifact ID:** NCVES-FND008-B007-ADVERSARIAL-ORACLE-002  
**Revision:** 0.1.0 DRAFT  
**Date:** 2026-12-26  
**Status:** ENGINEERING RESEARCH / PROPOSAL ONLY / NOT ACCEPTED  
**Scope:** SYS-172–SYS-175; FND-008 Batch 007 only  
**Normative effect:** NONE

## 1. Purpose

This addendum supplies the missing adversarial-challenge design for the final four Batch 007 requirements. It supplements the existing SYS-151–SYS-171 challenge package, SYS-172–SYS-175 acceptance/oracle design and typed traceability reassessment. It does not replace or approve any source requirement.

It assesses expected-result independence and common-mode risks. No Oracle is claimed to be independent, validated or executed.

## 2. Pinned baseline

- Working branch: `engineering/ncves-ph00-layer00-rev050-20261226`.
- Pre-change NCVES HEAD: `958dab486d1df91dfe0028e05d3db28269c07482`.
- Pre-change Documents HEAD: `0dcb63da0c7329017f7ad945baa681d3ef8b756d`.
- Engineering Mandate Rev0.6.0 blob: `97164e63c4e3da160e917a7ad3d03955699b2489`; identical in Documents canonical path and NCVES mirror. Status DRAFT / OWNER APPROVAL REQUIRED; normative effect NONE UNTIL EXPLICIT OWNER APPROVAL.
- System Contract Rev0.3.0 blob: `e6a0bf2f11ac32467db93595202566b9e96cc575`, DRAFT / OWNER APPROVAL REQUIRED.
- Selected working Roadmap Rev1.2.0 blob: `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`, DRAFT / OWNER REVIEW REQUIRED.
- SYS-172–SYS-175 acceptance/oracle matrix: `f2b2d0adf54dd5da0c86387771cc54b264ae14ad`.
- SYS-172–SYS-175 typed traceability reassessment: `fa9c8bcb8141b835f78e92c58657c51bd550a6e0`.
- Existing SYS-151–SYS-171 adversarial matrix/report: `1e58f9874ceb87a45765efad68d2850b1e21511f` / `376ddd603b896cc8bc9bfee1c966fb6e70c34d97`.
- Batch007 master quality report/ledger: `2c22287f499596b5aedb1aa000060b49ea24660e` / `7282fe6922b27bb1ce5e795aced378a8111e9d0c`.

Hashes above are Git blob SHAs, not SHA-256 content digests.

## 3. Row-level adversarial challenge and independence assessment

### SYS-172 — Modular-monolith default

**Attack surface:** post-hoc architecture justification, biased workload, unrepresentative baseline, hidden operational cost and modularity theater.

**Disconfirming questions:** Were workload, metrics and thresholds frozen before measurement? Was the monolith baseline representative and actually modular? Were failure isolation, security, operations and cost included? Was a viable alternative omitted?

**Challenge:** pin workload, environment, metric definitions and thresholds; compare the modular-monolith baseline and each materially viable alternative under identical conditions; retain raw measurements; test sensitivity to workload mix and failure/isolation assumptions; require qualified architecture review.

**Oracle independence:** expected thresholds must come from an Owner-approved workload/NFR profile, not the architecture proposal or benchmark harness. The reviewer must not be the sole author or sponsor; competence and conflicts must be recorded. Reproducibility alone does not remove workload-selection bias. Without approved workload/NFR values and qualified review, Oracle = NOT ESTABLISHED.

**Refinement:** preserve SHOULD, not MUST. Require a pre-registered comparison and explicit exception rationale. Do not invent a service count or universal performance threshold. No architecture decision is authorized here.

### SYS-173 — Logical module descriptors

**Attack surface:** omitted modules, adapters, jobs or generated components; hidden dependencies; incomplete data ownership; failure behavior silently assumed to be success.

**Disconfirming questions:** Can source/build/runtime contain a module absent from the catalogue? Are the five source-required fields checked separately? Can cycles, overlapping responsibilities or unresolved endpoints remain hidden?

**Challenge:** define the in-scope module boundary; independently enumerate source/build modules, interfaces and persistence access paths; reconcile that inventory to descriptors; check responsibilities, owned data, public interfaces, dependencies and failure behavior separately; expose exclusions, cycles and UNKNOWN states.

**Oracle independence:** expected module population must be assembled from sources other than the descriptor catalogue, such as source/build manifests, interface definitions and independently inspected call sites. A schema validator checks structure, not completeness, when input and expected population share the same catalogue. Until an independently derived inventory is reviewed, Oracle = NOT ESTABLISHED.

**Refinement:** keep the five declared elements as distinct checks. Stable identity, revision and accountable ownership are supporting metadata, not silently added normative text. UNKNOWN failure behavior is not success.

### SYS-174 — Versioned cross-module contracts

**Attack surface:** extension APIs are versioned while generic APIs, events, callbacks or shared-state access remain undocumented; stale clients or unknown versions are silently accepted; function registry scope is overstated.

**Disconfirming questions:** Are all communication forms inventoried? Can an unregistered API/event/shared-state path bypass the catalogue? Are extension contracts, executable-function contracts and generic module contracts conflated?

**Challenge:** inventory synchronous calls, events/messages, callbacks, function dispatch and shared-state access separately; reconcile every observed edge to a versioned contract, schema/interface, compatibility policy and error semantics; challenge missing, unknown, stale and incompatible versions; inspect source/build dependencies and runtime traces where available.

**Oracle independence:** derive expected communication edges independently from source imports/call sites, event registrations, generated interfaces, configuration and runtime observations. Maintain expected compatibility outcomes separately from the SUT and contract registry. Static scans can miss dynamic paths; runtime traces can miss dormant paths. PH-09-WI-008 covers registered executable functions, not all generic module APIs/events. Until inventory limitations are reconciled, Oracle = NOT ESTABLISHED.

**Refinement:** keep separate coverage claims for extension interfaces, registered executable functions and generic cross-module contracts. Unknown versions do not silently pass.

### SYS-175 — Authoritative data ownership

**Attack surface:** dual authority, accidental projection writer, stale read model, silent last-write-wins, replay or restore divergence.

**Disconfirming questions:** Can two modules claim authority for one entity/field? Can a projection accept writes or appear current while stale? Can replay or restore reintroduce conflicting authority?

**Challenge:** build an entity/field authority map; independently enumerate write paths, stores, events and projection consumers; challenge duplicate authority, concurrent conflicts, stale watermarks, replay, partial failure and restore; reconcile outcomes against an authorized conflict policy.

**Oracle independence:** compare the expected authority map with independently inspected write paths, persistence constraints, event records and projection consumers. The conceptual data model is a design input, not implementation proof. A registry or dashboard built from the same store cannot be the sole Oracle. Single-threaded tests do not establish concurrency safety. Until independent inventory and reconciliation exist, Oracle = NOT ESTABLISHED.

**Refinement:** require one canonical authority per governed entity/field or aggregate boundary, while allowing multiple authorized command handlers when mediated by that authority under explicit transaction and conflict semantics. Do not equate one authority with exactly one code-level writer absent an approved architecture rule. Projection consistency is supporting evidence, not proof of ownership enforcement.

## 4. Minimum Oracle-independence declaration

For each row, a future executable Oracle declaration must identify expected-result author/custodian; exact expected-result source revision; independence from SUT, registry, benchmark or decision; shared code/data/model/team/provider/trust-root dependencies; independently enumerated expected population; blind spots and exclusions; reviewer competence/conflicts; and evidence required for VERIFIED status.

A conceptual Oracle is NOT ESTABLISHED. A proposed reviewer is not an actual review. Agreement among tools or model outputs does not establish independence.

## 5. Traceability and authority boundary

The existing typed reassessment remains the engineering proposal:
- SYS-172: no dedicated architecture-decision/technology-selection WI identified.
- SYS-173: module descriptor ownership is partial.
- SYS-174: generic cross-module contract ownership remains unidentified; extension and executable-function scopes stay distinct.
- SYS-175: authoritative writer/source designation and conflict-prevention ownership remain unidentified.

No new WI, Gate, Owner, risk rating, priority, applicability value or normative relation is invented. No source Contract, Register, Traceability, Roadmap, architecture model, Mandate or Owner Decision is changed.

## 6. Batch-sequencing discrepancy

**OBSERVATION:** the Layer 00 session log records Batch008 research/publication while Batch007 remains OPEN / INCOMPLETE_DRAFT. The selected Engineering Mandate Rev0.6.0 §45.2 defines 13 ordered groups across SYS-001–SYS-310; §§44.3–44.4 require the engineering pass and layer completion review before audit and next-layer progression.

**Disposition:** preserve existing Batch008 artifacts as DRAFT historical work; do not delete, silently relabel or use them to bypass Batch007. Record the out-of-order start as an unresolved process-sequencing deviation. Resume Batch007. Do not progress to Batch009 or PH-01. No retroactive approval is inferred.

## 7. Status and next work

- Adversarial design coverage: SYS-151–SYS-175 represented across the existing SYS-151–SYS-171 challenge and this SYS-172–SYS-175 addendum.
- This addendum: 4/4 rows reviewed; DRAFT / PROPOSED ONLY.
- Oracle independence for SYS-172–SYS-175: NOT ESTABLISHED.
- FND-008 execution: NOT EXECUTED.
- Batch007: OPEN / INCOMPLETE_DRAFT.
- Batch008: existing DRAFT artifacts preserved; no sequencing exception approved.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN.
- Independent Audit: NOT STARTED.
- PH-01: NOT AUTHORIZED.

Next work remains inside Batch007: reconcile all 25 rows across source declaration, origin, quality ledger, atomicity, acceptance/oracle, adversarial challenge, typed traceability, Owner-controlled attributes and change-history status; revise only demonstrably ambiguous proposal criteria; then perform engineering completion review before audit handoff. No tests, CI, security/legal review, implementation, independent audit, retest or Owner acceptance is claimed.

**End of draft.**
