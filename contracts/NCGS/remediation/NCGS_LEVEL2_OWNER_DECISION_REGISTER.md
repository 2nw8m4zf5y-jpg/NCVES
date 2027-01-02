# NCGS Level 2 — Owner Decision and Source Restoration Register

Status: OWNER DECISIONS APPROVED / CANDIDATE AMENDMENTS APPLIED / LEVEL 2 NOT ACCEPTED
Candidate: NCGS Rev0.4.0, contract blob `5a3544cf3f10610918408ff9a04a1eabfc525657`
Engineering branch: `engineering/ncgs-level2-audit065-remediation-20261231`
Implementation/read-back checkpoint: `deb0b807a3d9b55c1bff7c2d30211eabfd727f72`

This register preserves the original decision requests as historical context. Section E records the Owner's explicit decisions and Section F records their application. Auditor/Researcher source-restoration duties and external execution blockers remain separate.

## A. Owner decisions required

### ENG-NCGS-OD-001 — BRACKET_SUFFIX preceding U+0020 (F-005 / AUD-003, AUD-008)
Affected population: 159 suffix-marker records.

Decision required: when removing the exact `[NCGS-xxxxxx]` suffix token, is the immediately preceding U+0020 part of the marker (strip it) or source content (preserve it)?

Current state: all 159 previews are byte-for-byte preserved from the pinned baseline. No normalization is applied. Engineering proposes the literal-token-only interpretation (preserve preceding space) as a candidate, but has not adopted it.

### ENG-NCGS-OD-002 — ID allocation epochs and source-order scope (F-037 / AUD-009)
Affected population: historical allocation, especially NCGS-000751–000757.

Decision required: does source-order assignment apply globally or within Owner-authorized allocation batches? Define insertion-before-existing, next-unused ID, collisions, split/merge, concurrency, and epoch evidence.

Current state: three commit-introduction observations are preserved. No fictional sub-batches, allocation_epoch values, renumbering or ID reuse.

### ENG-NCGS-OD-003 — CODE_TREE_NODE parent versus continuation semantics (AUD-013)
Affected population: NCGS-000748–000750; context NCGS-000565, 000746–000747.

Decision required: are 000748–000750 independent children of root 000565, or is 000748 a nested child of 000747 with 000749–000750 represented as continuation lines?

Current state: current parent_id values are preserved. No continuation_of field or parent-edge mutation.

### ENG-NCGS-OD-004 — SEC-001 Rev0.5 object boundary (F-049 / AUD-004)
Affected source: SEC-001 Rev0.5 at the candidate contract's untagged source line 1057.

Decision required: should Rev0.5 be represented by a distinct NCGS object ID or remain within the existing SEC-001 object boundary?

Current state: no new ID assigned. Audit 065 closeout explicitly says independent retraction verification remains outstanding and no retraction acceptance is claimed.

### ENG-NCGS-OD-005 — Contract-index inventory scope and classification (AUD-010 / F-009 / NCGS-F-011)
Accessible canonical source files inspected on Documents/main:
- `contracts/canonical/ADR-006_Rev3.1_Candidate.md` — blob `9c8b842ff9e9335c4973ceee867eb83ca0f3bfb5`; candidate, not Owner-approved.
- `contracts/canonical/AI_Copilot_CPP20_Interop_Protocol_v1.2.0.md` — blob `0be8213fca3199f8e8efb743a64565b49f851e68`; source baseline needs revision, not verified as implemented.
- `contracts/canonical/NAGAPLAS_120_Functions_Product_Contract_Rev0.1.md` — blob `c504d649af99aed094ec24cf3153dc9f4869e57a`; proposed, not Owner-approved.
- `contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.3.2.md` — blob `2eab2b84e087d60aba96e736aa000d7ae119d95d`; existing baseline.
- `contracts/canonical/SEC-001_SHIELD_Rev0.5.md` — blob `78f3e9fa431518e325eee61635ffa729f47b60b5`; proposed draft.

