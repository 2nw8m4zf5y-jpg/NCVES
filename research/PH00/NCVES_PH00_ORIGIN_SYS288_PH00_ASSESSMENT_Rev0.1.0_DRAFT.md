# NCVES PH-00 Requirement-Origin and SYS-288 Attribute Assessment — Pass 001

**Document ID:** NCVES-RES-PH00-ORIGIN-SYS288-001  
**Revision:** 0.1.0 DRAFT  
**Date:** 2026-12-25  
**Status:** PRELIMINARY RESEARCH / PARTIAL PROGRESS / INDEPENDENT REVIEW REQUIRED  
**Normative effect:** NONE  
**Work package:** NCVES-PH00-CONT-001  
**Scope:** 38 PH-00 candidate requirements only; this is not a completion claim for the 310-row register.

## 1. Decision and boundary

**Primary verdict: CONDITIONAL.**

A bounded PH-00-only origin and SYS-288 assessment is now recorded from the exact pinned requirement register, the existing 310-row completion worksheet, the PH-00 stakeholder mapping material, the independent NCVES-AUDIT-028 mapping review, and the six existing PH-00 research batches.

This pass makes the PH-00 gaps measurable and separates:
- current register candidate stakeholder links;
- additional mapping proposals accepted or partially accepted by the Auditor as proposals;
- requirements with no direct stakeholder need identified;
- candidate origin classes;
- evidence that informs a requirement versus evidence that proves its actual origin;
- populated draft attributes versus attributes that remain unresolved.

It does **not** close NCVES-AUDIT-028 F-003 or F-004. It does not change the controlled requirement register, stakeholder-needs register, ConOps, contract, roadmap, Owner Decision register or acceptance tests. It does not validate stakeholder needs with the Owner or representative users.

## 2. Exact baseline and provenance

### 2.1 Working repositories

- NCVES repository: `2nw8m4zf5y-jpg/NCVES`
- NCVES branch: `engineering/ncves-ph00-audit029-remediation-20261224`
- NCVES baseline HEAD: `17a0ebc4f14229d3ac01481cc2ce11a53f8ac468`
- Documents repository: `2nw8m4zf5y-jpg/Documents`
- Documents branch: `engineering/ncves-ph00-audit029-remediation-20261224`
- Documents baseline HEAD: `7a782ae1e484d2e3391d29aeac3979cc7a0766b4`
- Documents main at recovery: `01b8544f2a06e49e1c076ecc3990061d21e6724c`
- NCVES main at recovery: `6e09ce3561e8cd12d7c221c7cd948921cf4f8d5b`

The Auditor's NCVES-AUDIT-030 is on Documents main, not on the Documents remediation branch. Its exact blob is `bcb65f7a295bb71da99dd5b7b95bd961af86a496`. It independently verifies only NCVES-AUDIT-029 F-001–F-004 corrections. This work remains on the two dedicated engineering branches.

### 2.2 Pinned working references

