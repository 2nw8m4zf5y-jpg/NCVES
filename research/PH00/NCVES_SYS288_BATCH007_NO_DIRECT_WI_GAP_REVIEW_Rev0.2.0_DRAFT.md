# NCVES PH-00 / FND-008 Batch007 — No-Direct-WI Gap Review

**Artifact ID:** NCVES-FND008-B007-WI-GAP-001  
**Revision:** Rev0.2.0 DRAFT / ENGINEERING RESEARCH / NOT ACCEPTED  
**Session:** 051  
**Date:** 2026-12-27  
**Scope:** SYS-151–SYS-175 requirement-to-Roadmap traceability. Normative effect NONE.

## Verified baseline
The Session049 25-row re-performance matrix records 7 DIRECT_CANDIDATE, 6 PARTIAL_CANDIDATE, 7 PARTIAL_CROSS_PHASE_CANDIDATE and 5 NO_DIRECT_WI. The five no-direct-WI requirements are SYS-152, SYS-162, SYS-164, SYS-170 and SYS-171. The corrected summary is in Review Rev0.1.1 blob `9806fc460ca08f2a9b13d14dfa5f63c176235323`.

## Gap interpretation
NO_DIRECT_WI means no reviewed Roadmap WI directly owns the material obligation. It does not mean the requirement is invalid or inapplicable. Adjacent WIs are not full coverage.

SYS-152 and SYS-162 are related but distinct:
- SYS-152: defect/incident/CAPA lifecycle, including corrective-action effectiveness and lessons linkage.
- SYS-162: security/privacy incident response, including containment, evidence preservation, notification/escalation and recovery.
They may share records/processes only if their semantics remain distinct.

## Owner-neutral candidate boundaries
| Requirement | Candidate work scope | Minimum evidence direction |
|---|---|---|
| SYS-152 | Defect/incident/CAPA lifecycle, severity, deduplication, root cause, corrective action, effectiveness, lessons and regression links | State/event model; dedup/reopen cases; corrective-action effectiveness; stable defect links |
| SYS-162 | Security/privacy incident detection, containment, evidence preservation, notification authority, recovery and post-incident review | Tabletop/exercise; notification provenance; recovery proof; evidence custody |
| SYS-164 | Publication approval bound to exact artifact/commit, classification, destination, approver and scan evidence | Approval-to-SHA binding; missing/expired approval rejection; destination-change and mutation negatives |
| SYS-170 | License inventory, compatibility, redistribution obligations, notices/source offers, dependency closure and qualified legal/IP review | License fixture suite; dependency inventory; notices/source-offer verification; qualified review |
| SYS-171 | Data residency, jurisdiction, processor/subprocessor roles, transfer basis and region/provider routing | Data-flow/region inventory; processor evidence; transfer decision; unauthorized-region/provider negatives |

The companion matrix preserves row-level adjacent coverage, unmapped obligations, candidate scope, evidence direction and authority boundary.

## Options for later Owner disposition
1. Add a WI through a controlled Roadmap successor.
2. Expand an existing WI only if its purpose and acceptance criteria legitimately cover the added obligation.
3. Split the obligation across WIs with explicit dependencies and no false full-coverage claim.
4. Record applicability/exclusion only through the approved Owner-controlled process.

No option is selected. No WI ID, Gate, owner, phase assignment, acceptance threshold or canonical traceability mapping is created. No PH-11 implementation is started.

## Next bounded work
Continue Batch007 by decomposing the six PARTIAL_CANDIDATE and seven PARTIAL_CROSS_PHASE_CANDIDATE rows into atomic obligation-to-WI relationships. Keep all mappings proposed until approved. In parallel, continue SYS-172–175 descriptor, module-edge and authority-map evidence. Do not start Batch008 or downstream implementation.

## Status
Candidate gap package only. Canonical traceability unchanged. FND-008 execution NOT EXECUTED. Batch007 OPEN / INCOMPLETE_DRAFT; PH-00 ENGINEERING IN PROGRESS / NOT ACCEPTED; GATE-00 OPEN; Independent Audit NOT STARTED; PH-01 NOT AUTHORIZED; Batch008 deviation UNRESOLVED.

**End of Rev0.2.0 DRAFT.**