The NCGS Rev0.4.0 candidate itself is on the research branch and is represented by the single self-entry in the current PARTIAL index.

Decision required: confirm the contract inventory scope and approve classification/lifecycle/applicability values for each included contract. Engineering has not guessed classifications or asserted coverage equality.

## B. Auditor / Researcher source restoration required

The pinned 43-row Audit 064 Findings Register blob `5289dd9c22fd03ead5d1b20511e5665ff5b5eb9e` does not contain canonical records for:
- `F-006` (referenced by NCGS-000751–000752);
- `F-008` (referenced by NCGS-000753–000754);
- `F-010` (referenced by NCGS-000018 and NCGS-000076; Audit 065 closeout also says split-rubric acceptance criteria remain open).

The 19 occurrence-level references are mapped in `NCGS_AUD_006_FINDING_REFERENCE_DISPOSITION.csv`. Engineering will not invent missing scope, requirements, expected behavior, test oracles, severity or acceptance criteria. Auditor/Researcher must restore the exact canonical records or issue explicit immutable dispositions.

## C. External execution blocker

GitHub Actions workflow runs #75 and #76 on the engineering branch failed before runner assignment:
- #75 run ID `52939223314`, source SHA `5993a56ba228c2897817e58b0c4d746e55e0ef21`;
- #76 run ID `52939228549`, source SHA `99080e8bdf39abc58972dfbb22e5134e2a263d66`;
- both jobs report `runner_id=0`, empty runner name and no steps;
- job logs return 404 BlobNotFound; run #76 has zero artifacts.

No Python unittest, Draft 2020-12 runtime, or registry preview CLI execution is established. The current ChatGPT GitHub toolset exposes no workflow-dispatch action. Repository/organization settings and runner infrastructure are outside this engineering mandate; no settings were changed.

## D. Non-authority note

This register is a decision request, not a normative amendment. Owner approval must be explicit and recorded before any corresponding source or registry mutation.


## E. Owner decisions approved and applied — 2026-12-31

Approval source: explicit Owner instruction in the visible conversation to choose the best options and apply all five decisions.
Scope: these approvals authorize the five decisions below and their application to the NCGS Rev0.4.0 engineering candidate and its registries. They do NOT approve or activate NCGS Rev0.4.0 as a whole, authorize unrelated implementation, accept Level 2, or waive independent verification.

### ENG-NCGS-OD-001 — BRACKET_SUFFIX preceding U+0020 — APPROVED

Decision: remove only the exact [NCGS-xxxxxx] token. Preserve the immediately preceding U+0020 as source content, consistently with HTML_INLINE markers. All 159 historical suffix cases are reconstructed under this rule. The immutable Audit 065 raw mismatch register and disposition map remain unchanged as historical evidence. Preview validator policy is v1.3.0; runtime CLI remains NOT EXECUTED.

### ENG-NCGS-OD-002 — ID allocation batches — APPROVED

Decision: IDs remain globally unique, immutable and never reused. Each new allocation uses an Owner-authorized, contiguous, non-overlapping batch bound to the exact pre-allocation source blob. IDs increase in physical source order within each batch. Later-discovered objects inserted earlier in source order receive IDs from a later batch; existing IDs are never renumbered. Batch reservations are serialized against the global high-water mark; collisions or ambiguous object boundaries fail closed. Splits create new child IDs while retaining predecessor history; merges preserve predecessor IDs as aliases/supersession links.

Historical evidence supports source-order batches NCGS-000001–000694 (694 IDs) and NCGS-000695–000750 (56 IDs). The tail NCGS-000751–000757 has a non-monotonic source-line sequence within its introducing commit; no internal sub-batches are proven. Those seven IDs remain UNPROVEN, with no invented epochs, no renumbering and no reuse. A new Owner-authorized batch NCGS-ALLOC-BATCH-001 assigns NCGS-000758 to the Rev0.5 revision snapshot at source line 1057, bound to pre-allocation source blob 5a3544cf3f10610918408ff9a04a1eabfc525657; introducing source commit 3b9b78ed49ed2704cb062df0e84385111f2d279b. Next unused ID: NCGS-000759.

