# ENG-NCGS-WP-009 — Source Approval, Canonical Identity and Lifecycle Investigation 001

Date: 2027-01-02  
Status: 18/18 CANDIDATE SOURCES INSPECTED / APPROVAL NOT ESTABLISHED / NO PROMOTION  
Scope: NCGS-CAND-001 through NCGS-CAND-018 from the 40-branch Bimob/NAGAPLAS inventory.  
Documents baseline: `858597638d929c614560285ee226ea76451b03da`  
Bimob source branch heads and exact source blobs are recorded in the existing candidate classification register (blob `72d69f7631c3fe2e7a7a25847ada639690a03e23`).

## 1. Decision and verdict

**Primary verdict: INSUFFICIENT EVIDENCE** to establish source-owner legal identity, exact approval events, canonical revision authority, or Contract ID bindings for any of the 18 candidates.

**Engineering disposition:** retain all NCGS-CAND-001..018 as traceability-only candidate IDs; keep all 18 `NOT_PROMOTED`; do not assign Contract IDs; keep the normative Contract Index `PARTIAL`. This preserves ENG-NCGS-OD-014 and does not create a new approval.

This conclusion does not assert that approval never occurred outside the inspected GitHub evidence. It means no exact, verifiable approval record bound to the exact candidate blob/spec_hash was found in the inspected sources.

## 2. Evidence scope and method

Inspected all 18 exact source files at their recorded candidate branch refs, their latest observed path-touching commit metadata, the associated PR metadata and review channels, the candidate classification register, relevant Documents canonical sources, and the prior 40-branch tree/workbook scan.

PR evidence:
- PR #1: OPEN / DRAFT / UNMERGED; zero submitted reviews; zero inline review threads. One issue comment is self-authored by account `2nw8m4zf5y-jpg` and explicitly describes architecture as a plan/contract for further implementation, not a claim that every subsystem is ready.
- PR #6: OPEN / DRAFT / UNMERGED; zero submitted reviews; zero inline review threads; no PR comments returned.
- PR #20: OPEN / DRAFT / UNMERGED; zero submitted reviews; zero inline review threads. One self-authored issue comment states the PR remains Draft/no merge and the D1 Implementation Gate is BLOCKED / NOT AUTHORIZED.
- No formal approval/review event is present in those PR review channels. Issue comments authored by the PR author are not independent review approvals.

