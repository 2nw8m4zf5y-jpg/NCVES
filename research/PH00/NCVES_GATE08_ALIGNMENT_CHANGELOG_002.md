# NCVES Gate-08 Alignment Change Log 002

**Date:** 2026-12-31  
**Status:** CORRECTIVE VALIDATOR SUCCESSOR / CI RETEST PENDING / NON-NORMATIVE

## Observed failure

Push-triggered NCVES Foundation Validation run `52967884267`, exact head `07c4946b06856cf479ed65ddb2c5e7431ad77a25`, failed in `validate_foundation.mjs` at the Gate-08 assertion. The validator expected a pipe-delimited table row, while Phase Tracker Rev0.4.0 expresses the Gate-08 state as a plain-text line. The three-family fixture step passed; downstream validation steps were skipped.

## Corrective change

- Phase Tracker successor Rev0.4.1 removes a duplicated blocker phrase and records the CI limitation.
- README successor Rev0.2.1 points to tracker Rev0.4.1.
- Validator successor Rev0.2.1 checks the actual plain-text Gate-08 line. All other assertions remain: Owner Disposition ODR-REQ-001 Option A, Oracle/evaluation criteria, active Mandate Rev0.7.1, PH-01 authorization boundary and README pointer.

## Authority boundary

ODR-REQ-001 Option A remains the Owner-selected canonical Gate-08 name: **Independent review**. Oracle/evaluation readiness remains acceptance criteria. No Gate pass, Oracle authority, Contract/Roadmap normative change, PH-00 acceptance or PH-01 authorization is implied.

**Exact-head CI retest:** PENDING.