### ENG-NCGS-OD-003 — CODE_TREE_NODE semantics — APPROVED

Decision: branch glyphs and indentation define hierarchy. NCGS-000748 is a child of NCGS-000747. NCGS-000749 and NCGS-000750 are continuation segments of the logical node NCGS-000748. Each keeps its own immutable ID; each continuation has continuation_of=NCGS-000748 and parent_id=NCGS-000748. The source and registry are updated accordingly; the registry schema and preview validation helpers now model and check continuation edges. Auditor retest remains required.

### ENG-NCGS-OD-004 — SEC-001 Rev0.5 object boundary — APPROVED

Decision: Rev0.5 is a separately addressable revision snapshot and receives NCGS object ID NCGS-000758. It remains under the same external contract identity NAGAPLAS-SEC-001 / SEC-001; this does not create a second contract ID. Rev0.4 remains retained as an earlier proposal and is not declared superseded. The separate F-049 retraction-verification issue remains OPEN; this identity decision is not a retraction acceptance.

### ENG-NCGS-OD-005 — Contract-index scope and classifications — APPROVED

Decision: inventory all contract artifacts found in Documents and authorized NAGAPLAS repositories, including approved, draft, proposed, superseded and withdrawn contract artifacts. Keep lifecycle, approval, implementation authorization, verification, integration, delivery and acceptance as separate dimensions. Include drafts and proposals with their actual non-approved lifecycle states. Exclude research reports, test reports and evidence artifacts as standalone contracts unless independently governed as normative contracts; link them through typed INFORMS / VERIFIES relations where applicable.

Approved classifications for the five currently evidenced contract identities:

| Contract identity | Primary family | Applicable families | Levels | Lifecycle |
|---|---|---|---|---|
| NAGAPLAS-CGF-001 (NCGS Rev0.4.0 candidate) | GOVERNANCE | GOVERNANCE | L0 | DRAFT |
| ADR-006 Rev3.1 candidate | ARCHITECTURE | ARCHITECTURE | L2 | DRAFT |
| NAGAPLAS-AI-INTEROP-001 v1.2.0 | INTERFACE_PROTOCOL | INTERFACE_PROTOCOL | L3 | PROPOSED |
| NAGAPLAS-PRODUCT-120 Rev0.1.0 | PRODUCT | PRODUCT | L1 | PROPOSED |
| NAGAPLAS-SEC-001 Rev0.5 | SECURITY_PRIVACY_IP | PRODUCT, ARCHITECTURE, INTERFACE_PROTOCOL, DATA_PERSISTENCE, SECURITY_PRIVACY_IP, BUILD_RELEASE_DELIVERY | L1–L4 | PROPOSED |

NCGS Rev0.3.2 remains the observed main baseline for the same NAGAPLAS-CGF-001 identity; it is not duplicated as a second current contract entry. The five-entry engineering index remains PARTIAL / ENGINEERING_DRAFT because the full inventory across every authorized repository has not been established. ADR-006 Rev3.1 remains a non-approved candidate; the older Rev2.7 working entry identified in NCGS materials is retained as a revision-lineage conflict, not silently superseded. No classification implies approval, activation or implementation authorization.

## F. Application checkpoint

