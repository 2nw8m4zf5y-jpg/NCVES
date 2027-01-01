# NCGS Contract Inventory Candidate Scan — Addendum 002

Date: 2027-01-01
Status: READ-ONLY CANDIDATE RECHECK COMPLETE FOR SELECTED Bimob BRANCHES / OWNER SCOPE AND CLASSIFICATION STILL PENDING
Authority: Evidence and candidate inventory only. No contract ID, lifecycle, normative relation or approval is assigned.

## 1. Scope and repository authorization boundary

OD-005 approves inventory of contract artifacts in Documents and authorized NAGAPLAS repositories, but the approved decision register does not enumerate the authorized repository names. OD-007 recommends Documents + Bimob and explicitly requires Owner confirmation. GitHub account visibility or repository write permission is not itself Owner authorization.

The Bimob scan below is read-only candidate discovery and evidence preparation. No Bimob artifact is added to the NCGS index and no NCGS ID is assigned.

## 2. Bimob branch observations

Repository: 2nw8m4zf5y-jpg/Bimob.
- main HEAD 57d2d3b1ec1db9c9aa23779dad9973a52c6110d4: targeted recursive path scan for contract/ADR/workspace/grid names returned zero matching file paths.
- feature/nagaplas-foundation-001 HEAD e11e41764d507f5f3593c89d817f6aa965ca0ed0: candidate files listed below.
- architecture/kernel-extension-contracts-current HEAD 86283fca254360ba030c570487b769d5a770a91f: repeats workspace docs and ADR-007.
- feature/kernel-extension-contracts-v1 HEAD 2e7971f1b6e04d7b4005f96916104f1f47b81b7e: repeats ADR-007.
- feature/kernel-extension-registry-v1-current HEAD a2c2849286edbbe48ecaaad2c6b59fbc40132dc5: no new standalone contract document in the targeted path scan.
- audit/adr006-gigachat-full-contract-20261211 HEAD 262518a91b583d3f22170185e9ba2ea012f172c4: repeats the candidate artifacts and contains a non-normative ADR-006 Rev2.1 recovery working copy plus D1 reconstruction/recovery sources.

The same files recur across branches with identical Git blob SHAs. Repeated branch occurrences are not separate contract identities.

## 3. Eight unique Bimob candidate artifacts

| Artifact | Exact Git blob | Observed state | Evidence-based treatment |
|---|---|---|---|
| ai-copilot-contract-v1.1.json | 0ed919e2ab86cb318e8454555397550b55d6d0e7 | version 1.1.0; same title/identity as v1.2 | Historical revision candidate; inclusion/lifecycle needs Owner decision |
| ai-copilot-contract-v1.2.json | 2c8390e7a37d542ef0f6d0a0ecee1da0d6e537a4 | version 1.2.0; non-byte-identical same-version variant | Do not treat as canonical source |
| docs/NAGAPLAS_WORKSPACE_DESIGN.md | 4ae34c259198a1190ebd60288030d6e914eb4bcb | states approved design baseline; implementation not accepted | Contract candidate; approval provenance and classification need Owner confirmation |
| docs/NAGAPLAS_WORKSPACE_GRID_CONTRACT.md | 7e9361becdb11509d8ab8267a8f75ba84f9f9646 | defines 104×48 grid regions and Q0001–Q0054 | Contract candidate; relation to coordinate contract needs Owner confirmation |
| docs/NAGAPLAS_GRID_104X48.md | 73ed16a50482857df84157399f27339f3662cda1 | says approved 104×48 grid; row-major coordinate mapping | Supporting artifact or separate contract; Owner classification required |
| docs/engineering/wall-length-room-boundary-contract-proposal.md | b9aa61060701e128bb7d2bf20f214161b1171e5b | PROPOSAL ONLY / NOT NORMATIVE / OWNER DECISION REQUIRED | Proposal candidate; no implementation authority |
| docs/engineering/wall-x-junction-contract-proposal.md | bc6ef1b2682138be19384d59a175ba13f5218678 | PROPOSAL ONLY / NOT NORMATIVE / implementation requires Owner approval | Proposal candidate; no implementation authority |
| docs/adr/007-extension-provider-contracts.md | 4139d8d815346966325fe25576dd00482e7b5b11 | ADR-007; status Proposed | Proposed architecture contract candidate; no ID or approval assigned |

## 4. AI Copilot v1.2 source-variant verification

The Bimob v1.2.0 JSON (blob 2c8390e7a37d542ef0f6d0a0ecee1da0d6e537a4) was compared structurally with the restored original Library JSON in Documents (blob f741574358a746b576890db1592775abeaee55e1). Both declare version 1.2.0 and the same title. Exactly one value differs:
- performance_budgets_v1_2.status
- original Library source: "ЦЕЛЕВЫЕ ПОКАЗАТЕЛИ_НЕ ИЗМЕРЕННЫЕ ГАРАНТИИ"
- Bimob variant: "TARGETS_NOT_MEASURED_GUARANTEES"

Therefore the Bimob JSON is a non-byte-identical same-version variant, not the canonical source. The original Library JSON remains the exact source restored into Documents. No source identity or lifecycle change is authorized by this scan.

## 5. Exclusions and non-claims

- D1_CONTRACT_v10.7_RECONSTRUCTED.md explicitly says incomplete reconstruction, not original, non-normative and not for implementation; exclude as standalone contract.
- D1 v10.3/v10.4/v10.7 recovery-source files are historical recovery evidence, not original complete contracts.
- ADR-006 Rev2.1 working copies in NAGAPLAS-EAX and ChatGPT-Collaboration-Archive are explicitly non-normative recovery copies, not the historical original.
- NAGAPLAS_Features_F001_F120.csv is a feature registry/supporting data, not automatically a standalone contract.
- Tests, implementation sources, reports and audit records are not standalone contracts under OD-005 unless independently governed as normative.
- No new NCGS IDs, family/level/lifecycle classifications, approval statuses or typed edges are assigned.
- This scan does not prove that Bimob is Owner-authorized for NCGS index scope.
- Current five-entry NCGS index remains PARTIAL. OD-007 remains PROPOSED / NOT APPROVED.

## 6. Required Owner action

Owner must explicitly confirm whether Bimob is an authorized NCGS contract repository and approve or reject the proposed revision/source-artifact model and each candidate's identity/classification. Until then, preserve these eight artifacts as PENDING_OWNER_SCOPE / PENDING_CLASSIFICATION and do not mutate the index.
