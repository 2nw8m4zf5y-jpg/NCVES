# NCGS-ENG-PKG-009 — F-021 AI/Automation Delegation Guard

**Status:** NON-NORMATIVE GUARD IMPLEMENTED / NORMATIVE CONFLICT OPEN / RETEST PENDING  
**Baseline:** 4b54e87dd181e56b2966710f4ebf0ef5ffa012da

## Implemented
- Delegation record schema now requires delegate_type: HUMAN, AI or AUTOMATION.
- Added deterministic semantic validator that rejects AI/automation capabilities matching the explicit prohibitions in NCGS-000514 and NCGS-000518: contract/owner-decision approval, implementation authorization, delivery acceptance, waiver issuance and owner-controlled conflict resolution.
- Added timezone-aware validity interval validation and rejects reversed/empty intervals.
- Added positive/negative policy tests for human read-only delegation, AI approval, automation waiver and invalid interval.

## Normative conflict remains
NCGS-000390 still says the Engineering agent/AI has no owner approval, acceptance, merge or release authority “unless separately delegated.” This is broader than, and conflicts with, the absolute AI/automation prohibitions in NCGS-000514 and NCGS-000518. Engineering did not edit normative text. The consolidated Owner Decision Register ODR-002 requests a role split and removal of the AI delegation exception.

## Verification limits
The semantic validator does not cryptographically verify signatures, establish trusted key custody, prove issuer authority or validate revocation against an external event store. Those remain separate controls. Tests are NOT EXECUTED in CI because the runner fails before steps. F-021 remains CRITICAL / OPEN until Owner resolves the normative conflict, validators execute on exact SHA and Independent Auditor retests.