- Candidate contract blob: 1394c265f6e4ebcd939c7752772d83b4a3e29a8d.
- Registry blob: fe1f97ade8c0eb77a9b8138fa17e70d7a46beb96; 758 contiguous IDs.
- Registry schema blob: a2e41545b4e43fc4d5963df2838e0f2d78cc4bbb.
- Preview validator blob: 2132bfff59ffd6600b5f50e153cc75c4e4ecec34.
- Contract Index blob: 1443835c389d56939c116ced0456a0132288d206; five identities, PARTIAL.
- Static oracle: NCGS-ENG-STATIC-ORACLE-003, PASS WITH LIMITATIONS: 758/758 preview reconstructions; 159/159 suffix cases; 275/275 inline cases; 434 raw mismatches; 386/48 crosswalk; two continuation edges; seven historical IDs remain UNPROVEN.
- Implementation/read-back checkpoint before this documentation commit: deb0b807a3d9b55c1bff7c2d30211eabfd727f72.
- Python unit tests, Draft 2020-12 runtime validation and preview-validator CLI remain NOT EXECUTED; CI remains NOT VERIFIED.


## G. ENG-NCGS-OD-006 — unified typed relation-edge model — APPROVED

Owner approval: explicit confirmation in the visible Owner conversation on 2026-12-31: "Да подтверждаю OD-006!продолжай по мандату!"

Decision: replace relationships[] and dependencies[] with one edges[] collection. Every edge carries one globally unique relation_id, distinct relation_type and dependency_type axes, source and target contract/revision/requirement bindings, target_revision equal to target.revision, owner, version, rationale, exit_condition, relation-specific control fields, and optional cycle_resolution only for explicitly recorded STAGED_BOOTSTRAP exceptions.

Graph rules: HARD_PREREQUISITE cycles require STAGED_BOOTSTRAP on every cycle edge; SUPERSEDES cycles are forbidden; other relation cycles are not inherently invalid. Parent/child declarations must be reciprocal whenever both endpoints are indexed. Missing targets in PARTIAL indexes are explicit warnings; in COMPLETE indexes they are errors. Requirement-ID existence remains unverified until an authoritative requirement catalogue is available. DEPRECATED is added as a lifecycle projection only.

Scope: this approval authorizes the bounded Engineering candidate change to entry schema, validator, tests and five-entry index shape plus linked evidence/documentation. It does not amend canonical NCGS Markdown, change classifications, make the index COMPLETE, approve NCGS Rev0.4.0, close F-010 or establish Auditor verification/Owner acceptance. The current index has no populated edges, so no populated-edge migration is needed. Preserve historical blobs and unrelated branches/PRs.


## H. ENG-NCGS-OD-008 — NAGAPLAS repository identity and NCGS scope — OWNER CONFIRMED

Owner statement (2027-01-01): “это тот же nagaplas, просто я не успел переименовать репозиторию, да именно ncgs мы делаем под nagaplas!”

Decision: repository `2nw8m4zf5y-jpg/Bimob` is the NAGAPLAS product repository under its legacy repository name and is within the NCGS contract-inventory scope. The repository name `Bimob` does not identify a separate product for NCGS scope purposes.

Authority/evidence: EAX archive conversation `conv-20261224-ncgs-pilot-001`; Owner record `EAX-NCGS-LEVEL2-OWNER-106`; exact blob `56e4ef6dcd23495c1772a91a3e2177eb1378a99f`; archive commit `7c68b8df54036c0a661e9e0b278023266f9fcd82`.

Boundaries: this decision authorizes repository-level inventory and provenance discovery. It does not approve any candidate artifact as a standalone contract, assign new NCGS IDs, decide source-artifact versus contract identity, approve lifecycle/classification values, authorize product implementation, approve OD-007, or mark the index COMPLETE. The prior eight candidate artifacts and newly observed ADR-001…ADR-005 remain subject to OD-005 classification and evidence-based deduplication. No normative NCGS contract change is made by this decision.


## I. ENG-NCGS-OD-009 — delegated Owner authority for NCGS contract decisions

**Status:** GRANTED / ACTIVE WITHIN SCOPE  
**Grant date:** 2027-01-01  
**Granting actor:** Owner  
**Delegated actor:** NAGAPLAS Engineering Assistant, exercising delegated Owner authority  
**Exact Owner instruction:** “я разрешаю все изменения которые должен делать владелец в контракте ncgs, делать инженеру”.

