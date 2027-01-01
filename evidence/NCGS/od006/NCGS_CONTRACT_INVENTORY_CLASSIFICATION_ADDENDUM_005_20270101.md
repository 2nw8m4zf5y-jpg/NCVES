# NCGS Contract Inventory — Classification Addendum 005

Date: 2027-01-01
Status: FIRST-PASS CLASSIFICATION OF 13/14 HISTORICAL FEATURE-BRANCH CANDIDATES / ONE CANDIDATE NOT PRESENT ON CURRENT FEATURE HEAD / NOT APPROVED
Authority: OD-005 and Owner scope decision OD-008. This is an Engineering inventory assessment, not an Owner classification approval or Auditor verdict.

## 1. Baseline

Repository: 2nw8m4zf5y-jpg/Bimob (NAGAPLAS under legacy repository name)
Current inspected feature branch: feature/nagaplas-foundation-001
Current HEAD: 79249b74a83459ae35926950add68d556e502dc8
Prior feature-branch HEAD for the 14-item list in Addendum 003: 63770ef0903c0820ea6853951209f8eb39a6bbd2

The source files below were inspected on the current feature HEAD where present. ADR-007 was observed in other branch trees, but was not found on the current feature HEAD; its content was not re-read in this pass. All classifications below are provisional source-role observations only.

## 2. Individual candidate assessment

| # | Artifact and blob | Direct observation | Provisional source role | Remaining uncertainty / treatment |
|---:|---|---|---|---|
| 1 | ai-copilot-contract-v1.1.json — 0ed919e2ab86cb318e8454555397550b55d6d0e7 | JSON Schema 2020-12; title “NAGAPLAS AI Copilot & C++20 Core Interop Protocol”; version 1.1.0; defines units, tolerances, concurrency and protocol structures. | Candidate interface protocol contract. | Approval, canonical source, implementation coverage and relationship to v1.2 unresolved. Do not mark accepted. |
| 2 | ai-copilot-contract-v1.2.json — 2c8390e7a37d542ef0f6d0a0ecee1da0d6e537a4 | Same protocol title; version 1.2.0; adds tolerance policy, integrity, idempotency, audit and performance/versioning sections; explicitly calls suggested defaults “not certified” and describes compatibility/migration. | Candidate successor/revision of interface protocol. | Canonical lineage and authority unresolved; same-version variants/source discrepancy must be checked. Not an approved replacement by inference. |
| 3 | docs/NAGAPLAS_WORKSPACE_DESIGN.md — 4ae34c259198a1190ebd60288030d6e914eb4bcb | Heading “Design Contract (W0)”; status says “Approved design baseline; implementation not yet accepted”. | Design contract / approved design baseline candidate. | Approval source and exact approving authority not independently located in this pass; implementation acceptance explicitly not claimed. |
| 4 | docs/NAGAPLAS_WORKSPACE_GRID_CONTRACT.md — 7e9361becdb11509d8ab8267a8f75ba84f9f9646 | Named “Workspace Grid Contract (104 × 48)”; defines coordinates, cell IDs, regions and overlap rule. | Candidate UI layout contract or supporting design specification. | No explicit status/approval block in inspected content; canonical relation to item 5 unresolved. |
| 5 | docs/NAGAPLAS_GRID_104X48.md — 73ed16a50482857df84157399f27339f3662cda1 | Heading “UI coordinate contract”; states approved 104×48 grid and 4,992 cells; describes implementation mapping; notes workspace integration/action wiring incomplete. | Supporting grid contract/specification candidate. | Approval provenance and relation to item 4 unresolved; do not merge identities based on similar scope. |
| 6 | docs/engineering/wall-length-room-boundary-contract-proposal.md — b9aa61060701e128bb7d2bf20f214161b1171e5b | Explicit status “PROPOSAL ONLY / NOT NORMATIVE / OWNER DECISION REQUIRED”; lists unresolved Owner decisions. | Non-normative Engineering proposal. | Exclude as standalone normative contract under OD-005 unless later independently governed/approved; preserve as proposal/evidence. |
| 7 | docs/engineering/wall-x-junction-contract-proposal.md — bc6ef1b2682138be19384d59a175ba13f5218678 | Explicit status “PROPOSAL ONLY / NOT NORMATIVE / IMPLEMENTATION NOT AUTHORIZED UNTIL OWNER APPROVAL”; lists Owner decisions. | Non-normative Engineering proposal. | Exclude as standalone normative contract under OD-005 unless later independently governed/approved; preserve as proposal/evidence. |
| 8 | docs/adr/007-extension-provider-contracts.md — 4139d8d815346966325fe25576dd00482e7b5b11 | Observed in architecture branch trees and recorded by Addendum 003 as a proposed ADR with no approval/ID. Not present at current feature HEAD during this pass. | Proposed ADR / architecture decision candidate. | Current content and approval provenance not re-read; remains UNKNOWN / pending. |
| 9 | docs/adr/001-commandbus-snapshot-transaction.md — 5cf120f81367d8ddc6171df6a2b72dff19cbe4ee | Status “Accepted for Kotlin prototype; subject to parity review during C++20 port”. | ADR / prototype architecture decision. | Acceptance is expressly bounded to Kotlin prototype; production/native parity not established. |
| 10 | docs/adr/001-persistence-format.md — 79316b0e10c38fa1ba7cfdd4442534098ccd5a31 | Status “Approved for implementation”; specifies versioned ZIP container, manifest, canonical JSON, integrity and atomic save. | ADR / persistence decision record. | Approval provenance and current implementation conformance need separate verification. Distinct from item 9 despite duplicate ADR number. |
| 11 | docs/adr/002-dependency-engine.md — 97fd1ad399cc2156ab5c39b6da75703b1bde9567 | Status “Proposed / accepted for design phase; implementation not started”; decision scope excludes implementation authorization at ADR step. | ADR / design-phase architecture decision. | Design acceptance and implementation authorization are separate; no implementation approval inferred. |
| 12 | docs/adr/003-model-session-ui-ownership.md — 7d67381eeda0ec09c48b4b9970223d61c06b8d08 | Status says implemented and Stage F code CI green, but full-branch acceptance blocked by unrelated Stage G2 compile failure. | ADR / implemented architecture decision with bounded acceptance. | Full branch-wide acceptance remains blocked; historical CI statements require exact-run/source verification before use as current proof. |
| 13 | docs/adr/004-native-core-port.md — 59ef70f533758afab88dd4c772c5c623fe03743c | Status “Accepted for Stage G1 implementation”; defines staged C++20 port and G1 gates. | ADR / stage-scoped architecture decision. | Acceptance applies to Stage G1 scope only; later stages and product integration are not implied. |
| 14 | docs/adr/005-native-transaction-engine.md — 94d617ad9efeb41c38c78966eafb64e8a63915a9 | Status “Initial implementation, pending remote CI and Kotlin golden parity acceptance”; known gaps listed. | ADR / initial native transaction implementation decision record. | Not accepted as full parity; pending CI and parity gates remain. |

