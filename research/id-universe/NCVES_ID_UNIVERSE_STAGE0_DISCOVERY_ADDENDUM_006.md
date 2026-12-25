# NCVES ID Universe — Stage 0 Discovery Addendum 006

**Document ID:** NCVES-ID-STAGE0-ADD-006  
**Revision:** 0.1.0  
**Status:** DRAFT / ENGINEERING CORRECTION / NO NORMATIVE EFFECT  
**Prepared:** 2026-12-25  
**Target branch:** engineering/ncves-id-universe-layered-20261225  
**Parent:** NCVES-ID-STAGE0-ADD-005

## 1. Correction to Addendum 005 deliverables

A post-write read-back of the Rev0.1.1 draft family catalogue and baseline inventory found a path-reference defect: the first source-path entry had been mechanically changed to `NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.1_DRAFT.csv`, although the actual pinned source remains `NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv` with blob `48ba9c818ce27ba001fef303e790782f726b39fe`.

The candidate family catalogue Rev0.1.1 also had an inconsistent EAX observation label: count 123 but status `OBSERVED_THROUGH_121`.

These were metadata defects in the newly generated research artifacts, not changes to the pinned source register or EAX records. The earlier Rev0.1.1 artifacts are preserved unchanged as historical records. Corrected successors are supplied:
- `NCVES_ID_UNIVERSE_CANDIDATE_FAMILY_CATALOGUE_Rev0.1.2_DRAFT.csv`
- `NCVES_ID_UNIVERSE_BASELINE_INVENTORY_Rev0.1.2_DRAFT.csv`

The successors restore the exact Rev0.1.0 source path and update the EAX sequence label to `OBSERVED_THROUGH_123`.

## 2. Status

The 55-row test-ID decomposition and nine-prefix counts from Addendum 005 are unchanged. The 512 provisional register-record subtotal is unchanged. No source register, protected branch, normative contract, owner decision, or production registry was modified.

This correction does not close IDU-011, freeze Layer 1, initiate Auditor review, or authorize production ID allocation. Stage 0 and Layer 1 remain IN PROGRESS.
