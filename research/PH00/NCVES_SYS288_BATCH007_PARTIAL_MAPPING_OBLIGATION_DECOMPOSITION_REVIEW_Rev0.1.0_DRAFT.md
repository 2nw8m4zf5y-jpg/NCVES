# Batch007 Partial-Mapping Obligation Decomposition — Rev0.1.0

**Artifact ID:** NCVES-RES-B007-OBLIGATION-DECOMP-001  
**Revision:** Rev0.1.0 DRAFT / ENGINEERING RESEARCH / NOT ACCEPTED  
**Date:** 2026-12-29  
**Scope:** Six PARTIAL_CANDIDATE and seven PARTIAL_CROSS_PHASE_CANDIDATE mappings within SYS-151–SYS-175  
**Normative effect:** NONE  
**Governing mandate:** NCVES Engineering Mandate Rev0.7.1 — APPROVED / ACTIVE  
**Contract:** NCVES Universal System Contract Rev0.3.0 — DRAFT / OWNER REVIEW REQUIRED  
**Roadmap:** NCVES Universal Roadmap Rev1.2.0 — DRAFT / OWNER REVIEW REQUIRED

## 1. Objective

Decompose the 13 candidate partial mappings into atomic obligation-to-existing-WI support relationships. The purpose is to expose exactly which obligation is supported, only adjacent to a candidate WI, or has no direct WI owner. This is a research crosswalk, not an accepted traceability update.

## 2. Pinned sources

| Source | Revision / identity | Git blob SHA |
|---|---|---|
| System Contract | Rev0.3.0, DRAFT | `e6a0bf2f11ac32467db93595202566b9e96cc575` |
| Universal Roadmap | Rev1.2.0, DRAFT | `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7` |
| Requirement Traceability Re-performance | Rev0.1.0, DRAFT | `b95c1171783d36a86294f3f0c22314d47211dd74` |
| No-Direct-WI Gap Package | Rev0.2.0, DRAFT | `ceef7d8fce1c3cdb061a8ca3c76f2ca71d026c20` |
| No-Direct-WI Gap Review | Rev0.2.0, DRAFT | `89280719e199e856425120157a4b1af6f07deefd` |
| Current working branch | `engineering/ncves-ph00-layer00-rev050-20261226` | NCVES HEAD `f5aee742a3282e6eb1b816c266552d5a01c94813`; Documents HEAD `83424d86de1ab2a64ee58b084c8fef38b29b0ed1` |

## 3. Population and method

- Six PARTIAL_CANDIDATE requirements: SYS-151, SYS-168, SYS-172, SYS-173, SYS-174, SYS-175.
- Seven PARTIAL_CROSS_PHASE_CANDIDATE requirements: SYS-154, SYS-159, SYS-160, SYS-161, SYS-165, SYS-166, SYS-169.
- 52 atomic obligation rows were decomposed.
- Candidate WI references are restricted to existing candidate mappings already present in the pinned traceability re-performance. No new WI, Gate, phase assignment or global task ID is created.
- `obligation_no_local` is a row ordinal local to its requirement, not a global requirement, WI, test, finding or task ID.
- `PARTIAL_SUPPORT` means the WI description supports only the stated sub-obligation; it does not prove complete ownership.
- `ADJACENT_SUPPORT` means thematic proximity only, not coverage of the stated obligation.
- `NO_DIRECT_WI` means no listed candidate WI directly owns the atomic obligation.
- No candidate mapping is promoted to accepted traceability.

## 4. Decomposition findings

### 4.1 Cross-cutting result

The earlier broad mapping labels concealed multiple materially different obligations within each requirement. The matrix now distinguishes:
- source/context identification from approval authority and enforcement;
- inventory/interface definition from complete population and freshness evidence;
- security-test categories from coverage denominators and execution;
- provenance capture from license/rights determination;
- module interfaces from complete module descriptors and failure behavior;
- logical data ownership from physical write-path and transaction evidence.

### 4.2 Requirement-level conclusions

