# NCVES-SYS-017 — Reversible Evolution Dimension Coverage Review 001

**Status:** NON-NORMATIVE EVIDENCE REVIEW / NOT APPROVED / NOT EXECUTED  
**Normative effect:** NONE  
**Requirement:** NCVES-SYS-017  
**Existing test:** FND-020 (combined SYS-014/SYS-017)  
**No new test ID assigned.**

## 1. Purpose and source baseline

This review decomposes the existing SYS-017 clause into evidence dimensions to assess whether the current FND-020 draft gives observable review coverage. It does not amend the requirement, create acceptance criteria, or authorize implementation.

Exact clause in System Contract Rev0.3.0 (blob `e6a0bf2f11ac32467db93595202566b9e96cc575`):

“Schema, interface, and method changes MUST be versioned and have migration, compatibility, and rollback strategies proportionate to impact.”

Existing verification text: “migration and compatibility tests.”

## 2. Source and artifact basis

- B02 Evidence Matrix Addendum 001 (blob `12348711e6f7c8014e5f50e1528638726fe72e35`):
  - B02:E-18 NIST SP 800-160 Vol.1 Rev.1: life-cycle, complexity and safe recovery context; no universal rollback guarantee.
  - B02:E-22 SLSA Build Provenance v1.2: build artifact provenance, builder identity, build definition and run details; does not establish truth or source rights.
  - B02:E-23 NIST SP 800-128: configuration baselines and change control; not a universal migration/rollback procedure.
- Field-Evidence Claim-Support Reassessment 006 (blob `ee64dd3c23a0e702271632bcb6a310429689f862`): confirms these source limits and states that irreversible changes may require an explicit forward-recovery/compensation approach rather than a fabricated rollback path.
- Proposal 004 SYS-017 row (blob `6904172d85478fb6349a42a26f9d7ec9f1c74113`): candidate evidence fields include schema/API/method version, compatibility window, migration plan, deprecation/supersession, rollback or forward-recovery plan, backup/restore evidence and irreversibility rationale. Candidate remains NOT_APPROVED.
- Decision Evidence Request Map 002 SYS-017 row (blob `e47a1cad0624e3e0b45af5bda1312c6f9f9e4de2`): no direct ODR identified; architecture/reliability/security review and Auditor review of change-control evidence are recorded; impact classes and compatibility/rollback criteria remain unresolved.
- Unresolved Field Index 003 SYS-017 row (blob `ca94aeaab460bccbe816ac3c6fb9c48516eae066`): origin NOT ESTABLISHED; ownership, priority, applicability, rationale, evidence, acceptance and change-history disposition remain pending.
- FND-020 acceptance-test row (blob `ae4100b1cfd102d2f6bf0ac1b3d493ab42ccf075`) and protocol row (blob `9fa27f7bc195454c697bb77c35f79d6491cf551e`).

## 3. Existing FND-020 coverage

FND-020 combines SYS-014 and SYS-017. Its current procedure says to compare minimal modular versus distributed/autonomous design, require measurable justification, and inspect schema migration/rollback. Its expected result names schema, interface and method changes, versioning, compatibility, migration and rollback considerations or explicit unresolved status.

The test remains:
- specification status: SPECIFIED_ARCHITECTURE_REVIEW_REQUIRED;
- fixture pin: NOT_PINNED;
- tool: NOT_ASSIGNED;
- oracle/expected-result details: NOT_DEFINED;
- execution: NOT_EXECUTED;
- readiness: NOT_READY.

Therefore FND-020 is a high-level review prompt, not evidence that any migration or rollback behavior has been tested. Its method-specific and interface-specific procedure is incomplete. Backup/restore, deprecation, forward recovery, compatibility direction/window and impact-proportionality are not explicit procedure dimensions.

## 4. Dimension coverage result

The companion CSV matrix contains ten dimensions:
1. schema version identity;
2. interface/API version identity;
3. method version identity;
4. compatibility scope/window;
5. migration strategy;
6. rollback feasibility and limits;
7. forward recovery/compensation;
8. backup and restore evidence;
9. deprecation/supersession;
10. impact proportionality and evidence disposition.

Each row distinguishes existing FND-020 coverage from observable gaps and authority-pending values. The dimensions are an analytical decomposition of the existing clause and candidate evidence fields, not new normative requirements.

## 5. Bounded findings

- FND-020 is the existing combined test. Do not create a duplicate test ID.
- FND-020's expected result is broader than its procedure. Interface and method versioning are named in the expected result but not operationalized in the procedure.
- “Migration and compatibility tests” is too broad to establish migration, rollback, restore, forward recovery, deprecation or irreversibility coverage without further case-specific design.
- Reassessment 006 already supports the source-level claim that B02:E-18/E-22/E-23 are relevant but limited. This review does not repeat that source review as a new independent result.
- A rollback strategy is not universally possible. Where rollback is impossible or unsafe, a forward-recovery/compensation approach and explicit irreversibility rationale may be the appropriate candidate evidence.
- No compatibility window, impact class, rollback sufficiency threshold, backup requirement or deprecation period is source-established.
- No direct ODR row is mapped to SYS-017. The absence of an ODR row does not grant authority to define these policies.

## 6. Required next controlled work

Subject to applicable authority and without changing normative artifacts:
- refine FND-020's procedure into observable schema, interface and method change dimensions;
- keep migration, compatibility, rollback and forward-recovery outcomes change-specific;
- define fixture pinning, observation record and oracle authority before any execution;
- retain explicit unresolved status where the applicable strategy or acceptance authority is not established;
- route material impact classes and compatibility/rollback criteria to the architecture/reliability/security authority and Owner as required.

## 7. Explicit non-claims

This review does not:
- approve Proposal 004 or modify the requirement register;
- approve impact classes, compatibility windows, rollback criteria or deprecation policy;
- claim FND-020 passed, ready or executed;
- claim that rollback is possible for all changes;
- assign a new test, requirement, defect or acceptance-criterion ID;
- modify the contract, ODR, test register/protocol, gate or frozen baseline;
- claim Independent Audit or Owner acceptance.

**Result:** SYS-017 has a ten-dimension non-normative coverage matrix. FND-020 remains NOT_READY / NOT_EXECUTED; interface/method procedure detail and recovery/compatibility evidence remain gaps or authority-pending.

**End of SYS-017 Reversible Evolution Dimension Coverage Review 001.**
