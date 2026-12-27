# NCGS Rev0.4.0 Engineering Baseline — 2026-12-27

**Package:** NCGS-ENG-PKG-000  
**Mode:** Owner-authorized product execution / defect remediation  
**Authority:** The Owner's engineering-remediation instruction in the 2026-12-27 conversation, constrained by the owner-authorized NCGS Researcher Mandate and all explicit protected-file/approval boundaries.  
**Research mandate:** `Documents` branch `governance/ncgs-researcher-mandate-20261224`, file `мандаты/NCGS RESEARCHER MANDATE.md`, blob `3803fe53eabebb694f03d0cde048024b85d3ca5f`; status in source: OWNER-AUTHORIZED RESEARCH MANDATE.  
**Roadmap:** `мандаты/NCGS COMPLETION ROADMAP.md`, blob `dd7f77fcf7b825e5f90aadc81cce4f080a57c531`; operational tracker only. Stage 1 research COMPLETE; Stage 2 engineering remediation NEXT; no acceptance implied.

## 1. Verified source baseline

- Repository: `2nw8m4zf5y-jpg/Documents`
- Candidate branch: `research/ncgs-id-normalization-rev040-20261224`
- Candidate commit: `90f59b5c32bd91c0be9d9affc705083af056160e`
- Candidate tree: `2da40b162456e81f3e7d347d2a0d88c44abb917a`
- Contract path: `contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md`
- Contract blob: `5a3544cf3f10610918408ff9a04e1aabfc525657`
- Registry path: `contracts/NCGS/registry/NCGS_ID_Registry_Rev0.4.0.json`
- Registry blob: `5e25f7b774d7ae68e5522a0fa1c7cbaa2a6d6c1b`
- Registry schema blob: `76f4c5f2b7dfb00890c42808f730d2f520fbce2f`
- Contract-index-entry schema blob: `9fc40171387162f20a94cbc92e6f22dba6a8ed83`
- Candidate tree: 115 entries; recursive tree complete (`truncated=false`).

## 2. Research and audit baselines

- Research branch: `research/ncgs-full-registry-20261224`
- Research HEAD: `a2979e680f33143388e6eadbd803174e398be950`
- Research 757-ID register CORR-029 blob: `6625ac846a750ae6dd4a2e11ed31e84e1743ca17`
- Research findings register blob: `5289dd9c22fd03ead5d1b20511e5665ff5b5eb9e`
- Research handoff report blob: `6e6a5ad2ba65012d50d760701496e084cdcdbefd`
- Research handoff manifest blob: `9f4c7506442c499f381816745ca6d34669a11735`
- Auditor branch: `audit/ncgs-rev040-batch004-auditor-20261224`
- Auditor HEAD: `4af95d5b5f6080242446bf2d248aef5a75867ecf`
- AUDIT-064 report blob: `5962a6f619e4f48c1337decc06c01e0721dee628`
- AUDIT-064 Auditor findings CSV blob: `b6d7704a1d55930b9fb708d06cb2dbdb8f9deb21`
- Auditor LATEST blob: `678954d222365909d6c7afa2f759b8fc0d52e829`
- PR #18: OPEN / DRAFT / NOT MERGED; head SHA `90f59b5c32bd91c0be9d9affc705083af056160e`; base `main`.

### AUDIT-064 disposition

Auditor: 368 PASS / 297 PASS WITH LIMITATIONS / 24 FAIL / 68 UNDERSPECIFIED / 0 BLOCKED.  
Researcher: 328 PASS / 401 PASS WITH LIMITATIONS / 17 FAIL / 11 UNDERSPECIFIED / 0 BLOCKED.  
Current verdict differences: 118 (not 171).  
Preview mismatches: 275 (Researcher 386 claim rejected; overstatement 111).  
Researcher manifest: 166 entries, 5 stale blob SHAs.  
Unresolved finding references: 9 distinct values / 19 occurrences across 17 ID rows.  
Researcher findings: 41 OPEN / 2 BLOCKED.  
Auditor findings: 5 OPEN.

## 3. Independent engineering observations at intake

The engineer independently reconstructed previews from the pinned contract and registry using a kind-aware observed-source parser:
- 757/757 registry entries processed.
- 757/757 identity markers found exactly once.
- 0 marker-count/source-line parser errors.
- 275 literal preview mismatches, all LIST_ITEM.
- Exact mismatch ID set equals the AUDIT-064 275-row CSV.
- Every mismatch is one trailing U+0020 after removal of an inline HTML identity comment.
- No trim/whitespace normalization is permitted by excerpt_policy v1.0.0.
- This is an engineering reproduction of the observed source/registry behavior; it does not resolve the normative marker grammar for CODE_BLOCK or CODE_TREE_NODE.

## 4. Working branches created

Documents engineering branch:
- `engineering/ncgs-rev040-audit064-remediation-20261227`
- Initial HEAD: `90f59b5c32bd91c0be9d9affc705083af056160e`
- Branch created from the exact audited candidate SHA.

NCVES evidence branch:
- `engineering/ncgs-rev040-audit064-evidence-20261227`
- Initial HEAD: `6e09ce3561e8cd12d7c221c7cd948921cf4f8d5b`
- Branch created from NCVES `main` HEAD; no write to `main`.

## 5. Authority and protected boundaries

- NCGS Rev0.4.0 remains DRAFT / NOT OWNER-APPROVED / NOT VALIDATED / NOT ACCEPTED.
- Engineering may implement only within the Owner's explicit remediation authorization and existing unambiguous requirements.
- No normative text changes without the required separate Owner decision.
- No changes to Documents `main`, NCGS Rev0.3.2, Frozen Master Test Register F001–F120, Researcher branch, Auditor branch, or Auditor-owned reports.
- No merge, release, approval, lifecycle activation, or Owner acceptance.
- Researcher and Auditor retain their separate roles; Engineering cannot close Auditor-owned findings.

## 6. Initial work-package disposition

- NCGS-ENG-PKG-000: baseline and finding matrix — implementation of tracking artifacts only.
- NCGS-ENG-PKG-001: F-005 mechanical preview correction and reproducible validator — candidate for first implementation after matrix read-back.
- Owner-blocked normative areas remain open; independent work may continue.

**All statuses above describe inspected repository state at intake, not approval of NCGS Rev0.4.0.**
