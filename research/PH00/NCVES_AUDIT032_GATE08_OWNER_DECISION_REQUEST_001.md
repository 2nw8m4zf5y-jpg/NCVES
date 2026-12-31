# NCVES-AUDIT-032 — Gate-08 Owner Decision Request 001

**Request ID:** NCVES-AUDIT032-ODR-REQUEST-001
**Date:** 2026-12-31
**Status:** OWNER DECISION REQUIRED / NOT A CONTROLLED ODR ENTRY
**Affected findings:** NCVES-AUDIT-032-F-001; NCVES-PH00-F-009
**Normative effect:** NONE

## 1. Decision context

The active working sources present the following:

- Roadmap Rev1.2.0 §12: `NCVES-GATE-08 — Independent review`.
  - Source: Documents branch `docs/ncves-universal-roadmap-rev1.2.0-20261224`, blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`.
- System Contract Rev0.3.0 §19: `NCVES-GATE-08 — Independent review`.
  - Source: NCVES active engineering branch, blob `e6a0bf2f11ac32467db93595202566b9e96cc575`.
- Contract §26.2 maps PH-08 to Gate-08 with Oracle/reviewer data policy and Oracle Registry/fail-closed tests.
- Contract §27 defines Gate-08 acceptance criteria: critical claim/function classes have evaluation strategies; critical evaluated claims/functions have justified Oracles or qualified human routes; uncovered critical functions and missing/common-mode Oracle tests fail closed; an independent challenge is required.
- Current Phase Tracker Rev0.3.0 DRAFT, blob `bd6b66533ffd673279be100035544fea0c77aa8d`, labels Gate-08 CONFLICTED / OWNER DIRECTION REQUIRED and cites Mandate Rev0.5.0.
- README blob `93351b71ee4c7f145e87f219c6972c5caf1fec4b` links the legacy Phase Tracker.
- Validator blob `7b1bc08a64acc1308d1af174b7008d651dcffb8b` reads the legacy tracker and asserts the label “Oracle and evaluation readiness”.

## 2. Engineering recommendation (not a decision)

Retain **Independent review** as the canonical Gate-08 name, because this matches both Roadmap §12 and Contract §19. Treat Oracle/evaluation readiness as mandatory Gate-08 acceptance criteria and PH-08 work, not as an alternative gate name. This reconciles the label with the measurable criteria without creating another Gate ID.

## 3. Owner decision required

Please confirm whether Engineering is authorized to implement the recommended interpretation:

**A.** Gate-08 canonical name remains **Independent review**; Oracle/evaluation readiness remains part of its acceptance criteria. Engineering may create immutable successor versions of the current tracker, README and validator, align the validator to the exact current tracker and active Mandate Rev0.7.1, then run exact-head CI and cross-repository read-back.

Alternative B: Owner directs a different canonical name. This requires controlled successor changes to the Roadmap and Contract, impact analysis and independent review before implementation.

Alternative C: Owner directs a split or additional gate model. This conflicts with the current exactly-eleven-Gates contract/roadmap rule and requires a controlled Owner-approved change to both normative drafts; Engineering must not create a new Gate ID independently.

No option is selected in this request. The controlled Owner Decision Register is not modified.

## 4. Preconditions and limits

Even after the Owner decision, Gate-08 will not be declared passed merely by correcting the label or validator. Oracle/evaluation evidence, independent challenge, exact tested revisions, residual-risk treatment and Owner acceptance remain separate.

No tracker, README, validator, Roadmap, Contract or controlled register was changed as part of this request.

**End of Owner Decision Request 001.**
