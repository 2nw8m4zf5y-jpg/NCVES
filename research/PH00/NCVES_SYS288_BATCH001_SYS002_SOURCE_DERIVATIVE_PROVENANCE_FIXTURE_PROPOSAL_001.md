# NCVES PH-00 / FND-008 Batch001 — SYS-002 Source/Derivative Provenance Fixture Proposal 001

**Artifact:** NCVES_SYS288_BATCH001_SYS002_SOURCE_DERIVATIVE_PROVENANCE_FIXTURE_PROPOSAL_001  
**Date:** 2026-12-29  
**Status:** NON-NORMATIVE FIXTURE PROPOSAL / NOT APPROVED / NOT EXECUTED  
**Formal test ID:** NONE ASSIGNED  
**Normative effect:** NONE  
**Scope:** NCVES-SYS-002 only.

## 1. Objective and exact clause

The current working input, System Contract Rev0.3.0 (blob `e6a0bf2f11ac32467db93595202566b9e96cc575`), declares SYS-002:

> The system MUST preserve original source content or an authorized immutable reference to it separately from extracted, normalized, translated, summarized, or interpreted content.

Existing verification text: byte/content comparison and source read-back.

The candidate fixture set tests the source/derivative boundary and lineage using synthetic data only. It does not use or retain real third-party source content.

## 2. Source-support limitation

Claim-Support Reassessment 002 establishes:
- PROV-DM/PROV-O provide provenance vocabulary for entities, activities, agents, derivation and attribution.
- They do not enforce immutable storage, prove source authenticity, grant retention authority or establish reuse rights.
- A digest can detect byte changes relative to a previously recorded digest; it does not prove who created the source, whether the capture was authentic, or whether the source was lawfully obtained.

The existing candidate rationale says “Prevent transformations from silently replacing or altering the original source record.” That wording can overstate what provenance vocabulary itself guarantees. A safer candidate wording for future review is:

“Preserve the original source content or an authorized immutable reference separately from derived representations, and maintain explicit lineage so transformed content cannot be mistaken for the original.”

This is a non-normative wording recommendation only; Proposal 004 remains unchanged.

## 3. Fixture design

The companion CSV contains eight cases:
1. Complete synthetic source/derivative lineage.
2. Original content overwritten by transformed content, with no authorized immutable reference.
3. Source and derivative exist but the lineage link is missing.
4. Source digest mismatch relative to the recorded capture digest.
5. Immutable reference exists but use/retention authority is UNKNOWN; no real source content is loaded.
6. Transformation activity/type/version is not recorded.
7. Lineage and digest checks are present while authenticity and custody remain UNKNOWN.
8. Real-source placeholder is not loaded; authorization and retention remain UNKNOWN.

### Oracle boundary

- Original content OR an authorized immutable reference must remain separately identifiable from derived content.
- A derivative must not be represented as the original.
- The lineage relation must be explicit and refer to existing source/derivative entities.
- A recorded digest comparison is an integrity check against the capture record only.
- Missing source preservation, lineage, or transformation record produces a blocked candidate outcome.
- Presence of all lineage dimensions yields only `ELIGIBLE_FOR_LINEAGE_REVIEW_ONLY`.
- Authenticity, custody, lawful use, retention and rights remain separate states; they must not be inferred from provenance or digest match.

No mandatory field names, graph schema, digest algorithm, custody mechanism, immutable-storage provider or retention period is selected.

## 4. Real-source boundary

All actual content fixtures are synthetic. CASE-05 uses a placeholder reference without real source bytes; CASE-08 is a real-source placeholder that is deliberately not loaded.

No real source may be copied, retained, transformed, exported or used until applicable rights, lawful access, reference authorization, retention and deletion decisions are evidenced by the appropriate authority.

## 5. Artifacts

- NCVES fixture CSV: `research/PH00/NCVES_SYS288_BATCH001_SYS002_SOURCE_DERIVATIVE_PROVENANCE_FIXTURES_001.csv`
- Documents fixture CSV: `ncves отчеты/исследования/PH00/NCVES_SYS288_BATCH001_SYS002_SOURCE_DERIVATIVE_PROVENANCE_FIXTURES_001.csv`
- Shared blob SHA: `f60120eb20e8c4976bc5b8e7309f70cea79ad6f1`
- Fixture rows: 8.
- Formal test ID: NONE ASSIGNED.
- Approval: NOT_APPROVED.
- Execution: NOT_EXECUTED.

## 6. Required review before test registration

1. Owner/qualified authority must approve any real-source retention/reference model.
2. Privacy/legal/IP authority must determine applicable rights, lawful use, retention and deletion conditions.
3. Independent Auditor must review source/derivative observability and ensure digest/provenance evidence is not overclaimed.
4. Any formal schema, digest, custody or immutable-storage requirement requires separate authorization.

**Result:** SYS-002 synthetic fixture proposal prepared / no real source loaded / no formal test / no execution / no acceptance claimed.

**End of SYS-002 Source/Derivative Provenance Fixture Proposal 001.**