### Decision

The Owner delegates authority to Engineering to make and apply the Owner-level decisions necessary to develop, correct, amend and complete the NCGS contract itself, including NCGS-specific normative clauses, definitions, authority/lifecycle rules, classifications, relationship semantics, identifier policy, schemas, registry structures, evidence/traceability controls, acceptance criteria and supporting NCGS artifacts.

This includes adjudicating prior NCGS-only Owner-gated decisions (including OD-007) when the evidence and contract rules support a defensible decision. It does not mean OD-007 or any other prior proposal is automatically approved; Engineering must issue a separate reasoned decision entry before implementation.

### Boundaries

The delegation does not extend to ADR-006 or another independent contract; product direction or unrelated architecture; NCGS Rev0.3.2 on main; Frozen F001–F120; protected branch operations, merges, releases or deployments; repository settings, credentials, secrets or access controls; Auditor-owned records; independent audit verdicts; or final Owner/human acceptance.

### Mandatory controls

Every delegated decision must be append-only and identify the delegation, decision ID, exact scope, evidence, source revisions, alternatives, rationale, assumptions/unknowns, affected requirements/files/tests, implementation and verification criteria, exact Git identities and independent-audit status. Engineering must preserve prior records, use the NAGAPLAS Independent Critical Thinking Protocol and submit changed exact SHAs for independent verification. If evidence is insufficient, defer rather than guess.

**Mandate source:** Prompts/001_engineering_ncgs_promt.md, §1.1.1 and §26.


## J. ENG-NCGS-OD-010 — apply immutable document identity rule to Rev0.4.0 §9.1

**Status:** APPROVED UNDER ENG-NCGS-OD-009 / APPLIED TO ENGINEERING CANDIDATE ONLY  
**Decision date:** 2027-01-01  
**Finding:** NCGS-F-006 / NAGAPLAS-EAX issue #132  
**Affected object:** NCGS-000214  
**Affected revision:** NAGAPLAS-CGF-001 Rev0.4.0 Engineering draft

### Decision

Apply the exact corrective wording already specified by candidate §29.1 to §9 item 1. The item now requires stable contract identity (contract ID, title, revision, accountable owner role and canonical location) and a static pointer to authoritative metadata/lifecycle records. Current lifecycle state, approval decision, reviewer assignments, current review outcome and generated timestamps are maintained only in validated metadata and append-only records, not as mutable normative-Markdown fields. Static historical dates are allowed only when immutable properties of the specific revision.

Retain the existing stable source-object ID NCGS-000214. Do not allocate a new ID, renumber any object, or alter unrelated §9 items. Update the candidate registry preview and source-blob bindings to the exact revised candidate bytes.

### Evidence and rationale

- Rev0.4.0 opening notice already prohibits mutable lifecycle/approval state in Markdown.
- §§24.4 and 28.2 separate immutable normative identity from mutable workflow metadata.
- §29.1 already specifies the corrective replacement; leaving the old §9 item in place creates a direct internal contradiction.
- NAGAPLAS-EAX issue #132 preserves the stable HIGH finding identity and describes the same conflict.
- The correction is the narrowest consistent application of the existing candidate amendment; deleting document control entirely would remove useful identity/provenance requirements.

### Alternatives rejected

1. Retain the old checklist and rely on §29.1 as an un-applied proposal — rejected because the candidate would continue to contradict itself.
2. Remove §9 item 1 — rejected because stable identity and metadata-location pointers remain required.
3. Modify Rev0.3.2 on main — out of scope and prohibited.

### Acceptance and verification criteria

1. §9 item 1 text equals the §29.1 replacement, excluding only the stable marker token.
2. The item contains no mutable current status/reviewer/outcome/generated timestamp field.
3. NCGS-000214 retains its ID, parent and source-line binding; its registry excerpt exactly matches the new source preview.
4. Candidate registry target Git blob SHA and SHA-256 bind the exact changed contract bytes; Contract Index and OD-005 expected inventory bind the same Git blob SHA.
5. A regression test fails on the prior contradictory wording and passes on the corrected candidate.
6. CI passes on the exact resulting commit. Independent Auditor retest remains required; no Auditor finding is closed by Engineering CI.

