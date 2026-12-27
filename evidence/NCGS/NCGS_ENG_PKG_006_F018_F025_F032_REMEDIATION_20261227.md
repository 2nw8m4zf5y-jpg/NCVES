# NCGS-ENG-PKG-006 — F-018 / F-025 / F-032 and F-014 decision boundary

**Status:** PARTIALLY IMPLEMENTED / RETEST PENDING / MULTIPLE FINDINGS OPEN  
**Branch:** engineering/ncgs-rev040-audit064-remediation-20261227  
**Baseline:** b9a1b35cfa394227c0832b41831ea433098b0858

## F-025 — Contract template
Created the required path contracts/NCGS/templates/CONTRACT_TEMPLATE_Rev0.1.md. It contains all 16 §9 sections, a structured requirement record with strength/rationale/applicability/acceptance condition, explicit N/A rationale procedure, and §29.1-compliant static document identity with external metadata/event pointers. Added a synthetic sample contract and structural tests. No real contract is declared conformant by the sample.

## F-018 — Per-contract directory
Added contracts/NCGS/README.md and a Git symlink from the NCGS contract directory to the existing canonical Rev0.4.0 Markdown source. The canonical source file remains in contracts/canonical and its bytes are not duplicated or moved. This is a navigation/structure mitigation, not a claim that the finding is closed. Independent Auditor must decide whether the symlink satisfies §15 and whether further controlled path migration is required.

## F-032 — CI schema coverage
Added validate_schema_set.py to meta-validate every *.schema.json file under contracts/NCGS/schemas using Draft202012Validator.check_schema. Added an explicit workflow step before unit tests. The workflow already discovers all test_record_schemas.py and test_template_structure.py tests. CI run after the F-022 schema commit failed before steps; the new meta-validation step is therefore NOT EXECUTED.

## F-014 — Normative self-conformance
No normative text was changed. A specific Owner decision proposal is provided because the candidate's missing assumptions/preconditions, interfaces/ownership, postconditions and failure-semantics content cannot be repaired by an Engineering-only interpretation. F-014 remains OPEN / BLOCKED FOR NORMATIVE EDIT until Owner authorizes an exact candidate-only amendment.

## Verification and boundaries
- All new test code and schemas remain NOT EXECUTED in CI because the runner fails before steps.
- The synthetic template sample proves only structural fixture shape if its tests later pass; it is not an approved contract.
- No changes to main, Rev0.3.2, Frozen F001–F120, Researcher branch, Auditor branch or normative contract text.
- No merge, release, approval, activation, independent finding closure or Owner acceptance is claimed.
