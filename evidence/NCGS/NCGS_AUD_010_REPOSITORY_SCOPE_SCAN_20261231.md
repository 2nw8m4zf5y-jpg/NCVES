# NCGS AUD-010 — Repository and Contract-Artifact Scope Scan

**Date:** 2026-12-31  
**Purpose:** Evidence supporting ENG-NCGS-OD-005 inventory scope.  
**Status:** ENGINEERING PATH INVENTORY / PARTIAL / NOT A COMPLETENESS CLAIM.  
**Authority:** Owner decision ENG-NCGS-OD-005; no new lifecycle or revision-lineage decision is made here.

## Decision rule applied

OD-005 requires inventory of contract artifacts in Documents and authorized NAGAPLAS repositories, including approved, draft, proposed, superseded and withdrawn artifacts. Research reports, test reports and evidence artifacts are excluded as standalone contracts unless independently governed as normative contracts. Lifecycle, approval, implementation authorization, verification, integration, delivery and acceptance remain separate dimensions.

## Repository observations

| Repository / ref | Exact commit | Tree SHA | Observed result |
|---|---|---|---|
| `2nw8m4zf5y-jpg/Documents` / `main` | `a8ad28992b5b7cf0411b389bdfe85da43088ac9c` | `b9293cb6489a4b7bafa8bb78e09a2a992ac17257` | Five canonical contract files: ADR-006 Rev3.1 candidate; AI Copilot C++20 Interop Protocol v1.2.0; NAGAPLAS 120 Product Contract Rev0.1; NCGS Rev0.3.2; SEC-001 Rev0.5. |
| `2nw8m4zf5y-jpg/Documents` / `engineering/ncgs-level2-audit065-remediation-20261231` | `88eba2c20507b0c0317a01b9af7ffd87f4a62337` | `29529d49fbe2e99ea1d0c21c6fbd1abf30f7e756` | Six canonical contract files: the five above plus NCGS Rev0.4.0 ID-normalized draft. The five-entry index contains five distinct contract identities; the NCGS Rev0.4.0 candidate is the indexed NAGAPLAS-CGF-001 revision. |
| `2nw8m4zf5y-jpg/Bimob` / `main` | `57d2d3b1ec1db9c9aa23779dad9973a52c6110d4` | `bcff0e66a9fae75ab5b3596824d9bc05557ebd9c` | Seven repository blobs; no contract, specification, ADR, NCGS, NCVES or SEC-001 source paths found by bounded path inventory. |
| `2nw8m4zf5y-jpg/NAGAPLAS-EAX` / `main` | `65627f204275f984e2b133f7a7e912062b7a4a4c` | `100dafa41b73ccd35f80830548f80289c1abe5a8` | Forty repository blobs. Contains ADR-006 source PART files and a Rev2.1 source working copy; these are research/source material, not separate normative contracts. |
| `2nw8m4zf5y-jpg/NAGAPLAS-EAX` / `data/adr006-source` | `9605858e5eeaabcd611b8c28835841541011b283` | `927d40f189ac6ea82bbffcc0fb41af6da7c124c3` | ADR-006 source PART files and Rev2.1 working copy; no additional NAGAPLAS contract identity established. |
| `2nw8m4zf5y-jpg/NAGAPLAS-EAX` / `engineering/adr006-candidate-contract-20261212` | `406eab0a539e62128d0f31854099d25d360e3d78` | `5a216d3ee42f12ea23e100cf05fb5560e4ff5a10` | Contains ADR-006 engineering candidate revisions Rev2.1–Rev2.7. Rev2.7 blob `47213ea103094b4dd19ab3276dfdadd59e5ff6bb` explicitly states RECOVERY WORKING COPY / NON-NORMATIVE / NOT APPROVED. The current ADR-006 index entry preserves this as an open revision-lineage conflict; it is not silently declared superseded. |
| `2nw8m4zf5y-jpg/NAGAPLAS-EAX` / `engineering/adr006-certified-secondary-objectives-20261213` | `d55380d33480c0a91276535f7fe15f9494b44be8` | `41c18242ec70669b2ddc672e9ddf4e0a5c23f95c` | Same ADR-006 Rev2.1–Rev2.7 candidate lineage and engineering evidence; no additional contract identity. |
| `2nw8m4zf5y-jpg/NCVES` / `main` | `430b6a4ad20bb5e990ad6a60820d21c0f9e1f155` | `120eb16a73e5469870606740fa1f5447bed30383` | Contains the separate NCVES Universal System Contract and PH-00 research; not a NAGAPLAS product contract source. |
| `2nw8m4zf5y-jpg/NCVES` / `engineering/ncgs-rev040-audit064-evidence-20261227` | `1f32abac43d88fc85d742484bb62927d9ec0f271` | `dadad3b105a49e282b63d23217bab6f99e401751` | NCGS evidence, engineering reports, test files, intake mirrors and handoff material. No canonical NAGAPLAS contract source is stored here; this is an evidence-mirror repository/branch. |

## Reconciliation against the five-entry index

The five indexed identities remain:
- `NAGAPLAS-CGF-001` — NCGS Rev0.4.0 candidate; Rev0.3.2 is retained as the observed main baseline for the same identity.
- `ADR-006` — Rev3.1 candidate; Rev2.7 remains an explicit non-normative revision-lineage conflict.
- `NAGAPLAS-AI-INTEROP-001` — v1.2.0 proposed protocol.
- `NAGAPLAS-PRODUCT-120` — Rev0.1.0 proposed product contract.
- `NAGAPLAS-SEC-001` — Rev0.5 proposed revision snapshot; Rev0.4 remains retained and is not declared superseded.

No sixth NAGAPLAS contract identity was established by this bounded scan. This does **not** prove complete coverage: the authoritative list of all repositories authorized by the Owner for OD-005 has not been recovered, and not every branch in every repository has been exhaustively inspected. The index therefore remains `PARTIAL / ENGINEERING_DRAFT`; Test `NCGS-ENG-TST-014` remains `NOT_ESTABLISHED`.

## Boundaries

- No canonical contract, lifecycle state, approval status or revision relationship was changed.
- No research report or test artifact was promoted to a standalone contract.
- No historical candidate was silently marked superseded or withdrawn.
- No ID was allocated, renumbered or reused.
- No protected branch, PR, Auditor-owned register or Owner-controlled setting was modified.