### Scope and limits

This decision applies only to the Rev0.4.0 Engineering candidate and directly supporting NCGS artifacts. It does not amend NCGS Rev0.3.2 on main, approve or activate Rev0.4.0 as a whole, change any Frozen F001–F120 artifact, edit Auditor-owned records, or constitute independent verification or final Owner acceptance.

**Delegation:** ENG-NCGS-OD-009.  
**Candidate source blob after application:** f9bffd2a824b6ad648c4d35696147dcc4dfe0ac5  
**Candidate source SHA-256:** b92a9a48a1842d4a2404929145f2ed56970edc48fdddd71938498cde64de1f92


## K. ENG-NCGS-OD-011 — preserve historical IDs 751–757 as UNPROVEN

**Status:** APPROVED UNDER ENG-NCGS-OD-009 / APPLIED TO REV0.4.0 CANDIDATE REGISTRY ONLY  
**Decision date:** 2027-01-01  
**Affected IDs:** NCGS-000751 through NCGS-000757  
**Introducing commit:** 90f59b5c32bd91c0be9d9affc705083af056160e

### Decision

Retain all seven historical IDs as UNPROVEN. Do not assign them to a fabricated allocation batch, do not infer an allocation chronology from numeric ID order, and do not renumber or remove them.

### Evidence

The introducing commit adds all seven IDs in one Git commit. Their source-line order in the exact Rev0.4.0 candidate is:

- NCGS-000751 — line 119
- NCGS-000752 — line 120
- NCGS-000755 — line 448
- NCGS-000756 — line 449
- NCGS-000757 — line 450
- NCGS-000753 — line 660
- NCGS-000754 — line 666

The observed source-line order is therefore 751, 752, 755, 756, 757, 753, 754, not numeric allocation order. A single introducing commit does not provide sub-commit timestamps or a trustworthy intra-commit allocation sequence. Source position is not proof of allocation chronology.

### Rationale and alternatives

- Preserve the seven IDs as UNPROVEN: APPROVED. This is the only evidence-led state.
- Create a synthetic sub-batch based on numeric order: REJECTED; no source evidence supports it.
- Reorder source objects or renumber IDs: REJECTED; this would destroy historical identity and conceal the provenance gap.
- Delete the seven IDs: REJECTED; the objects exist in the source and registry and must remain traceable.

### Acceptance criteria and limits

1. All seven registry entries remain present and have allocation_status UNPROVEN.
2. All seven have no invented allocation_batch_id.
3. The declared unproven range exactly covers NCGS-000751–NCGS-000757.
4. Historical source and current candidate bytes remain preserved.
5. The limitation is visible in EDIT-006 and the Contract Index remains PARTIAL until the full authorized inventory is proven.

This decision resolves Engineering's handling policy, not the missing historical chronology. It does not claim that the allocation order is known, close any Auditor finding, or make the global index COMPLETE.

**Delegation:** ENG-NCGS-OD-009.


## L. ENG-NCGS-OD-012 — preserve F-006 inline whitespace in concise document identity wording

**Status:** APPROVED UNDER ENG-NCGS-OD-009 / APPLIED TO REV0.4.0 CANDIDATE ONLY  
**Decision date:** 2027-01-01  
**Supersedes:** OD-010 exact wording only; OD-010 scope and rationale remain in force  
**Affected source objects:** NCGS-000214 (§9.1) and NCGS-000664 (§29.1)

### Decision

Use the following identical replacement wording for both §9 item 1 and the §29.1 replacement:

