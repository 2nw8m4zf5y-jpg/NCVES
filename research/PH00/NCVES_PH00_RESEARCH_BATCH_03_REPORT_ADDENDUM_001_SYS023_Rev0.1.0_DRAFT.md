# NCVES PH-00 Batch 03 — Report Addendum 001: SYS-023 Evidence-Matrix Reconciliation

**Document ID:** NCVES-PH00-B03-ADD-001-SYS023  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-24  
**Normative effect:** NONE  
**Parent report:** `NCVES_PH00_RESEARCH_BATCH_03_SYS019_SYS025_Rev0.1.0_DRAFT.md`, blob `0f704a9fb6a06e1c2b81ce0cf85da90a6b9219d9`  
**Parent evidence matrix:** `NCVES_PH00_RESEARCH_BATCH_03_EVIDENCE_MATRIX_Rev0.1.0_DRAFT.csv`, blob `12ee0a786267b3dbd80363ade190a195b18e853e`

## 1. Purpose and correction

A cross-batch scope/coverage reconciliation identified that the Batch 03 research report contains a SYS-023 finding and preliminary verdict, but the original Batch 03 evidence matrix E-01–E-07 does not map any evidence to SYS-023.

The base report and base matrix are preserved unchanged. This addendum supplies additional source evidence and a requirement-to-evidence mapping for SYS-023. It does not alter the original verdict, requirement status, contract, register, roadmap or Owner Decisions.

## 2. Exact requirement

**NCVES-SYS-023:** The owner MUST be able to approve, reject, defer, or return a proposed baseline with a recorded rationale.

Register source: `NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv`, blob `48ba9c818ce27ba001fef303e790782f726b39fe`, row SYS-023.  
Contract source: Rev0.3.0, §3.1 Roles.

## 3. Additional evidence

### E-08 — NIST SP 800-128, Guide for Security-Focused Configuration Management of Information Systems

Publisher: NIST.  
URL: https://csrc.nist.gov/pubs/sp/800/128/upd1/final  
Inspected: §2.3.7 baseline configuration; §2.3.8 configuration change control; §3.3.2 implementation of configuration change control.

**Direct observation:** NIST describes a baseline as formally reviewed and agreed at a point in time, changeable only through documented change control. It describes change control as proposal, justification, implementation, testing/evaluation, review and disposition, with roles and authorities defined. The approval step is normally performed by the configuration control board, coordinated with the authorizing official and system owner.

**Supports SYS-023:** A proposed baseline decision should be formal, recorded, attributable to an authorized authority and tied to a specific baseline revision. Decision rationale and disposition are part of the change-control record.

**Limitations:** NIST SP 800-128 is U.S. federal security configuration guidance. It does not prescribe NCVES-specific approve/reject/defer/return labels or confer authority on any NCVES role.

### E-09 — NASA Systems Engineering Handbook §6.5, Configuration Management

Publisher: NASA.  
URL: https://www.nasa.gov/reference/6-5-configuration-management/

**Direct observation:** NASA describes baselines as agreed and documented configuration states. Configuration change management includes systematic proposal, justification and evaluation of proposed changes, followed by incorporation of approved changes and verification. The change-control board is chaired by a person with program/project change authority; change requests and their dispositions/rationales are retained.

**Supports SYS-023:** Owner approval must bind to an identified baseline and an accountable change authority. The decision record should preserve proposal, justification, disposition and rationale.

**Limitations:** NASA program/project governance is domain-specific guidance, not automatically binding on NCVES. The exact board structure should be tailored.

### E-10 — NASA Software Engineering Handbook SWE-082, Authorizing Changes

Publisher: NASA.  
URL: https://swehb.nasa.gov/pages/viewpage.action?navigatingVersions=true&pageId=16451632

**Direct observation:** NASA describes authorization before implementation and allows different levels of authority depending on criticality and impact range.

**Supports SYS-023:** Decision authority and approval rigor should be proportional to the baseline's impact and scope; authorization must precede implementation.

**Limitations:** NASA software project guidance; does not define the NCVES owner role or all four required decision dispositions.

## 4. Analysis

The added sources strengthen the existing Batch 03 finding: owner decisions must be immutable, attributable and revision-specific. At minimum, the decision record should bind:

- exact proposed baseline ID and immutable revision/digest;
- decision scope and affected configuration items;
- decision type: APPROVE, REJECT, DEFER or RETURN;
- decision authority identity and authority basis;
- recorded rationale;
- conditions, required changes or rejection grounds;
- effective status and effective time;
- linked proposal, evidence, review and prior decision events.

The four decision types require NCVES-specific semantics:

- APPROVE: the exact proposed baseline becomes eligible for the approved next state, subject to recorded conditions.
- REJECT: the proposal is not accepted; rationale and any permitted resubmission path remain recorded.
- DEFER: no acceptance/rejection occurs yet; the reason, trigger or review date and required information are recorded.
- RETURN: the proposal is sent back for specified corrections or additional evidence; the target revision remains unapproved.

These are proposed semantics, not approved policy. The owner must define whether any decision can be conditional, expire, be superseded or be revoked, and how delegation is controlled.

## 5. Failure modes

- Approval is recorded without an immutable target revision.
- A decision applies to a different baseline than the one reviewed.
- A decision type is inferred from free-text rationale.
- DEFER has no trigger/review date and remains unresolved indefinitely.
- RETURN does not identify required corrections.
- REJECT is silently overwritten by a later proposal.
- Engineer or executor records owner acceptance without authority.
- Decision record is detached from evidence and prior state.

## 6. Proposed verification

1. Submit a proposal pinned to revision A; approve it; verify only revision A is approved.
2. Submit revision B; reject it with rationale; verify revision A's state remains unchanged.
3. Defer a proposal; verify a review trigger/date and required evidence are recorded.
4. Return a proposal; verify required corrections and resubmission linkage are recorded.
5. Attempt a decision by an unauthorized actor; verify denial and an audit event.
6. Change the proposed baseline after decision; verify the prior decision does not silently transfer.
7. Verify every decision event retains actor, authority basis, time, scope, rationale and target digest.

## 7. Verdict and status

**Preliminary verdict remains: CONDITIONAL.**

The source basis for baseline review, change disposition and authorization is now mapped. The requirement still needs NCVES-specific decision-state semantics, owner authority/delegation rules, exact revision binding, decision expiry/revocation and acceptance criteria.

**No acceptance claim:** This addendum does not approve SYS-023, authorize implementation, or constitute independent audit.
