# NCGS-F-047 — IP-UNRESOLVED quarantine and release-control reconciliation

**Date:** 2026-12-28  
**Finding:** NCGS-F-047  
**Primary requirement:** NCGS-000365; related NCGS-000366, NCGS-000380, NCGS-000388, NCGS-000515 and NCGS-000627  
**Disposition:** RESEARCH COMPLETE / POLICY AND ENFORCEMENT GAP VERIFIED / OWNER DECISION REQUIRED / OPEN  
**Authority:** Non-normative Engineering investigation only. No policy, normative contract, schema, validator or release gate changed.

## 1. Exact baseline

- Repository: 2nw8m4zf5y-jpg/Documents
- Branch: engineering/ncgs-rev040-audit064-remediation-20261227
- Baseline commit: 83f9310129df0e9fd6b3a1f374ced954164adac8
- Candidate contract blob: 5a3544cf3f10610918408ff9a04a1eabfc525657
- Contract-record schema blob: 23e5524c6d404fb85b15449396692b3c5e4d9a61
- Evidence-bundle schema blob: 3d595e6eed62440ac5c5eb88b24098c92e4892d1
- Transition-event schema blob: ae6ba9f6c293ea55ac91922fb8952a816daffd61

## 2. Direct observations

1. NCGS-000365 (§16, line 633) requires unknown code, specification, dataset or document provenance to be marked IP-UNRESOLVED and quarantined from protected release paths until resolved under the applicable policy.
2. NCGS-000366 (line 636) prohibits copying protected implementations, removing notices, bypassing licenses or disguising provenance; lawfully licensed dependencies remain possible subject to documented license and notice compliance.
3. NCGS-000380 (line 664) states that no waiver may authorize infringement, concealment of provenance or violation of applicable law.
4. NCGS-000388 (line 678) assigns the Security/IP reviewer a review role, but does not identify a final rights-resolution authority or release approver.
5. NCGS-000515 (line 917) defines detailed AI-generation provenance fields, but those fields do not establish copyright ownership, license compatibility, permission to use source material or a chain-of-title.
6. NCGS-000627 (line 1172) requires provenance validation during package validation, but the inspected schemas do not encode an IP-UNRESOLVED quarantine disposition or a protected-release authorization.
7. Contract-record schema (blob 23e552...) has identity, lifecycle and source fields but no IP disposition/quarantine fields.
8. Evidence-bundle schema (blob 3d595e...) binds source repository, branch, path, commit/blob and artifact SHA-256, but contains no rights basis, license evidence, notice obligations, quarantine state or release authorization.
9. Transition-event schema (blob ae6ba9...) records actor, decision/evidence refs and state transitions, but does not define an IP-specific quarantine/release event or a policy binding.
10. No exact applicable IP policy ID/revision, final decision authority, acceptable evidence standard or protected-path enforcement mechanism is identified by the inspected §16 text and schemas.

## 3. Finding classification

- CONFIRMED: the normative obligation to quarantine IP-UNRESOLVED material exists.
- CONFIRMED: the inspected schemas can preserve source identity and evidence references, but do not model IP rights disposition or quarantine release control.
- CONFIRMED: AI provenance is not equivalent to rights clearance.
- UNKNOWN: which Owner-approved policy governs resolution, who can make the final rights determination, and which evidence is sufficient for each source category.
- UNKNOWN: exact protected release paths and the technical enforcement point(s) that must reject unresolved material.
- NOT PROVEN: that every existing release workflow currently bypasses quarantine. This report identifies missing contract/schema binding, not a demonstrated production bypass.

## 4. Owner decision ODR-038

Owner must approve or identify:
1. the canonical IP policy ID, revision, repository and exact approval record;
2. the accountable resolver and distinct release approver, including delegation limits;
3. the evidence categories required for code, specifications, datasets, documents, fonts/media and AI-assisted derivatives;
4. the exact entity scope of IP-UNRESOLVED and the protected release paths;
5. the fail-closed enforcement points (ingestion, dependency/package validation, CI, artifact promotion and release);
6. immutable quarantine, review, resolution and release events, including revocation/re-quarantine behavior;
7. the prospective/retroactive treatment of existing repository content.

**Engineering recommendation:** use a typed IP disposition record bound to exact source/artifact identities and an approved policy revision. Keep source provenance, rights determination, and release authorization as separate assertions. Require an explicit authorized resolution event and separate release approval before protected-path promotion. Do not treat a model/provider provenance record or a Git hash as proof of license or ownership.

This is a recommendation, not an approved policy or legal determination.

## 5. Proposed acceptance tests after approval

1. Any source/artifact with unknown provenance is assigned IP-UNRESOLVED and cannot pass protected-path gates.
2. A source identity record without rights evidence cannot be treated as cleared.
3. AI provenance metadata alone cannot satisfy rights clearance.
4. Resolution requires the approved policy revision, accountable reviewer, evidence references, scope and immutable event.
5. Release requires a separate authorized approval bound to the exact artifact hash and target path.
6. Missing policy, resolver, evidence, approval, or stale artifact hash fails closed.
7. Revocation or newly discovered rights conflict triggers re-quarantine and blocks subsequent protected releases.
8. Lawfully licensed dependencies pass only when required license and notice evidence is complete and compatible with the Owner-approved policy.

These are proposed tests only. No executable implementation is authorized until ODR-038 is decided.

## 6. Status and exclusions

- Contract change: NOT MADE.
- IP policy: NOT CREATED OR ASSUMED.
- Schema change: NOT MADE.
- Release gate: NOT IMPLEMENTED OR CLAIMED.
- Tests: NOT EXECUTED.
- CI: NOT RUN for this package.
- Independent Auditor retest: PENDING Owner decision and any authorized implementation.
- Owner acceptance: NOT RECORDED.

**Finding verdict:** RESEARCH COMPLETE / OWNER DECISION REQUIRED / OPEN / NOT ACCEPTED.
