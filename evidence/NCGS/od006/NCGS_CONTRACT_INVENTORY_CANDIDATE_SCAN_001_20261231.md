# NCGS — Contract inventory candidate scan 001

Date: 2026-12-31
Status: PARTIAL REPOSITORY/BRANCH SCAN / ADDITIONAL CONTRACT CANDIDATES FOUND / OWNER SCOPE CONFIRMATION REQUIRED
Authority: Evidence and candidate inventory only. No new contract IDs or classifications are assigned.

## 1. Account-visible repository set

The authenticated GitHub repository listing exposes seven repositories:
- Documents
- Bimob
- NAGAPLAS-EAX
- NCVES
- ChatGPT-Collaboration-Archive
- IEP
- RAHMA-LIFE

Repository visibility is not itself Owner authorization for NCGS contract-index scope. The current OD-005 says Documents plus authorized NAGAPLAS repositories, but does not enumerate repository names.

## 2. Documents

Documents remains the canonical contract repository. The current engineering candidate index contains five contract identities. The active NCGS Rev0.4.0 candidate and supporting evidence are in the engineering branch; the observed main baseline remains unchanged.

The full Documents branch inventory was not exhaustively enumerated in this scan. Relevant PR #4 and current NCGS branches were inspected for the source recovery and candidate artifacts documented elsewhere.

## 3. Bimob — product repository candidate scope

Repository: `2nw8m4zf5y-jpg/Bimob`
Branch: `feature/nagaplas-foundation-001`
Branch HEAD: `e11e41764d507f5f3593c89d817f6aa965ca0ed0`
PR #20: OPEN / DRAFT / NOT MERGED; base `feature/d1-wall-topology-adapter`.

This branch contains additional contract-like artifacts not represented by the five-entry index:

| Artifact | Exact Git blob | Observed status / content | Initial treatment |
|---|---|---|---|
| `ai-copilot-contract-v1.1.json` | `0ed919e2ab86cb318e8454555397550b55d6d0e7` | Same NAGAPLAS AI Copilot & C++20 Interop title; version 1.1.0 | Historical revision candidate under NAGAPLAS-AI-INTEROP-001; lifecycle/revision inclusion needs Owner decision |
| `ai-copilot-contract-v1.2.json` | `2c8390e7a37d542ef0f6d0a0ecee1da0d6e537a4` | Version 1.2.0; differs from Owner-provided Library source in one status value | Non-byte-identical same-version variant; not canonical source |
| `docs/NAGAPLAS_WORKSPACE_DESIGN.md` | `4ae34c259198a1190ebd60288030d6e914eb4bcb` | "NAGAPLAS CAD Workspace — Design Contract (W0)"; status says approved design baseline, implementation not yet accepted | Contract candidate; classification and approval provenance need Owner confirmation |
| `docs/NAGAPLAS_WORKSPACE_GRID_CONTRACT.md` | `7e9361becdb11509d8ab8267a8f75ba84f9f9646` | "NAGAPLAS Workspace Grid Contract (104 × 48)"; defines zones and Q0001–Q0054 | Contract candidate; lifecycle and relation to coordinate contract need Owner confirmation |
| `docs/NAGAPLAS_GRID_104X48.md` | `73ed16a50482857df84157399f27339f3662cda1` | "NAGAPLAS 104x48 UI coordinate contract"; says approved grid and defines row-major mapping | May be a separate contract or a supporting source to Workspace Grid Contract; Owner classification required |
| `docs/engineering/wall-length-room-boundary-contract-proposal.md` | `b9aa61060701e128bb7d2bf20f214161b1171e5b` | PROPOSAL ONLY / NOT NORMATIVE / OWNER DECISION REQUIRED | Proposal candidate under OD-005; no implementation authority |
| `docs/engineering/wall-x-junction-contract-proposal.md` | `bc6ef1b2682138be19384d59a175ba13f5218678` | PROPOSAL ONLY / NOT NORMATIVE / IMPLEMENTATION NOT AUTHORIZED UNTIL OWNER APPROVAL | Proposal candidate under OD-005; no implementation authority |

