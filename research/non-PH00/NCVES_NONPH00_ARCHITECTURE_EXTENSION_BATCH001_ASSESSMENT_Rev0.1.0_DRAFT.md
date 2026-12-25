# NCVES Non-PH-00 Source-Level Research — Architecture and Extension Batch 001

**Document ID:** NCVES-RES-NONPH00-ARCH-EXT-001  
**Revision:** 0.1.0 DRAFT  
**Date:** 2026-12-25  
**Status:** SOURCE-LEVEL DESK RESEARCH COMPLETE / ORIGIN NOT ESTABLISHED  
**Primary verdict:** INSUFFICIENT EVIDENCE for requirement-origin validation; CONDITIONAL support for the design direction.  
**Normative effect:** NONE  
**Work package:** NCVES-NONPH00-ARCH-EXT-B001  
**Scope:** NCVES-SYS-172 through NCVES-SYS-187 (16 requirements).

## 1. Executive conclusion

This is the next bounded source-level package after the existing research groups through SYS-171. The 16 requirements cover logical architecture, module boundaries, interfaces, data ownership, projections, export, vendor adapters, bounded execution, technology-selection timing, extension manifests, core-control protection, least privilege, fault isolation, extension upgrades, default-deny enablement, and method-pack competence boundaries.

**No original requirement origin was established for any of the 16 requirements.** All 16 source worksheet rows remain `UNASSESSED / NOT_RECORDED / NOT_ESTABLISHED`; all 16 lack a stakeholder-need link in the current register. The contract history proves only that the wording was present in Rev0.1.0 and remained text-identical in Rev0.2.0 and Rev0.3.0. It does not identify who first authored or authorized each requirement, or what original need/risk caused it.

External standards and vendor guidance provide partial design support for selected concerns. They are not evidence that they originated these NCVES requirements and do not become NCVES obligations by citation.

## 2. Scope and exact baselines

### 2.1 Requirement and worksheet inputs

