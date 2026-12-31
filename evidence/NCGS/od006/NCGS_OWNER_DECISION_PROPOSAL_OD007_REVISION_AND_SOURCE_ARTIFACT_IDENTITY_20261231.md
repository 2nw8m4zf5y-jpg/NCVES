# Owner Decision Proposal OD-007 — Revision and Source Artifact Identity Model

Date: 2026-12-31
Status: PROPOSED / OWNER APPROVAL REQUIRED / NO NORMATIVE EFFECT
Decision owner: NAGAPLAS Owner
Prepared by: NAGAPLAS Engineering Assistant
Related decisions: OD-005 (complete contract inventory and classification), OD-006 (unified relationship edges).

## 1. Decision required

OD-005 requires the NCGS index to include all contract artifacts in Documents and authorized NAGAPLAS repositories, including approved, draft, proposed, superseded and withdrawn contract artifacts. The current index model cannot represent that scope safely:
- the validator rejects any repeated `contract_id`, even when `revision` differs;
- each entry has only one `canonical_source`;
- the model cannot explicitly preserve multiple source representations/variants of the same revision;
- graph references already carry both contract_id and revision, but validator resolution currently keys by contract_id only.

This prevents safe inclusion of AI Copilot v1.1.0 and v1.2.0 under the same identity, and prevents explicit representation of original JSON, non-byte-identical same-version variants and readable review wrappers.

## 2. Recommended decision — Option A

Approve one index entry per contract revision, with composite identity `(contract_id, revision)`, and add a typed `source_artifacts[]` collection for secondary artifacts/representations.

### 2.1 Revision identity

- Multiple entries may share `contract_id` only when `revision` differs.
- The unique index key is `(contract_id, revision)`.
- Duplicate pairs are invalid.
- Each entry retains its own lifecycle, approval, implementation, verification, integration, delivery and acceptance states.
- Parent/child and edge references resolve to the exact pair `(contract_id, revision)`.
- A SUPERSEDES edge identifies the exact older revision it supersedes; a revision must not silently overwrite a prior revision.
- Source/target revisions must match their referenced entries.

### 2.2 Source artifact representation

Keep exactly one `canonical_source` per revision and add `source_artifacts[]` for non-canonical representations. Each source artifact should carry:
- `artifact_role`: CANONICAL_SOURCE, MACHINE_READABLE_SCHEMA, READABLE_REVIEW_WRAPPER, SUPPORTING_SPEC, NON_CANONICAL_VARIANT, RECOVERY_COPY, or EVIDENCE;
- repository and exact path;
- exact immutable identity (Git blob SHA or another explicitly approved content identity);
- artifact status/authority (canonical, derived, variant, recovery-only, evidence-only);
- relation to the canonical source (e.g. exact copy, derived wrapper, translated variant, supporting specification).

Only independently governed contract artifacts become standalone index entries. Research reports, test evidence, recovery copies and review wrappers remain source/evidence references unless separately approved as normative.

### 2.3 Graph behavior

- Build the revision lookup by composite key, not contract_id alone.
- Preserve distinct relation_type and dependency_type axes from OD-006.
- Validate parent/child reciprocity against exact revision pairs.
- Permit a SUPERSEDES edge from a newer revision to an older revision of the same contract identity.
- Detect cycles over exact revision nodes.
- Do not infer lifecycle or supersession from version number alone.

## 3. Repository scope recommendation

Recommend the following provisional scope for OD-005 implementation:
1. **Documents** — canonical contract source repository; include all relevant contract revisions and statuses.
2. **Bimob** — authorized NAGAPLAS product repository; include contract artifacts from relevant branches, including drafts/proposals, not just main.
3. **NAGAPLAS-EAX** — evidence/recovery repository; exclude non-normative recovery copies as standalone contracts, but retain source evidence.
4. **NCVES** — universal research/verification repository; exclude research/audit/evidence artifacts as standalone contracts unless independently governed as normative.
5. **ChatGPT-Collaboration-Archive** — archival repository; exclude non-normative recovery working copies as standalone contracts, retain provenance only.
6. **IEP** and **RAHMA-LIFE** — separate projects, outside NCGS NAGAPLAS scope.

