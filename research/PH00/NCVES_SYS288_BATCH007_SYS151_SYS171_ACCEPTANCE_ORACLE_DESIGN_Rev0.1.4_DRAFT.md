# NCVES FND-008 Batch007 — SYS-151–SYS-171 Adversarially Refined Acceptance and Oracle Design

**Artifact ID:** NCVES-FND008-B007-SYS151-171-ACCEPTANCE-ORACLE-001  
**Revision:** 0.1.4  
**Status:** DRAFT / PROPOSED ONLY / NOT EXECUTED  
**Date:** 2026-12-26

## 1. Purpose and source baseline

This successor preserves the row-specific adversarial challenge from `NCVES_SYS288_BATCH007_SYS151_SYS171_ADVERSARIAL_ORACLE_CHALLENGE_Rev0.1.0_DRAFT.md` and its 21-row matrix. Rev0.1.3 remains the prior proposed acceptance/oracle design; this Rev0.1.4 supersedes it for current navigation solely to correct the governing mandate reference. Rev0.1.3 and earlier versions remain unchanged.

Pinned sources:
- Mandate Rev0.6.1 APPROVED / ACTIVE (OWNER APPROVAL RECORDED) — blob `b85f43ef4b7309ddee9ceac15febebb325727b12`.
- System Contract Rev0.3.0 — blob `e6a0bf2f11ac32467db93595202566b9e96cc575`.
- System Requirements Register Rev0.1.0 DRAFT — blob `48ba9c818ce27ba001fef303e790782f726b39fe`.
- Contract Traceability Rev0.3.0 — blob `05ba18d3297d5ca7704c451868cb8a361de22b81`.
- FND-008 source test — blob `ae4100b1cfd102d2f6bf0ac1b3d493ab42ccf075`.
- Adversarial challenge report — blob `376ddd603b896cc8bc9bfee1c966fb6e70c34d97`.
- Adversarial challenge matrix — blob `1e58f9874ceb87a45765efad68d2850b1e21511f`.

Scope remains SYS-151–SYS-171: 21 records in the global 310-record FND-008 review, outside the 38 direct PH-00 phase-mapped candidate requirements. This work is PH-00 readiness research only. It does not implement PH-11, close GATE-10 or authorize PH-01.

## 2. Changes from Rev0.1.2

1. Replaced broad or conditional acceptance language with explicit observable conditions and row-specific adversarial checks.
2. Added stale approval, expiry, revocation, recovery, scope drift, mixed-content, transitive dependency and derivative-provenance cases.
3. Strengthened the distinction between technical evidence and Owner/legal authority.
4. Made Oracle common-mode risk explicit for each row. An Oracle that shares the SUT's mutable inventory, policy, fixture or trust root cannot be called independent without additional evidence.
5. Kept policy thresholds, legal applicability, roles, retention periods, risk tiers and other Owner-controlled inputs unresolved rather than inventing values.
6. Limited claims to the declared test corpus, inventory, environment and deployment context. No finite scanner or fixture set proves universal absence or resistance.

## 3. Row-specific criteria and Oracle contract

The complete 21-row matrix is `research/PH00/NCVES_SYS288_BATCH007_SYS151_SYS171_ACCEPTANCE_ORACLE_MATRIX_Rev0.1.3_DRAFT.csv`. For each requirement it records:
- revised proposed measurable acceptance criteria;
- positive verification scenario;
- negative/adversarial scenario;
- Oracle independence and common-mode risk;
- prerequisites and unresolved authority inputs;
- implementation and verification WI candidates/gaps;
- gate relation and draft status.

The criteria are deliberately conditional where the required policy input is not approved. A missing threshold, role policy, data taxonomy, retention schedule, distribution model or legal applicability decision is a blocker to execution, not a value the Engineer may choose.

## 4. Cross-row Oracle requirements