1. **Document identity:** stable contract ID, title, revision, accountable owner and canonical location. Mutable lifecycle, approval, reviewer, outcome and generated timestamps MUST live only in validated metadata and append-only records, not normative Markdown. Provide a static pointer to authoritative metadata and lifecycle records.

Keep exactly one U+0020 immediately before each inline NCGS-ID marker. Preserve both stable IDs and their parent/source-line bindings.

### Evidence and rationale

- The raw Audit 065 disposition row for NCGS-000214 explicitly requires PRESERVE_PRECEDING_U+0020.
- The previous longer wording exceeded the registry preview limit, causing the exact trailing source space to be omitted from the excerpt and failing the configured validator.
- The concise wording preserves the same core identity, metadata separation and static-pointer requirements while remaining within the preview limit.
- Both §9 and §29.1 must carry identical wording to avoid a new internal contradiction.

### Exact candidate bindings

- Contract source blob: 01940d6ecb0d4fda6cb5df54ee9dba33cfd06a59
- Contract SHA-256: 6a64fd38fdd234aa81af89d672b26df2e3df70555f8ae88c6de0c55a8400e1e5
- Registry blob: 4ccd83c7324cd348883ee55cde75b31282e3c751
- Contract Index blob: c4e32173987419c0695bd9186fd2ee173bebb8a8
- Expected Inventory blob: 5ef8d7b24a4cdb0ab01c0df7443bd81765115434

### Acceptance criteria

1. §9 and §29.1 wording is identical after removing only the marker token and its preceding space.
2. NCGS-000214 and NCGS-000664 each retain exactly one U+0020 before the marker.
3. Registry excerpts for both IDs preserve that exact trailing source space.
4. Registry target and source_line_binding, Contract Index and expected inventory bind the exact candidate source blob.
5. NCGS-ENG-TST-036 passes on the exact final commit.
6. Independent Auditor retest remains required; no finding closure or final Owner acceptance is claimed.



## M. ENG-NCGS-OD-013 — expanded Owner delegation for NCGS and Documents repository

**Status:** GRANTED / ACTIVE / SUPERSEDES NARROWER OD-009 BOUNDARIES  
**Decision date:** 2027-01-02  
**Granting actor:** Owner  
**Delegated actor:** NAGAPLAS Engineering Assistant, exercising delegated Owner authority  
**Exact Owner instruction:** “Я выдаю плагину инженеру все разрешения по поводу ncgs, и репозитории documents! Принимай в этой области за меня решения! Обнови обязательно протокол и мандт! Из за этого больше не останавливайся!”

### Decision

The Owner delegates to Engineering the Owner-level decision authority necessary to develop, correct, govern, maintain and complete NCGS and NCGS-scoped work in 2nw8m4zf5y-jpg/Documents. Engineering may approve, reject, revise or defer NCGS-specific normative and technical decisions; update NCGS contracts, candidate revisions, schemas, registries, indexes, validators, tests, reports and supporting evidence; and manage NCGS branches and pull requests.

Engineering is authorized to perform normal PR approval/merge and integrate a verified NCGS revision into Documents/main when exact-SHA CI, evidence, repository-required checks and applicable independent-audit gates pass. This is an explicit Owner authorization, not a bypass of repository protections.

Engineering must select the best defensible option and proceed without repeated Owner approval for matters inside this scope. Every material decision is separately recorded and implemented with tests, read-back and provenance. Local blockers affect only dependent work; independent authorized work continues.

### Boundaries

- Scope is limited to NCGS and Documents paths/actions whose primary purpose is NCGS. Unrelated Projects and independent contracts, including ADR-006, remain out of scope.
- Auditor-owned reports/findings/verdicts and Researcher-owned reports/findings/verdicts remain exclusively owned by those roles. Engineering cannot self-certify independent audit or close Auditor findings.
- Rev0.3.2 and Frozen F001–F120 remain immutable historical evidence; corrections/supersession use new revisions or append-only addenda.
- Normal repository controls remain mandatory. No bypass of branch protection, force-push, destructive history rewrite, disabling checks, or security-setting changes.
- No changes to secrets, credentials, access controls, billing or external service commitments.
- Engineering never claims HUMAN ACCEPTED / OWNER ACCEPTED. Final human attestation remains distinct from delegated operational decisions.