This is a recommendation, not an assertion that the Owner has already authorized every repository above. Owner must confirm the authorized repository list.

## 4. Candidate artifact classification requiring Owner confirmation

The following Bimob artifacts were found in active/feature/architecture branches and are not represented in the current five-entry index:

| Candidate artifact | Observed source status | Recommended initial classification | Owner decision still required |
|---|---|---|---|
| AI Copilot v1.1.0 JSON | Version 1.1.0; same title/identity as current v1.2.0 | Historical revision of NAGAPLAS-AI-INTEROP-001; lifecycle not inferred | Include as revision snapshot; lifecycle/supersession |
| AI Copilot v1.2.0 original Library JSON | Original source restored in Documents | Existing NAGAPLAS-AI-INTEROP-001 v1.2.0, PROPOSED | Confirm canonical source and status |
| AI Copilot v1.2.0 Bimob JSON variant | Same version, one field differs from original | NON_CANONICAL_VARIANT source artifact | Confirm whether derivative translation or separate revision |
| Workspace Design Contract W0 | Says "approved design baseline; implementation not yet accepted" | ARCHITECTURE / L2 candidate | Confirm contract identity, approval and lifecycle |
| Workspace Grid Contract 104×48 | Defines grid regions and IDs | PRODUCT / L1 candidate | Confirm identity and lifecycle |
| NAGAPLAS 104×48 UI coordinate contract | Says approved grid; defines coordinate mapping | Supporting artifact or separate PRODUCT contract | Confirm relation/identity |
| ADR-007 Typed Extension Provider Contracts | Explicitly PROPOSED | ARCHITECTURE / L2 proposal | Assign contract ID and lifecycle |
| Wall Length / Room Boundary Contract Proposal | PROPOSAL ONLY / NOT NORMATIVE | ARCHITECTURE / L2 proposal | Assign contract ID and lifecycle |
| Wall X-Junction Contract Proposal | PROPOSAL ONLY / NOT NORMATIVE | ARCHITECTURE / L2 proposal | Assign contract ID and lifecycle |

The following were found but are not recommended as standalone contract entries under OD-005:
- NAGAPLAS_Features_F001_F120.csv — feature registry/supporting data;
- D1_CONTRACT_v10.7_RECONSTRUCTED.md — explicitly incomplete, not original, non-normative, not for implementation;
- D1 v10.3/v10.4/v10.7 recovery-source patches — recovery evidence, not original complete contracts;
- ADR-006 Rev2.1 working copies in NAGAPLAS-EAX and ChatGPT-Collaboration-Archive — explicitly non-normative recovery copies, not the historical original;
- test sources, reports and audit evidence.

## 5. Alternatives considered

- **Option B — nested revision_history inside one contract entry:** rejected as less suitable because revision-specific lifecycle, approval, source identity and graph edges become nested and difficult to reference consistently.
- **Option C — allocate a new unrelated contract_id for every revision:** rejected because it breaks stable external contract identity and can falsely imply distinct contracts.
- **Option D — keep current uniqueness by contract_id and ignore prior revisions/variants:** rejected because it conflicts with OD-005's all-revision inventory requirement and loses source provenance.

## 6. Required implementation if approved

1. Update entry schema to permit repeated contract_id with unique (contract_id, revision).
2. Add source_artifacts[] with exact provenance and role.
3. Update validator graph lookup and duplicate checks to composite keys.
4. Update edge/parent/child validation to exact revision pairs.
5. Add regression tests for repeated contract_id/different revision, duplicate pair, exact revision targets, supersession cycles, source artifact identity and same-version source variants.
6. Build an expanded candidate index for the approved repository scope, preserving all existing entries and stable IDs.
7. Mirror all changes between Documents and NCVES and read back exact blob SHA.
8. Keep main, normative NCGS contract and PR merge protected until explicit approval.

## 7. Approval record

Owner decision: PENDING.
No schema/index implementation for OD-007 is authorized until the Owner explicitly approves Option A and confirms the repository scope and candidate artifact classifications.