## 3. Classification outcome

- 2 candidate interface protocol revisions: v1.1 and v1.2; canonical lineage/approval unresolved.
- 1 workspace design contract candidate with an asserted approved design baseline, but approval provenance not independently located.
- 2 grid/layout artifacts with overlapping subject matter; identity and canonical relationship unresolved.
- 2 explicit non-normative engineering proposals; not standalone normative contracts on current evidence.
- 7 ADR artifacts: six content-inspected on current feature HEAD (001 command bus, 001 persistence, 002, 003, 004, 005) and one (007) observed in other branch trees but not content-inspected in this pass. ADR-001 duplicate numbering is a source identity collision requiring stable source identity, not an assumption that one supersedes the other.

These are not 14 accepted standalone NCGS contracts. The current evidence supports multiple distinct source roles and approval states. No candidate is promoted into the canonical five-entry index in this addendum.

## 4. OD-005 and authority controls

OD-005 requires inventory of contract artifacts across Documents and authorized NAGAPLAS repositories, including approved, draft, proposed, superseded and withdrawn contract artifacts, while excluding research/test/evidence artifacts as standalone contracts unless independently governed as normative. It also requires lifecycle, approval, implementation authorization, verification, integration, delivery and acceptance to remain separate dimensions.

This addendum does not determine final lifecycle/classification for any ambiguous item. It does not resolve source lineage, approve new contracts, assign NCGS IDs, authorize product implementation, or approve OD-007. Any future canonical-index proposal must cite primary approval evidence and exact source blobs.

## 5. Next actions

1. Re-read ADR-007 from the exact branch/head where it exists and locate its approval history.
2. Resolve AI Copilot v1.1/v1.2 canonical lineage and the one-field source variant already recorded in Addendum 002.
3. Compare workspace design/grid artifacts against Documents canonical sources and approval records.
4. Verify the approval/acceptance provenance for each ADR independently, including duplicate ADR-001 numbering.
5. Build branch/path/blob occurrence matrix and determine which exact blobs exist on current main vs feature/historical branches.
6. Only then prepare a per-artifact OD-005 classification proposal. No ID or index entry until the evidence/authority basis is complete.

## 6. Non-claims

No individual candidate is Owner-approved as a new NCGS index entry. No ID was assigned. No canonical index change was made. OD-007 remains NOT APPROVED. NCGS Level 2 remains IN PROGRESS / NOT ACCEPTED / NOT VALIDATED.
