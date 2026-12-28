# NCGS-F-042 — Refinement-level token / display-label reconciliation

**Date:** 2026-12-28  
**Finding:** NCGS-F-042 (Researcher-owned; original status OPEN)  
**Affected IDs:** NCGS-000110–000118; NCGS-000121–000126  
**Engineering disposition:** BOUNDED RESEARCH COMPLETE / OWNER DECISION REQUIRED / NOT IMPLEMENTED  
**Normative effect:** NONE

## 1. Scope

Resolve the specific ambiguity between the six expanded refinement labels in NCGS §5.1 and the short values accepted by the current contract-index schema. Inspect only the relevant contract clauses, current schema, existing SEC-001 and synthetic index fixtures, and the finding matrix. No broad contract or repository survey.

## 2. Verified evidence

| Artifact | Exact identity | Result |
|---|---|---|
| Rev0.4.0 candidate contract | commit `3fccdf5ec5196c81dfe13d221b3cc06c2e3f3675`; blob `5a3544cf3f10610918408ff9a04a1eabfc525657`; §5.1 lines 172–204 | §5.1 says serialized `refinement_levels` are values from L0 through L5 (line 192), but lists expanded labels `L0_GOVERNANCE` through `L5_VERIFICATION` (lines 196–201). It gives no explicit token-to-label mapping. |
| Contract-index entry schema | `contracts/NCGS/schemas/contract-index-entry.schema.json`; blob `4cbf319dd07517a8f49cd1c21a800a94e1d39eed` | `refinement_levels.items.enum` is exactly `L0,L1,L2,L3,L4,L5`. |
| SEC-001 index fixture | `contracts/NCGS/tests/fixtures/contract-index/valid-sec001.json`; blob `8da64ea925402ceda98a0139045b4d55a704be34` | Uses `L1,L2,L3,L4`. |
| Complete synthetic index fixture | `contracts/NCGS/tests/fixtures/contract-index/valid-complete-index.json`; blob `3990e133a47236b521dbf34e5b0c5e6deb0aa8e9` | Uses `L0` in its synthetic record. |
| Negative refinement-order fixture | `contracts/NCGS/tests/fixtures/contract-index/invalid-refinement-order.json`; blob `8bc3b122b458a583827d775059f36efaa0b38337` | Uses valid short tokens in reverse order, showing ordering is a separate constraint from token vocabulary. |

## 3. Finding

**CONFIRMED:** The current schema and existing fixtures consistently use short serialized tokens `L0` through `L5`. The prose uses expanded forms as labels but does not explicitly state that they are display labels corresponding one-to-one to those serialized tokens.

**NOT CONFIRMED:** There is no evidence that the current schema or fixtures accept expanded forms as serialized values. The observed implementation boundary is clear; the contract's label mapping is not.

**BOUNDED INFERENCE:** The most coherent interpretation is that `L0`–`L5` are canonical serialized values and the expanded forms are human-readable labels. This follows the explicit sentence at NCGS-000110 and the exact schema enum. It remains an interpretation until Owner approves it.

## 4. Proposed mapping for Owner decision

| Canonical serialized value | Display label |
|---|---|
| `L0` | `L0_GOVERNANCE` |
| `L1` | `L1_PRODUCT` |
| `L2` | `L2_ARCHITECTURE_OR_STAGE` |
| `L3` | `L3_SUBSYSTEM_OR_INTERFACE` |
| `L4` | `L4_FUNCTION_OR_COMPONENT` |
| `L5` | `L5_VERIFICATION` |

Recommendation: approve short tokens as the only canonical serialized enum; treat expanded forms solely as display labels. Do not accept expanded forms as alternate serialized aliases. If approved, add one concise mapping table/normative sentence to §5.1 and retain the current schema enum and fixture values unchanged.

## 5. Minimal post-approval checks

1. Positive: each of the six canonical values is accepted.
2. Negative: each expanded display label is rejected when supplied as a serialized `refinement_levels` value.
3. Mapping: each canonical token maps to exactly one display label and vice versa.
4. Ordering: retain the existing canonical L0→L5 order rule; reverse order remains invalid.
5. Validate the exact candidate schema and fixtures with the Draft 2020-12 validator, then obtain Independent Auditor retest.

## 6. Status and exclusions

- Contract/schema/fixture inspection: **VERIFIED** for the exact artifacts above.
- Static consistency check: **OBSERVED PASS** — schema declares six short tokens; two valid fixtures use only allowed short tokens (five values total); zero invalid fixture values. This is a bounded in-session check, not execution of the project test suite.
- Semantic label mapping: **UNDERSPECIFIED / OWNER DECISION REQUIRED**.
- Implementation: **NOT IMPLEMENTED**.
- Tests and CI: **NOT EXECUTED**.
- Independent Auditor: **NOT RETESTED**.
- No contract, schema, registry, fixture, validator, or protected branch was changed.

See **ODR-040**.