| Source | Revision / identity |
|---|---|
| Universal System Contract | Rev0.3.0, blob `e6a0bf2f11ac32467db93595202566b9e96cc575`; DRAFT / NON-NORMATIVE |
| Universal Roadmap | Rev1.2.0, blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`; DRAFT / NON-NORMATIVE |
| System Requirements Register | Rev0.1.0 DRAFT, 310 rows, blob `48ba9c818ce27ba001fef303e790782f726b39fe` |
| Requirement Origin / SYS-288 Worksheet | Rev0.1.0 DRAFT, 310 rows, blob `f65bf6a862276eeeee594095f145db82c3320009` |
| PH-00 Coverage Matrix | Rev0.2.1 DRAFT, 38 rows, blob `4364c6be43e1c68faf655470a9181dbe98297451` |
| Stakeholder Needs Register | Rev0.1.0 DRAFT, blob `18757f851eeac672415671c5b7dcf812e1007eca` |
| Stakeholder Needs Traceability | Rev0.1.0 DRAFT, blob `5f4f26c6ddf8519d062ebf092b3f525cec97d53f` |
| ConOps | Rev0.1.0 DRAFT, blob `b9f8d1af4ebedae43ffd2abfbba468bf8fafcc0f` |
| Product Charter | DRAFT, blob `a633b153ccd51b480727f40842fe5274bb0ead5a` |
| SYS-288 Completion Method | Rev0.1.0 DRAFT, blob `a21db54b580039f13c160c0711aae112a9fc6058` |
| SYS-288 Gap Assessment | Rev0.1.0 DRAFT, blob `c8f68a499471fbae22c3773a377b7e32cf76316e` |
| NCVES-AUDIT-028 report | blob `bfe9b77d478cb388614bd246894b0a58488dde7f` |
| NCVES-AUDIT-028 findings CSV | blob `16b67947b2c9b5ec615ad52c1c94ac54c8a8d0e2` |
| NCVES-AUDIT-028 stakeholder mapping review CSV | blob `29dfff52bf46657378483e513eb4291a74365b59` |
| NCVES-AUDIT-030 scoped retest | blob `bcb65f7a295bb71da99dd5b7b95bd961af86a496` |

All hashes above are Git blob SHAs, not SHA-256 content digests.

### 2.3 Existing PH-00 research evidence bundles

| Batch | Requirements | Report blob | Evidence matrix blob |
|---|---|---|---|
| B01 | SYS-001–SYS-007 | `600ada4483f351c918130cbefe5c3586e1d7e558` | `8683dc030772b37a9c495447badfc5c04610241a` |
| B02 | SYS-008–SYS-018 | `bdf9a6a200de9741df29c7b25e1d6893c9c8dccb` | `244b7de1d116a8ba222995dcfdc8d54e51c0e830` |
| B03 | SYS-019–SYS-025 | `0f704a9fb6a06e1c2b81ce0cf85da90a6b9219d9` | `12ee0a786267b3dbd80363ade190a195b18e853e` |
| B04 | SYS-026–SYS-034 | `4c4e1834bb961096d459472dcf6ccb2e715e2283` | `404f56ed7ac093648bfb1c68d6e79f4aaa36e5` |
| B15 | SYS-287–SYS-289 | `764026c6ab223e261078baeeb2883af617a056e3` | `9e9dd0872f444a93b2138cd363a7734776b4c52` |
| B16 | SYS-309 | `6aff7d4c48818bb634c28db29de7d474eebbef69` | `5ccb2b42f7de300066cb46d1609170e5bb43b88a` |

Batch 02 SYS-017 and Batch 03 SYS-023 have separate addenda; their identities remain preserved. The source research reports and matrices are evidence bundles for the requirement topics. Their cited standards and guidance can support rationale or method design, but do not automatically prove the original authority or stakeholder origin of an NCVES requirement.

## 3. Reconciled PH-00 stakeholder mapping state

The pinned register contains 38 PH-00 candidates:
- SYS-001–SYS-034: 34;
- SYS-287–SYS-289: 3;
- SYS-309: 1.

Recount against the current register:
- 26/38 rows contain candidate stakeholder-need IDs in the register;
- 12/38 rows remain `UNMAPPED_PENDING_REVIEW` in the register.

The independent NCVES-AUDIT-028 review examined those 12 unmapped PH-00 rows:
- 4 `ACCEPT_AS_PROPOSAL`;
- 4 `PARTIAL_LINK_AND_NEED_GAP`;
- 4 `NO_DIRECT_NEED_IDENTIFIED`.

The first eight have candidate need IDs in the separate review/proposal material, but those links were **not** promoted into the controlled register. Therefore, the reconciled picture is:
- 26 current register candidate links;
- 8 additional mapping proposals recorded outside the controlled register;
- 4 requirements for which the Auditor found no direct current stakeholder need;
- 0 Owner-validated stakeholder mappings established by this pass.

It is reasonable to say that 34/38 PH-00 requirements have at least one candidate stakeholder link across the register and preliminary/review materials. It is not reasonable to say that 34/38 have validated origin. All 38 origin records remain unestablished.

### 3.1 Independent review dispositions retained

| Requirement | Auditor disposition | Candidate needs | Interpretation |
|---|---|---|---|
| SYS-001 | ACCEPT_AS_PROPOSAL | SN-005; SN-001 | Direct candidate relationship; not full origin proof |
| SYS-030 | ACCEPT_AS_PROPOSAL | SN-001; SN-002; SN-003 | Candidate links support scope/progress/bounded work; lifecycle scenarios remain |
| SYS-031 | ACCEPT_AS_PROPOSAL | SN-002; SN-009 | Candidate links support incomplete/uncertain visibility; evidence preservation remains an extra obligation |
| SYS-033 | ACCEPT_AS_PROPOSAL | SN-002; SN-001 | Candidate links support scope/progress; anti-false-completion criterion still needs definition |
| SYS-032 | PARTIAL_LINK_AND_NEED_GAP | SN-001 | Scope clarity does not directly require recorded change events or impact analysis |
| SYS-288 | PARTIAL_LINK_AND_NEED_GAP | SN-012; SN-008 | Authority separation is only a subset of the full attribute obligation |
| SYS-289 | PARTIAL_LINK_AND_NEED_GAP | SN-001; SN-003; SN-005; SN-007; SN-009 | Meaningful coverage, but actor/goal completeness and retirement conditions remain open |
| SYS-309 | PARTIAL_LINK_AND_NEED_GAP | SN-009 | Uncertainty comprehension does not establish accessibility, assistive technology, language coverage or equitable task completion |
| SYS-013 | NO_DIRECT_NEED_IDENTIFIED | — | Possible governance/assurance origin; not a stakeholder need on current evidence |
| SYS-014 | NO_DIRECT_NEED_IDENTIFIED | — | Possible architecture principle; no direct current need |
| SYS-017 | NO_DIRECT_NEED_IDENTIFIED | — | Possible operational/change-risk/engineering-quality origin; no direct current need |
| SYS-287 | NO_DIRECT_NEED_IDENTIFIED | — | Requirements-quality rule; do not force-map to a broad expert-review need |

The remaining 26 candidate-linked requirements were not individually covered by the Auditor's 12-row review. Their candidate links remain unvalidated, not implicitly accepted.

## 4. Candidate origin classes — not assignments

The worksheet taxonomy is retained. The new matrix records candidate classes only:
- `STAKEHOLDER_NEED_CANDIDATE` where a register or reviewed proposal link exists;
- `GOVERNANCE_ASSURANCE_CANDIDATE` for SYS-013;
- `ARCHITECTURE_INTERFACE_CANDIDATE` for SYS-014;
- `OPERATIONAL_CANDIDATE` and `ENGINEERING_STANDARD_QUALITY_CANDIDATE` for SYS-017;
- `ENGINEERING_STANDARD_QUALITY_CANDIDATE` for SYS-287.

These are candidate routes for further evidence collection, not confirmed origin classifications. A public standard can inform a design or quality method without being the source that caused or authorized the requirement. A contract section number identifies where the requirement appears, not its original authority. A candidate stakeholder link does not become valid because its wording is similar.

For SYS-013, the Batch 02 sources include RFC 9162 and NIST SP 800-53 audit-control material. They support technical patterns and audit-record concepts; they do not prove that either source is the actual origin of the NCVES requirement. For SYS-014, the Batch 02 review of ISO/IEC/IEEE 42010, NIST SP 800-160 and W3C Web Architecture is design context, not proof of an owner-approved simplicity principle. For SYS-017, NIST SP 800-160 and W3C architecture guidance inform modularity/evolution considerations, but the requirement's original operational authority remains unknown. SYS-287 is informed by NASA SWE-051 and the public preview material for ISO/IEC/IEEE 29148; the full normative text of ISO/IEC/IEEE 29148 was not inspected.

## 5. PH-00 SYS-288 attribute completeness

The 38-row matrix was computed directly from the pinned register and 310-row completion worksheet. A field counts as present only where a substantive draft value exists; placeholders are not counted as complete.

| Attribute | PH-00 substantive draft values | Unresolved | Status |
|---|---:|---:|---|
| Requirement declaration | 38/38 | 0 | Present from pinned contract |
| Source section | 38/38 | 0 | Present; not proof of origin |
| Rationale | 5/38 | 33 | Incomplete |
| Verification method | 22/38 | 16 | Incomplete |
| Evidence expectation | 5/38 | 33 | Incomplete |
| Stakeholder need IDs | 26/38 in register; 8 additional proposal links | 4 no direct need | Candidate only |
| Accountable owner role | 0/38 | 38 | Owner role model/assignment required |
| Priority | 0/38 | 38 | Approved prioritization method required |
| Risk / criticality | 0/38 | 38 | Risk method and authority required |
| Applicability | 0/38 | 38 | Scope/use/platform applicability required |
| Measurable acceptance criterion | 0/38 | 38 | Decomposition and measurable criteria required |
| Validation method | 0/38 | 38 | Stakeholder/context validation plan required |
| Change-history reference | 0/38 | 38 | Controlled change events not linked |
| Atomicity assessment | 0/38 | 38 | Decomposition/review not recorded |

The 5 rationale, 22 verification and 5 evidence values are draft content only. Their presence does not make them complete, approved, measurable or independently verified. This pass does not upgrade any field to SYS-288 satisfied.

### 5.1 SYS-288 itself

SYS-288 is compound: it requires several distinct requirement-record attributes with different evidence and authority sources. Its own worksheet row has draft rationale, verification method and evidence expectation, but no accountable owner, priority, risk, applicability, measurable acceptance criterion, validation method, change-history reference or atomicity disposition. SYS-288 remains `INCOMPLETE_DRAFT`.

## 6. Findings and counterexamples

1. **Register mapping versus review proposal:** a candidate link recorded in a separate review CSV is not a controlled register link. Promoting it silently would erase the distinction between analysis and authority.
2. **No direct stakeholder need versus invalid requirement:** the four no-direct-need rows may have governance, architecture, operational or engineering-quality origins. Lack of a direct stakeholder need does not itself invalidate them.
3. **Source reference versus origin:** citing NASA, NIST, W3C or ISO as a research source does not prove that the NCVES requirement originated from that organization or standard.
4. **Populated field versus completed attribute:** a short rationale or generic verification phrase is not necessarily a measurable, applicable, owner-approved SYS-288 value.
5. **One sentence versus atomicity:** requirement atomicity must be judged by independent disposition and verification, not by sentence length or number of clauses.

## 7. Verification performed in this pass

- Re-fetched the pinned register and worksheet from the exact NCVES baseline HEAD.
- Recomputed the PH-00 candidate set from `candidate_phase_ids`: 38 rows.
- Reconciled the 12 Auditor-reviewed unmapped rows against the separate review CSV.
- Generated a 38-row, 25-column CSV matrix.
- Parsed the generated matrix back: 38 data rows, 25 fields per row, 38 unique requirement IDs.
- Confirmed that the generated matrix IDs equal the register-derived PH-00 candidate set.
- Counted substantive draft fields and preserved unresolved placeholders.
- No acceptance test, CI workflow, runtime execution, user study, stakeholder interview or Oracle test was executed.

## 8. Disposition against NCVES-AUDIT-028

### F-003 — SYS-288 requirement attributes

**Disposition: PARTIAL PROGRESS / OPEN.**  
The PH-00 subset is now measured at row and field level. The remaining 272 non-PH-00 requirements have not been independently assessed in this pass. Most mandatory PH-00 attributes remain unresolved. No owner, priority, risk, applicability or acceptance values were invented. F-003 cannot be closed.

### F-004 — stakeholder needs and requirement origins

**Disposition: PARTIAL PROGRESS / OPEN.**  
The 12-row Auditor review is reconciled with the controlled register and preliminary mapping proposals. The 26 current register links remain candidate-only; eight separate proposals remain unpromoted; four requirements have no direct current stakeholder need. The 12 stakeholder needs remain PROPOSED / NOT VALIDATED, and no representative stakeholder or Owner validation was performed. F-004 cannot be closed.

## 9. Authority, risk and next permitted work

- Requirement register: unchanged.
- Stakeholder-needs register: unchanged.
- Stakeholder traceability: unchanged.
- Contract Rev0.3.0: unchanged.
- Roadmap Rev1.2.0: unchanged.
- Owner Decision register: unchanged; no decision was answered.
- Acceptance test definitions: unchanged and NOT_EXECUTED.
- PH-00: IN_PROGRESS / NOT ACCEPTED.
- NCVES-GATE-00: OPEN / NOT ACCEPTED.
- PH-01: NOT AUTHORIZED.
- PH-09: NOT_STARTED.
- NCVES-AUDIT-028: AUDIT FAILED / OPEN; nine findings remain open.
- NCVES-AUDIT-029 F-001–F-004: independently retested by NCVES-AUDIT-030; that scoped result does not affect NCVES-AUDIT-028.

Next permitted work:
1. Extend the same source-origin and SYS-288 field assessment to the remaining 272 requirements, preserving UNKNOWN where origin is not established.
2. Prepare, but do not approve, any required Owner Decision Register reconciliation proposals; the methodology-applicability decision and the split of metric definitions from numerical targets remain owner-controlled.
3. Obtain Owner/representative-stakeholder validation of the 12 proposed needs and the candidate mapping links before promoting any stakeholder origin.
4. Continue threat-model and acceptance-test specification work only as bounded draft preparation; do not enable real-source intake or execute acceptance tests without their authorization and environment.

**No normative change, implementation, CI pass, acceptance, independent closure or Owner approval is claimed.**
