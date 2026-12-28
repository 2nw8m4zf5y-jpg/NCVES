# NCGS-F-045 — Requirement-ID example type reconciliation

**Date:** 2026-12-28  
**Finding:** NCGS-F-045  
**Affected IDs:** NCGS-000235, NCGS-000236, NCGS-000237, NCGS-000238  
**Disposition:** RESEARCH COMPLETE / TYPE MISMATCH VERIFIED / OWNER DECISION REQUIRED / OPEN  
**Authority:** Non-normative Engineering investigation only. No contract, schema, registry semantics or identifier allocation changed.

## 1. Exact baseline

- Repository: 2nw8m4zf5y-jpg/Documents
- Branch: engineering/ncgs-rev040-audit064-remediation-20261227
- Baseline commit: 1ed0d78d9eb9b0486c847f97bcde336a684d5aae
- Candidate contract path: contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md
- Candidate contract blob: 5a3544cf3f10610918408ff9a04a1eabfc525657
- Registry path: contracts/NCGS/registry/NCGS_ID_Registry_Rev0.4.0.json
- Registry blob: cb4e63da7cd4f0790b0bb0198d29d6959cd45535
- Registry schema path: contracts/NCGS/schemas/ncgs-id-registry.schema.json
- Registry schema blob: 97fa2a20ed597a05d8d3a1eba9eb64be78438f80
- Registry entries: 757.

## 2. Direct observations

Contract §10.1 states at line 384: “Each requirement MUST receive a stable ID that does not change when its wording is edited.” The examples paragraph NCGS-000235 at line 389 introduces three bullet examples at lines 391–393.

The exact 757-ID registry classifies them as follows:

| NCGS ID | External value | Registry namespace | Registry reference_type |
|---|---|---|---|
| NCGS-000236 | NAGAPLAS-CGF-001-LIF-001 | lifecycle | LIFECYCLE_EVENT_ID |
| NCGS-000237 | NAGAPLAS-PRODUCT-120-F022-REQ-003 | requirement | REQUIREMENT_ID |
| NCGS-000238 | NAGAPLAS-AI-INTEROP-001-WRITE-REQ-004 | requirement | REQUIREMENT_ID |

The registry schema explicitly distinguishes REQUIREMENT_ID from LIFECYCLE_EVENT_ID in its reference_type enum. The first example is therefore not a requirement identifier according to the same candidate's machine-readable registry and schema.

This confirms a real example-classification/type mismatch. It does not prove that the lifecycle-event ID itself is invalid, nor does it justify changing the external identifier's type.

## 3. Root cause and scope

- CONFIRMED: the first item is a lifecycle-event ID, while the section introduces examples under a requirement-ID rule.
- CONFIRMED: the two following examples are typed REQUIREMENT_ID.
- UNKNOWN: why the lifecycle-event identifier was selected as the first example.
- NOT ESTABLISHED: whether the author intended a general identifier-format illustration or a requirement-ID example set.
- NOT AUTHORIZED: changing the contract wording, registry classification, or assigning a replacement identifier.

## 4. Owner decision ODR-036

Owner must select one of these interpretations:

**Option A — Requirement-only examples.** Replace the first bullet with a verified REQUIREMENT_ID from an exact, approved source contract and preserve the lifecycle-event identifier only in a separately labelled lifecycle example elsewhere. This option requires proof that the replacement identifier exists and is approved; Engineering must not invent one.

**Option B — Separate identifier classes.** Retain all three existing values, but split the presentation into an explicitly labelled “Requirement-ID examples” subsection containing NCGS-000237 and NCGS-000238, and a separately labelled “Lifecycle-event ID example” containing NCGS-000236. This preserves the existing source references and avoids implying that a lifecycle event is a requirement.

**Recommendation:** Option B. It preserves all existing identifiers and registry typing while removing the ambiguity with the smallest semantic change. This is a recommendation, not approval.

ODR-036 must also confirm whether the correction applies only prospectively to Rev0.4.0 or requires review of prior revisions and downstream references.

## 5. Proposed verification after approval

1. Positive: every item under “Requirement-ID examples” resolves to exactly one registry entry with namespace=requirement and reference_type=REQUIREMENT_ID.
2. Negative: an entry typed LIFECYCLE_EVENT_ID is rejected if placed in the requirement-only example set.
3. Positive: a separately labelled lifecycle example resolves to namespace=lifecycle and reference_type=LIFECYCLE_EVENT_ID.
4. Integrity: all referenced values resolve to exact registry entries; no identifier is created, rewritten or reallocated by the validator.
5. Regression: existing registry schema and all unrelated §10.1 stable-ID rules remain unchanged.

The semantic validator must consume the canonical contract source and exact registry artifact pinned by hash. It must not infer the meaning of arbitrary identifier strings from suffixes or regexes alone.

## 6. Status and exclusions

- Contract change: NOT MADE.
- Registry change: NOT MADE.
- Schema change: NOT MADE.
- Identifier allocation: NONE.
- Tests: NOT EXECUTED; this package is research and decision preparation only.
- CI: NOT RUN for this package.
- Independent Auditor retest: PENDING Owner decision and any authorized implementation.
- Owner acceptance: NOT RECORDED.

**Finding verdict:** RESEARCH COMPLETE / OWNER DECISION REQUIRED / OPEN / NOT ACCEPTED.