Additional Bimob artifacts:
- `NAGAPLAS_Features_F001_F120.csv`, blob `99f260655d43cbde6d8274053b17bd922e706d9e`: product feature registry, not automatically a standalone contract.
- `docs/specs/D1_CONTRACT_v10.7_RECONSTRUCTED.md`, blob `d196573cd1a5fe19bd852da6ac1cebe767f7dd15`: explicitly INCOMPLETE RECONSTRUCTION / NOT THE ORIGINAL / NOT NORMATIVE / NOT FOR IMPLEMENTATION; exclude as standalone contract under OD-005.
- `docs/specs/recovery_sources/D1_CONTRACT_v10.3_CORRECTIVE_PATCH_RECOVERED.md`, `v10.4`, and `v10.7_ATOMIC_CORRECTIVE_PATCH_RECOVERED_SOURCE.md`: historical recovery sources, not original complete contracts; exclude as standalone contracts and retain as evidence.
- Native test source and CI artifacts are tests/evidence, not standalone contracts.

## 4. NAGAPLAS-EAX and ChatGPT-Collaboration-Archive

NAGAPLAS-EAX branches `data/adr006-source`, `docs/adr006-stage1-independent-crosscheck-20261212`, `docs/adr006-r09-r29-crosscheck-20261212`, `engineering/adr006-certified-secondary-objectives-20261213`, and `docs/adr006-epc026-online-bnb-evidence-20261214` contain the same recovery working copy:
- `docs/gigachat/adr006/source/SOURCE-ADR-006_Rev2.1_working_copy.md`
- blob `466b71306cae2386509850c798c60c57974ef5cb).

ChatGPT-Collaboration-Archive main contains:
- `FILE_STORAGE/NAGAPLAS/ADR-006_Rev2.1_working_copy.md`
- blob `44419509e3be809e0b4d0613cfda8d5cac54581c`.

These two files are not byte-identical (148,267 vs 131,532 characters). Both state that they are recovery working copies, not the historical original ADR-006 Rev2.1, and are NON-NORMATIVE / NOT APPROVED. Under OD-005 they are excluded as standalone contracts and retained as evidence/recovery artifacts. They must not be used to fabricate the missing original ADR-006 Rev2.1.

## 5. NCVES, IEP and RAHMA-LIFE

- NCVES contains NCGS research, audit, engineering and evidence artifacts. Under OD-005 these are not standalone contracts unless independently governed as normative; no such independent normative contract was established in the inspected NCGS paths.
- IEP and RAHMA-LIFE are separate project repositories and were not treated as NAGAPLAS contract repositories in this scan.
- This is a classification of observed content, not a final Owner authorization list.

## 6. Inventory consequences

1. Bimob contains additional contract/proposal candidates beyond the five current index entries. Since OD-005 includes drafts and proposals, these cannot be silently ignored if Bimob is in the authorized repository scope.
2. AI Copilot v1.1.0 and v1.2.0 are distinct declared revisions under the same title/contract identity. The current validator rejects duplicate `contract_id` values, so the index cannot represent both revisions as separate entries.
3. The current entry schema provides one `canonical_source` only. It cannot explicitly model the original Library JSON, a non-byte-identical Bimob variant and a readable Markdown review wrapper as distinct artifacts of the same contract revision.
4. Workspace Grid Contract and UI Coordinate Contract may be one contract with two artifacts or two separate contracts. Their identity and relation must not be invented.
5. The two wall contract proposals have no official contract IDs. No IDs are allocated here.
6. The current five-entry index remains PARTIAL. The scan does not establish a complete authorized repository/branch inventory.

## 7. Recommended next action

Approve an index revision/source-artifact model before adding these candidates. Proposed Owner Decision OD-007 addresses:
- composite revision identity `(contract_id, revision)`;
- multiple source artifacts with explicit roles and exact Git blob identity;
- revision-specific lifecycle/approval/implementation/verification/integration/delivery/acceptance;
- exact revision-targeted typed edges;
- explicit Owner-approved repository scope and classification for the Bimob candidates.

No new contract ID, lifecycle status or normative relationship is assigned by this scan.
