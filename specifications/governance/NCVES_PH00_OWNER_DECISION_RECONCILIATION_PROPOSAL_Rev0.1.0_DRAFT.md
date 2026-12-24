# NCVES PH-00 Owner Decision Register Reconciliation Proposal — Draft

**Document ID:** NCVES-GOV-ODR-PROP-001  
**Revision:** 0.1.0  
**Status:** PROPOSAL / OWNER DECISION REQUIRED  
**Normative effect:** NONE  
**Related finding:** NCVES-PH00-F-008

## 1. Authority boundary

The controlled 15-row Owner Decision Register is not modified by this proposal. No decision is approved, no missing decision ID is allocated, and the original ODR-PH00-011 record remains immutable until a separately authorized revision is prepared.

## 2. Missing Charter §15 decision

Charter §15 item 7 asks whether public NASA/Microsoft/Apple/NIST methodology references are applicable to the intended NCVES scope. The 15-row register has no corresponding decision.

Proposed question (ID intentionally NOT ALLOCATED): "Which public methodology references, if any, are applicable to NCVES's intended scope, and what limitations or exclusions apply?" Evidence should include intended scope, relevant public source revisions, applicability analysis, and explicit non-endorsement/non-conformity boundaries. This decision must not be silently inferred from the presence of reference links.

## 3. ODR-PH00-011 is compound

The existing question combines two independent decisions:
- proposed successor A: approve the product-level success-measure definitions, numerator/denominator rules, exclusions and reporting cadence;
- proposed successor B: set numerical target values only after representative workload, risk, capacity and cost characterization.

Candidate identifiers `ODR-PH00-011A` and `ODR-PH00-011B` are placeholders for discussion only, not allocated controlled IDs. The original ODR-PH00-011 remains PENDING_OWNER_DECISION and is not split in the controlled register by this proposal.

## 4. Reconciliation procedure

1. Compare every Charter §15 decision against the controlled ODR register.
2. Confirm whether each is a decision, a deferrable implementation detail or a later-phase pilot decision.
3. Have the Owner approve or reject proposed decision questions and identifiers.
4. Only then create a successor register revision with immutable predecessor/successor references.
5. Preserve every existing status and Owner disposition; no engineering or auditor role may supply an Owner answer.

## 5. Current status

All 15 current decisions remain PENDING_OWNER_DECISION. The methodology applicability decision remains missing from the controlled register. ODR-PH00-011 remains compound. This proposal does not close F-008 or Gate-00.