### Alternatives considered

1. Keep OD-009 unchanged and continue asking the Owner for repository/merge decisions — REJECTED because it contradicts the Owner's explicit expanded delegation and causes unnecessary pauses.
2. Delegate all Documents repository content without scope limits — REJECTED because Documents also contains unrelated workstreams; this grant is NCGS-scoped.
3. Allow Engineering to bypass branch protections or self-certify audit — REJECTED because neither is needed to exercise the grant and both would weaken assurance.
4. Apply NCGS changes on working branches and integrate through normal controls — APPROVED.

### Implementation and verification requirements

1. Update Engineering mandate §§1.1.1, 20 and 26 to make the expanded grant explicit and remove conflicting stop/approval rules.
2. Update NCGS Execution Protocol to version 1.3.0 and make OD-013 the active authority source.
3. Ensure execution gate treats NCGS Owner decisions within OD-013 as actionable Engineering decisions, not blockers.
4. Keep role-owned reporting channels separate and do not recreate a standalone EDIT findings register.
5. Verify exact content read-back, Git blob SHAs, CI on the exact protocol/mandate commit and Documents ↔ NCVES mirror.
6. Resume NCGS Level 2 work without waiting for repeated Owner approval.

**Delegation source:** current Owner conversation, 2027-01-02.  
**Decision maker:** ENGINEERING_ASSISTANT_EXERCISING_DELEGATED_OWNER_AUTHORITY.  
**Independent audit:** NOT CLAIMED.  
**Human acceptance:** NOT CLAIMED.


## N. ENG-NCGS-OD-014 — stable candidate-artifact identity assignment and non-promotion decision

**Status:** APPROVED FOR CANDIDATE TRACEABILITY ONLY / NOT A CONTRACT APPROVAL  
**Date:** 2027-01-02  
**Delegation:** ENG-NCGS-OD-013  
**Decision maker:** ENGINEERING_ASSISTANT_EXERCISING_DELEGATED_OWNER_AUTHORITY

The 18 potential normative/architecture/protocol candidates discovered in the 40-branch Bimob/NAGAPLAS scan are assigned stable candidate-artifact IDs NCGS-CAND-001 through NCGS-CAND-018 in `NCGS_CANDIDATE_ARTIFACT_CLASSIFICATION_REGISTER_001_20270102.csv`.

These IDs are traceability identifiers only. They are not Contract IDs, do not approve any source, do not establish lifecycle state, and do not authorize implementation. The decision is to keep all 18 out of the normative Contract Index until exact source identity, canonical revision, accountable source owner, approval event/spec_hash and lifecycle evidence are established. The Contract Index remains PARTIAL.

The repository owner/PR author account is recorded as `2nw8m4zf5y-jpg` at account level only; natural-person identity and approval intent are not inferred. PR #1, #6 and #20 are OPEN/DRAFT/UNMERGED with zero reviews. Bimob main at `57d2d3b1ec1db9c9aa23779dad9973a52c6110d4` contains none of the 18 exact candidate paths. The Bimob AI Copilot v1.2 blob differs from the Documents engineering-branch v1.2 source in exactly one status field; the Bimob copy is not the canonical byte source. The Workspace Grid candidate references a canonical workbook not found in the captured branch trees.

**Decision:** APPROVE stable candidate-artifact ID assignment; REJECT promotion to normative Contract Index on current evidence; DEFER individual Contract ID binding and lifecycle approval until exact source evidence is established.

**Evidence:** 40/40 current branch heads match the captured tip register; 40/40 recursive trees previously non-truncated; 18 candidates classified; PR reviews 0/0/0 for PR #1/#6/#20; AI v1.2 structural comparison 1 field difference.