- System Requirements Register Rev0.1.0 DRAFT, blob `48ba9c818ce27ba001fef303e790782f726b39fe`.
- Requirement Origin and SYS-288 Completion Worksheet Rev0.1.0 DRAFT, blob `f65bf6a862276eeeee594095f145db82c3320009`.
- Universal System Contract Rev0.1.0, blob `120407d9cd749348f0de242bd045beba831f4d7b`.
- Universal System Contract Rev0.2.0, blob `8ad3d83dea15ead366177ce516c861ca3ce90764`.
- Universal System Contract Rev0.3.0, blob `e6a0bf2f11ac32467db93595202566b9e96cc575`.
- Universal Roadmap Rev1.2.0 DRAFT, Documents branch `docs/ncves-universal-roadmap-rev1.2.0-20261224`, blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`, path `ncves отчеты/дорожные карты/NCVES_UNIVERSAL_ROADMAP_Rev1.2.0.md`.
- Working mandate Rev0.2.2 DRAFT, Documents path `мандаты/NCVES_UNIFIED_RESEARCH_ENGINEERING_AUDIT_MANDATE_Rev0.2.2.md`, blob `a57ea0568acd5e323d82c90d06318bedb57dba7d`.

All 16 exact requirement declarations were extracted from the three contract revisions. Programmatic comparison found all 16 present in each revision and text-identical across Rev0.1.0, Rev0.2.0 and Rev0.3.0. This establishes earliest observed appearance in the inspected contract lineage, not original authorship or authorization.

### 2.2 Candidate phase mapping

All 16 register rows currently list candidate phases `PH-07;PH-09`. These are candidate mappings in a DRAFT register, not approved roadmap traceability. The Rev1.2.0 roadmap identifies PH-07 as research methods/extension architecture and PH-09 as orchestration/execution core. Its relevant WIs include PH-07-WI-001–005 and PH-09-WI-001–009.

### 2.3 Existing research coverage and scope correction

The repository already contains detailed research groups B05–B14 covering SYS-035–SYS-171, plus B15/B16 for other selected IDs. Those reports are stored under legacy `research/PH00` paths and titled “PH-00 Research Batch”, even where the register candidate phases are PH-01, PH-06, PH-07, PH-09 or other phases. The path/title is not proof of PH-00 membership. This package is therefore placed under `research/non-PH00` and does not repeat SYS-035–SYS-171.

## 3. Evidence and authority classification

### E-01 — NCVES contract lineage

The exact SYS-172–187 declarations are present in Contract Rev0.1.0, Rev0.2.0 and Rev0.3.0 with identical wording. The current contract is DRAFT / independent review pending / owner acceptance not recorded. This is internal documentary lineage, not evidence of origin authority.

### E-02 — Universal Roadmap Rev1.2.0

The roadmap supports the design intent:
- §7 and §13 describe a modular monolith as the starting hypothesis, not a frozen architecture, and require measured evidence before distribution/technology choices.
- §8 states extension trust boundaries and conformance expectations.
- PH-07-WI-001–005 define versioned extension interfaces, method-pack manifests, adapters, permissions/isolation and conformance lifecycle.
- PH-09-WI-001–009 define service boundaries, execution, function dispatch, budgets, cancellation and recovery.
- §29 requires comparison of at least two viable options where alternatives exist, and a recorded trade-off/reversibility rationale.

The roadmap itself remains DRAFT / OWNER REVIEW REQUIRED. It is a design input, not an approval.

### E-03 — Existing conceptual architecture documents

- Conceptual Data Model Rev0.1.0 DRAFT, blob `0433012ba164c60fad37d375df53e2e5bc506a3e`: separates owned aggregates, source-of-truth records, projections, extensions and method packs.
- Extension and Capability Model Rev0.1.0 DRAFT, blob `9ee1866d17d038c22f17bcb2bd390d2ca801d950`: defines function/extension declarations, permissions, compatibility, lifecycle and invocation controls.
- Work Package and Roadmap Model Rev0.1.0 DRAFT, blob `761c9d3389165778124f9a4cd3436fdc8b1f636a`: defines bounded work, dependency graphs, activation, retries and interruption semantics.

These documents are supporting design proposals. They are not approved architecture, implementation evidence or original requirement-origin records.

### E-04 — External architecture and security references

1. ISO/IEC/IEEE 42010:2022, official ISO publication page: architecture-description structure, concepts, viewpoints and model kinds. Its scope explicitly does not prescribe the architecture itself, entity requirements, architecting methods or tools. Therefore it supports disciplined architecture description, not a modular-monolith decision or the exact SYS-172–187 wording. URL: https://www.iso.org/standard/74393.html
2. NIST SP 800-160 Vol.1 Rev.1, Engineering Trustworthy Secure Systems (November 2022): lifecycle systems-security engineering, security architecture, risk and engineering trade-offs. It supports risk-informed design and security analysis but does not prescribe this platform architecture. URL: https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final
3. NIST SP 800-53 Rev.5: AC-6 least privilege; CM-3 configuration change control and CM-3(2) testing/validation/documentation of changes; CM-7(5) authorized software allow-by-exception; CM-7(6) confined environments with limited privileges; CM-8 system-component inventory. These controls are context-specific control references, not universally applicable legal requirements for NCVES. URL: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf
4. NIST SP 800-218 SSDF v1.1, PW.4.1: acquisition/maintenance of secure software components, provenance information and review in intended use context. It supports extension/component lifecycle discipline, not the complete extension-manifest schema. URL: https://csrc.nist.gov/Pubs/sp/800/218/Final
5. Microsoft Azure Architecture Center: microservices guidance discusses bounded contexts, APIs, service-owned data, fault isolation and operational complexity. It is vendor guidance and only an analogy for architecture trade-offs; it does not prescribe NCVES design. URL: https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices
6. Microsoft microservices readiness assessment recommends assessing organizational/infrastructure readiness, recording ADR rationale/trade-offs/status and reassessing after remediation. It supports decision discipline, not the origin of SYS-172 or SYS-180. URL: https://learn.microsoft.com/en-us/azure/architecture/guide/technology-choices/microservices-assessment

### E-05 — Stakeholder origin

All 16 requirements have no stakeholder-need ID in the current register. The source worksheet records `UNASSESSED`, `NOT_RECORDED`, and `NOT_ESTABLISHED` for every row. No Owner interview, representative-user validation or authorized origin record was available in this package.

## 4. Requirement-level findings

| Requirement | Research disposition | Main unresolved issue |
|---|---|---|
| SYS-172 | CONDITIONAL design preference | Modular monolith is a starting hypothesis only; workload thresholds and decision criteria are not yet measured. |
| SYS-173 | PARTIAL design support | Module responsibility/data/interface/dependency/failure ownership matrix is not approved or implemented. |
| SYS-174 | PARTIAL design support | Versioning, compatibility windows, deprecation and internal-state leakage rules need a formal contract. |
| SYS-175 | PARTIAL design support | Conceptual ownership exists in draft; runtime write authority and conflict prevention are unproven. |
| SYS-176 | PARTIAL design support | Projection principle exists in draft; deterministic rebuild, watermark and reconciliation behavior are not tested. |
| SYS-177 | UNDERSPECIFIED | Export formats, schema versioning, round-trip, redaction and compatibility criteria are not defined. |
| SYS-178 | CONDITIONAL | Adapter feasibility and portability limits need per-vendor evaluation; avoid abstraction without evidence. |
| SYS-179 | PARTIAL design support | Retry, cancellation, checkpoint, idempotency and recovery semantics need exact state-machine and fault-injection tests. |
| SYS-180 | CONDITIONAL | Technology freeze must wait for workload/lifecycle/security/offline/concurrency/budget evidence; no measured baseline yet. |
| SYS-181 | PARTIAL design support | Extension declaration model exists as draft; manifest schema, publisher trust, artifact identity and revocation need definition. |
| SYS-182 | PARTIAL design support | Core invariants are stated; enforceability and bypass-resistance are untested. |
| SYS-183 | SUPPORTED CONTROL ANALOGY | NIST AC-6 supports least privilege; permission granularity, expiry, revocation and runtime enforcement remain unspecified. |
| SYS-184 | PARTIAL design support | Fault domains, resource isolation and evidence/session containment need executable failure tests. |
| SYS-185 | SUPPORTED CONTROL ANALOGY | NIST CM-3/CM-3(2) support controlled/tested changes; compatibility matrix and migration/rollback semantics remain unspecified. |
| SYS-186 | SUPPORTED CONTROL ANALOGY | NIST CM-7(5)/(6) support allow-by-exception and confined execution in applicable contexts; NCVES extension enablement policy still needs explicit authority. |
| SYS-187 | INSUFFICIENT EVIDENCE | Competence assumptions are a product/domain governance rule; no competence taxonomy or validated source-origin record exists. |

The full row-level disposition and source mapping are in the companion 16-row evidence matrix.

## 5. Cross-artifact consistency observations

### OBS-01 — Roadmap baseline resolved, but not merged into the working branch

Roadmap Rev1.2.0 was recovered from its exact dedicated Documents branch and blob. It is not present in the current NCVES/ Documents remediation branch trees or Documents main tree. The working mandate correctly pins its dedicated branch and blob. This package reads it as a separate DRAFT baseline and does not copy or merge it.

### OBS-02 — Conceptual Data Model work-item mapping requires reconciliation

The Conceptual Data Model lists SYS-172–180 with primary work items PH-02-WI-001–005, while the current requirement register maps SYS-172–187 to PH-07 and PH-09. The Extension Model separately maps SYS-172–185 to PH-03-WI-007, PH-07-WI-001–005 and PH-09-WI-008. These mappings may represent different supporting work, but the distinction between primary ownership, supporting dependency and candidate phase must be explicit in the traceability model. No mapping was changed here.

### OBS-03 — Rev1.0 roadmap is not a substitute for Rev1.2

The older root `ROADMAP.md`/Documents Rev1.0.0 lacks PH-09-WI-008 and PH-09-WI-009. Rev1.2.0 contains both. The exact Rev1.2.0 branch/blob is the correct working reference for this package; do not silently substitute Rev1.0.0.

## 6. Risks and required follow-up

1. **Architecture premature-freeze risk:** adopting microservices or a technology stack before data lifecycle, workload, offline, security, concurrency and budget evaluation would contradict SYS-180 and Roadmap §13/§29.
2. **Modular-monolith overstatement risk:** SYS-172 is SHOULD and a starting preference, not an immutable architecture mandate.
3. **Single-source-of-truth ambiguity:** SYS-175/176 need explicit ownership/write rules and deterministic projection/rebuild semantics.
4. **Extension privilege escalation:** SYS-181–186 require runtime enforcement, default-deny, least privilege, conformance and fault-containment tests.
5. **Method-pack overclaim risk:** SYS-187 must not allow a method pack to imply legal/regulatory/professional competence or universal applicability without evidence and authorized review.
6. **Traceability mismatch:** OBS-02 must be resolved before roadmap traceability is treated as complete.

## 7. Recommended verification families

- Architecture decision record: compare modular monolith with at least one viable alternative against measured requirements, reversibility, operating cost and security.
- Module-boundary contract tests: verify declared responsibilities, ownership, interface versions, dependency graph and failure behavior.
- Authoritative-data tests: enforce single-writer/data-owner rules and projection rebuild equivalence.
- Export tests: schema compatibility, round-trip fidelity, redaction and provenance retention.
- Bounded-execution tests: cancellation at every safe boundary, retry idempotency, checkpoint/restart and failure recovery.
- Extension security tests: default deny, least privilege, capability-grant validation, core-control bypass attempts, fault injection, resource exhaustion, revocation and upgrade rollback.
- Method-pack competence tests: required disclosure fields, scope/jurisdiction limitations and escalation to qualified human review.

These are proposed test families only. No tests were executed in this research pass.

## 8. Governance and disposition

- Register and worksheet: unchanged.
- Contract Rev0.3.0: unchanged.
- Roadmap Rev1.2.0: read-only reference; unchanged.
- Conceptual Data Model, Extension Model and Work Package Model: unchanged.
- Owner Decisions: unchanged.
- Tests/CI/Oracle: NOT EXECUTED.
- Independent audit: NOT PERFORMED by Engineering.
- No PR, merge, main update or normative change.

**Final disposition:** 16/16 requirements examined against internal lineage, draft architecture material, roadmap and public reference sources. Origin validation remains NOT ESTABLISHED for 16/16. SYS-288 remains INCOMPLETE_DRAFT. No requirement was promoted or accepted.