Before any future test execution, each Oracle specification must pin:
- expected-result authority and revision;
- fixture identity, provenance and exact bytes;
- SUT commit/build/configuration and environment;
- separate expected-result derivation and any shared code/data/source;
- mutation/common-mode cases capable of fooling both SUT and Oracle;
- observation method, raw output and evidence custody;
- independent reviewer role and conflict-of-interest controls;
- residual limitations and conditions for ORACLE NOT ESTABLISHED.

A second run of the same model, scanner, policy engine or data pipeline is not independent by repetition alone. A human or legal reviewer is an authority for decisions within their remit, not a substitute for technical evidence about system behavior.

## 5. Owner-controlled and external inputs

The following are intentionally not invented:
- SYS-151: risk taxonomy, thresholds, affected-scope and waiver authority;
- SYS-152: lifecycle, escalation and effectiveness policy;
- SYS-153: threat-model boundary and inventory authority;
- SYS-154/163: sensitivity trigger, classification taxonomy and approval authority;
- SYS-155/157: identity, permission, session and revocation policy;
- SYS-156: secret taxonomy, scan scope and exception/rotation authority;
- SYS-158: trusted baseline, custodian, trust root and tamper-evidence model;
- SYS-159: action authorization boundaries and fixture governance;
- SYS-160/161: component inventory scope, vulnerability freshness, risk tiers and test coverage rules;
- SYS-162: incident severity, internal timing and qualified external-notification review;
- SYS-164/165: disclosure authority, approved service registry and egress enforcement;
- SYS-166: purpose taxonomy and field-level necessity;
- SYS-167/168: retention schedule, legal hold, deletion model, processor evidence and backup behavior;
- SYS-169/170: provenance/license schema, distribution model and qualified IP/legal authority;
- SYS-171: deployment context, processor roles, transfer facts and qualified legal review.

## 6. FND-008 completeness remains distinct

This matrix is not a substitute for the FND-008 source Register fields. The live Register still records, for all 21 rows, owner pending assignment, priority/risk/applicability unassessed, acceptance criterion pending decomposition, validation pending, change-history reference pending and attribute assessment INCOMPLETE_DRAFT. Origin remains UNKNOWN / NOT ESTABLISHED in the separate lineage work.

FND-008 requires review of all 310 proposed requirements across the full attribute set. Completing this 21-row acceptance/oracle design alone cannot close Batch007 or FND-008.

## 7. Status and limitations

- Matrix/report: DRAFT / PROPOSED ONLY.
- Criteria and Oracle contracts: NOT OWNER APPROVED.
- Oracle independence: NOT ESTABLISHED FOR EXECUTION until per-case source/fixture/common-mode evidence is supplied.
- FND-008 execution: NOT EXECUTED.
- Batch007: OPEN / INCOMPLETE_DRAFT; SYS-172–SYS-175 remain outstanding.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN.
- Independent Audit: NOT STARTED.
- PH-01: NOT AUTHORIZED.
- PH-11/GATE-10: NOT IMPLEMENTED / NOT VERIFIED / NOT ACCEPTED.

No source Contract, Register, Traceability, Roadmap, Mandate or Owner Decision was modified. No test, CI, security scan, SBOM, legal review, independent audit or acceptance is claimed.

**End of draft.**


## 5. Authority-reference correction (Rev0.1.4)

Rev0.1.3 pinned Mandate Rev0.6.0 as DRAFT. The Owner subsequently approved Rev0.6.0; its status-only successor Rev0.6.1 is APPROVED / ACTIVE and retains the normative body unchanged. This successor updates the current mandate reference to Rev0.6.1, blob `b85f43ef4b7309ddee9ceac15febebb325727b12`.

This is a metadata/authority-reference correction only. The 21 proposed acceptance criteria, adversarial cases, oracle-independence limitations, Owner-controlled inputs, and NOT EXECUTED status are unchanged. Mandate approval does not approve this design, execute tests, establish oracle independence, close GATE-10, authorize PH-01, or authorize downstream implementation.