Commit provenance:
- The latest observed path-touching commit for each of the 18 source files is listed below.
- All 18 inspected commit objects report GitHub `verification.verified=false` (unsigned/unverified). This is not evidence that the commits are malicious or that no off-platform approval exists; it means no verified commit signature is available as approval evidence.
- Author metadata resolves to the repository account `2nw8m4zf5y-jpg` (display names include `2nw8m4zf5y-jpg` and `Nagaplezhev`; email metadata uses the account's private relay address). This is account-level provenance only. Natural-person identity, legal capacity and exact approval intent remain UNKNOWN.

## 3. Candidate-by-candidate findings

| Candidate | Exact source path | Source blob | Latest path-touching commit | PR | Source-declared status (not approval) | Canonical identity / Contract ID result |
|---|---|---|---|---|---|---|
| NCGS-CAND-001 | `ai-copilot-contract-v1.1.json` | `0ed919e2ab86cb318e8454555397550b55d6d0e7` | `0cb355418c80ad264fc00601d8cbe9c7cf9a90be` | PR #1 | No explicit lifecycle/approval field; v1.1.0. | Possible predecessor of NAGAPLAS-AI-INTEROP-001; lineage UNKNOWN. |
| NCGS-CAND-002 | `ai-copilot-contract-v1.2.json` | `2c8390e7a37d542ef0f6d0a0ecee1da0d6e537a4` | `94eca549798ff3f55ae613d71deea5b95c60bda5` | PR #1 | No formal lifecycle/approval event in the JSON; v1.2.0. | Possible NAGAPLAS-AI-INTEROP-001 v1.2.0; exact Bimob source differs from Documents canonical JSON by one status field. |
| NCGS-CAND-003 | `docs/adr/001-commandbus-snapshot-transaction.md` | `5cf120f81367d8ddc6171df6a2b72dff19cbe4ee` | `2fd1eed9d781fa5f9ec7550b034830dc69220f8b` | PR #1 | Self-declared: Accepted for Kotlin prototype; subject to parity review. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-004 | `docs/adr/001-persistence-format.md` | `79316b0e10c38fa1ba7cfdd4442534098ccd5a31` | `581a8908ec53be789e99fb924cff720249ac43fc` | PR #1 | Self-declared: Approved for implementation. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-005 | `docs/adr/002-dependency-engine.md` | `97fd1ad399cc2156ab5c39b6da75703b1bde9567` | `1939c193929536dad83f118696f357becc2d23b5` | PR #1 | Self-declared: Proposed / accepted for design phase; implementation not started. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-006 | `docs/adr/003-model-session-ui-ownership.md` | `7d67381eeda0ec09c48b4b9970223d61c06b8d08` | `82f7346fc5299b9f9c43b784a107ff04d0595261` | PR #1 | Self-declared: Implemented; Stage F code CI green; full-branch acceptance blocked by Stage G2 compile failure. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-007 | `docs/adr/004-native-core-port.md` | `59ef70f533758afab88dd4c772c5c623fe03743c` | `d8cfbc9819b0a1ebb882a56f72846500d32a29d2` | PR #1 | Self-declared: Accepted for Stage G1 implementation. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-008 | `docs/adr/005-native-transaction-engine.md` | `94d617ad9efeb41c38c78966eafb64e8a63915a9` | `5a25b11276bc5eb6f89443d49132aabcf47fffad` | PR #1 | Self-declared: Initial implementation; pending remote CI and Kotlin golden parity acceptance. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-009 | `docs/adr/006-extension-manifest-registry.md` | `f062fe49dffee3bcbd20ab149723871bb60cebf9` | `87e4853df2d67423123887e1beefe4727763571f` | PR #6 | Self-declared: Accepted for the first registry slice. | Distinct from Documents ADR-006 Rev3.1 candidate; no safe alias or Contract ID binding. |
| NCGS-CAND-010 | `docs/adr/007-extension-provider-contracts.md` | `4139d8d815346966325fe25576dd00482e7b5b11` | `cd2528c12637733892345819608aed1a36e2a993` | PR #6 | Self-declared: Proposed; implementation limited to portable provider contracts and immutable admission registry. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-011 | `docs/architecture/BIMOB_KERNEL_BLUEPRINT_V1.md` | `fe0b4cb0da3ceba7fc5e320ad6387bee7a826001` | `26f9acf5b5121ea7127f557defc19fc6875b0fc5` | PR #1 | Self-declared: Engineering contract / evolving design. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-012 | `docs/architecture/KERNEL_EXTENSIBILITY.md` | `542bb3ff6da74a39b626c046e7aa286727a38ac1` | `b371b0dc1c9b1e81d031c7a8a8cefcffcf569706` | PR #1 | Self-declared: Architecture contract, version 1.0. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-013 | `docs/architecture/MODEL_CORE_V1.md` | `068aa6b7113eb50358b2ac7b024f89f944905f3d` | `1d8828df688cc1f053026e741d39b2acb4785c53` | PR #1 | Self-declared: Implementation baseline, version 1.0. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-014 | `docs/engineering/NAS-project-format.md` | `4881e5d77f34a52d5021272c8d28ac28d9cc06c0` | `7c1056297ae63fc4e6a61128cb25aad853bf453c` | PR #20 | Self-declared: Implementation contract for owner-directed NAS extension change. | No exact NCGS Contract ID binding established; PR #20 remains Draft and D1 Implementation Gate blocked. |
| NCGS-CAND-015 | `docs/NAGAPLAS_GRID_104X48.md` | `73ed16a50482857df84157399f27339f3662cda1` | `b0416e7abfcb3ff4bd3060f31d8a4f6cdd0a1a65` | PR #1 | Self-declared: Approved grid, 104 columns x 48 rows. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-016 | `docs/NAGAPLAS_WORKSPACE_DESIGN.md` | `4ae34c259198a1190ebd60288030d6e914eb4bcb` | `809d6121da0de98aece8753e1376beaf4a3ad323` | PR #1 | Self-declared: Approved design baseline; implementation not yet accepted. | No exact NCGS Contract ID binding established. |
| NCGS-CAND-017 | `docs/NAGAPLAS_WORKSPACE_GRID_CONTRACT.md` | `7e9361becdb11509d8ab8267a8f75ba84f9f9646` | `4fcfaf5cc740bbb01b8eae29a9949f3089570146` | PR #1 | No explicit lifecycle/approval field identified. | No exact NCGS Contract ID binding established; referenced canonical workbook is absent from all 40 captured branch trees. |
| NCGS-CAND-018 | `docs/native-render-geometry-v1.md` | `fc6b07f58e7e7718cd04570681acd8188ad00b0b` | `9f16b3994830f5c2ea004242e7556250902082be` | PR #1 | No explicit lifecycle/approval field identified. | No exact NCGS Contract ID binding established. |

## 4. Cross-candidate identity conclusions

1. **AI Copilot v1.1/v1.2 (CAND-001/002):** CAND-001 may be a predecessor of `NAGAPLAS-AI-INTEROP-001`, but no exact lineage/approval event was found. CAND-002 declares v1.2.0 and is a possible instance of `NAGAPLAS-AI-INTEROP-001`; however, its Bimob blob `2c8390e7a37d542ef0f6d0a0ecee1da0d6e537a4` differs from the Documents engineering source blob `f741574358a746b576890db1592775abeaee55e1` in exactly one field, `performance_budgets_v1_2.status`. The Documents source remains the canonical byte source for the existing index entry; the Bimob variant is not substituted.
2. **ADR numbering collision (CAND-009):** Bimob `docs/adr/006-extension-manifest-registry.md` is not the same artifact as Documents `contracts/canonical/ADR-006_Rev3.1_Candidate.md`. Matching “ADR-006” labels do not establish identity or revision lineage. Do not bind CAND-009 to Contract ID `ADR-006`.
3. **Architecture and product-support artifacts (CAND-003..018):** source file labels such as ADR, architecture contract, implementation baseline, grid specification, workspace design, project format or render protocol do not themselves establish a standalone NCGS contract. Parent/child relationship, authoritative owner, canonical revision, approval event and exact Contract ID remain UNKNOWN unless independently evidenced.
4. **Workspace Grid (CAND-017):** the candidate Markdown references `Эталончик список меню.xlsx`; the workbook was not found in any of the 40 captured, non-truncated Bimob branch trees. Do not reconstruct its canonical data from the Markdown copy.

## 5. Authority and risk assessment

- OD-013 authorizes Engineering to make NCGS Owner-level decisions and manage NCGS-scoped Documents work. It does not convert PR authorship, self-declared “Approved/Accepted” text, unsigned commit metadata or account ownership into a source-owner approval event.
- OD-014 specifically requires exact source identity, accountable source owner, approval event/spec_hash, canonical revision and lifecycle evidence before promotion. Those gates are not met.
- Promoting any candidate now would risk duplicate or conflicting Contract IDs, false authority attribution, revision substitution, and incorrect parent/child contract relationships.
- The strongest alternative considered was to infer approval from self-declared status text and repository-account authorship. **REJECTED** because the same PRs remain Draft/unmerged with zero formal reviews and no exact approval event/spec_hash.
- No evidence justifies relaxing the existing OD-014 promotion gate.

## 6. Required continuation

1. Search for exact source-owner approval records that identify the candidate's exact blob/spec_hash and lifecycle event; if unavailable, keep `NOT_ESTABLISHED`.
2. Resolve CAND-001/002 AI Copilot lineage against the exact canonical Library JSON and any Owner approval record.
3. Resolve the distinct Bimob ADR-006 identity without aliasing Documents ADR-006.
4. Recover the exact Workspace Grid workbook or retain CAND-017 as blocked.
5. Continue candidate-by-candidate source/parent relationship analysis only where primary evidence exists.
6. Do not change the normative Contract Index or assign Contract IDs until the OD-014 gates are satisfied.

## 7. Limitations and status

- Static source/metadata review only; no external legal identity verification, cryptographic trust-root validation, off-platform approval search, or source-owner interview was performed.
- No source candidate was modified; Bimob remains read-only.
- No Auditor finding was closed; this is Engineering evidence, not an Independent Auditor verdict.
- No NCGS Rev0.4.0 acceptance, Owner human acceptance or product delivery is claimed.
- WP-009 remains IN PROGRESS with EVIDENCE blockers; WP-010 Auditor handoff remains separate.