| Requirement | Prior relation | Decomposition conclusion |
|---|---|---|
| SYS-151 | PARTIAL_CANDIDATE | Threat/risk framing is only partial support; release blocking and authorized risk acceptance have no direct WI. |
| SYS-154 | PARTIAL_CROSS_PHASE_CANDIDATE | Threat/classification and connector interfaces are supporting inputs; exact pre-processing authorization remains unmapped. |
| SYS-159 | PARTIAL_CROSS_PHASE_CANDIDATE | Threat boundaries, connector interfaces, stop rules and abuse tests are partial/adjacent; provenance propagation and exact instruction/data separation remain gaps. |
| SYS-160 | PARTIAL_CROSS_PHASE_CANDIDATE | Adapters, permissions, lifecycle and security tests support fragments; complete inventory, vulnerability/provenance assessment and freshness ownership remain incomplete. |
| SYS-161 | PARTIAL_CROSS_PHASE_CANDIDATE | Existing security/extension test WIs support selected test classes; dependency analysis, static/dynamic applicability and risk-based denominator remain incomplete. |
| SYS-165 | PARTIAL_CROSS_PHASE_CANDIDATE | Classification, connector and stop-rule WIs are adjacent; approved-service registry, egress enforcement and destination-change triggers remain unmapped. |
| SYS-166 | PARTIAL_CROSS_PHASE_CANDIDATE | Subject/session boundaries and classification are adjacent; purpose declaration, field-level necessity and collection reconciliation remain unmapped. |
| SYS-168 | PARTIAL_CANDIDATE | PH-11-WI-005 supports retention/deletion generally; copy-surface completeness, propagation/restore behavior and limitation disclosure are not fully specified. |
| SYS-169 | PARTIAL_CROSS_PHASE_CANDIDATE | Evidence provenance and extension lifecycle support portions; license taxonomy, rights decisions and qualified legal/IP review have no direct WI. |
| SYS-172 | PARTIAL_CANDIDATE | Core service-boundary work is related; workload measurements, topology alternatives, decision authority and reconsideration triggers are unmapped. |
| SYS-173 | PARTIAL_CANDIDATE | Core APIs and extension interfaces support portions; owned data, failure behavior and 13-to-18 population/hierarchy remain unresolved. |
| SYS-174 | PARTIAL_CANDIDATE | Extension/core interfaces and compatibility/conformance support portions; complete edge inventory and universal undocumented-state prohibition remain unmapped. |
| SYS-175 | PARTIAL_CANDIDATE | Domain entities and service boundaries support context only; denominator, accepted authority claims, conflict oracle and overlap semantics remain unresolved. |

## 5. Important non-inferences

1. Candidate WIs are not accepted owners of the requirements merely because their descriptions are related.
2. No new WI or Gate is proposed as an effective roadmap change. Any future WI proposal requires the Owner-controlled Roadmap change process.
3. No phase reassignment, requirement rewrite, normative interpretation or ODR decision is made.
4. No owner, module identity, claim schema, grant, approval authority, data scope, or accepted assignment is invented.
5. SYS-175 does not establish a one-physical-writer requirement. Physical writer cardinality, transaction boundaries, isolation, recovery and runtime conflict handling remain UNKNOWN unless separately sourced and approved.
6. No legal conclusion is made for SYS-169/170/171; qualified legal/IP/jurisdiction review remains a separate authority requirement.
7. No test, parser, runtime behavior, implementation, CI or independent Oracle was executed.

## 6. Status and handoff

- Obligation decomposition: DRAFTED / STATIC SOURCE REVIEW ONLY.
- Atomic rows: 52.
- Requirement coverage: 13/13 prior partial mappings represented.
- Existing candidate WIs: referenced without changing their IDs or status.
- New WI/Gate/ODR IDs: 0.
- Accepted traceability changes: 0.
- FND-008 execution: NOT EXECUTED.
- Independent Oracle: NOT ESTABLISHED.
- Independent Audit: NOT STARTED.
- Batch007: OPEN / INCOMPLETE_DRAFT.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN; PH-01 NOT AUTHORIZED.

**Next authorized action:** preserve this as a research candidate and route the Owner-dependent gaps through the existing Owner Review Question Pack/ODQ process. Continue other independent READY work only after live queue reconciliation. Do not edit the canonical Requirement Register, Contract Traceability, Roadmap, ODR or gate status.

**End of Rev0.1.0 DRAFT.**
