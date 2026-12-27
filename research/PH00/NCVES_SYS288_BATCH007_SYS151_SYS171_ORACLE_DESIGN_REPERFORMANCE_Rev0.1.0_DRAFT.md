# NCVES Batch007 SYS-151–SYS-171 — Oracle Design Assurance Reperformance

**Artifact ID:** NCVES-FND008-B007-ORACLE-REPERFORMANCE-001  
**Revision:** Rev0.1.0 DRAFT / ENGINEERING RESEARCH / NOT ACCEPTED  
**Date:** 2026-12-27  
**Scope:** NCVES-SYS-151–NCVES-SYS-171  
**Normative effect:** NONE  
**Mandate:** NCVES Engineering Mandate Rev0.6.1 APPROVED / ACTIVE; blob `b85f43ef4b7309ddee9ceac15febebb325727b12`.  
**Working baseline:** NCVES branch `engineering/ncves-ph00-layer00-rev050-20261226`, HEAD `f4e3baf6801ba2b623df0f938e5507918556ea40`; Documents HEAD `bf533398b9e6f7b75c0dd539cbd077ac119889ca`.

## 1. Executive verdict

**Primary verdict: DESIGN COVERAGE VERIFIED; ORACLE INSTANTIATION NOT ESTABLISHED; EXECUTION NOT PERFORMED.**

The current 21-row acceptance/oracle matrix is structurally complete and its requirement declarations match the System Contract and Requirements Register exactly. The companion 21-row adversarial challenge is integrated row by row. These are valid design artifacts, not instantiated Oracles or test results.

A separate live-source re-performance confirms:
- Oracle Registry Schema has 19 columns and zero data rows.
- Oracle Registry Instantiation Plan explicitly says zero Oracle instances exist and claims no independent execution environment, external custodian, signing identity or trust root.
- Foundation Acceptance Tests contains 55 test rows; none directly maps to SYS-151–SYS-171.
- PH-00 Acceptance Test Protocol contains 21 rows; none directly maps to SYS-151–SYS-171.
- The PH-00 synthetic fixture set is a generic fixture pack and does not instantiate the 21 row-specific Oracles.
- No row-specific execution, expected-result evidence, independent custody or independent review result exists.

This is an instantiation/test-mapping gap, not a test failure. The system has not run these tests.

## 2. Pinned source evidence

| Source | Git blob SHA | Verified observation |
|---|---|---|
| System Contract Rev0.3.0 | `e6a0bf2f11ac32467db93595202566b9e96cc575` | Exact requirement declarations SYS-151–171. |
| Requirements Register Rev0.1.0 | `48ba9c818ce27ba001fef303e790782f726b39fe` | 310 requirement rows; exact declarations and stable IDs. |
| Acceptance/Oracle Matrix Rev0.1.3 | `b8f7c30561f317528d42035455e34d0a9ab1ae38` | 21 unique rows, 16 columns, all cells non-empty. |
| Adversarial Challenge Matrix Rev0.1.0 | `1e58f9874ceb87a45765efad68d2850b1e21511f` | 21 unique rows, 8 columns, one challenge disposition per SYS ID. |
| Adversarial Challenge Report Rev0.1.0 | `376ddd603b896cc8bc9bfee1c966fb6e70c34d97` | Design-level challenge; expressly NOT EXECUTED. |
| Oracle Registry Schema Rev0.1.0 | `12a3bd5b45b1e36d2a21077ad49bf15ff4084b30` | Header-only 19-column schema; zero instances. |
| Oracle Registry Instantiation Plan Rev0.1.0 | `b62cb7c8a92c9a58bdc7e947976bb2560f790b7e` | Explicit zero-instance state; no external execution/custody/trust root claimed. |
| Oracle and Evaluation Model Rev0.1.0 | `660ddea24f1a24ac551c3e00d968ad0772b15788` | DRAFT; defines Oracle binding and independence dimensions. |
| Foundation Acceptance Tests Rev0.1.0 | `ae4100b1cfd102d2f6bf0ac1b3d493ab42ccf075` | 55 rows; no direct test row references SYS-151–SYS-171. FND-008 is a global quality review mapped to SYS-287/288, not a behavior test for these 21 SYS requirements. |
| PH-00 Acceptance Test Protocol Rev0.1.0 | `9fa27f7bc195454c697bb77c35f79d6491cf551e` | 21 rows; no direct test row references SYS-151–SYS-171. |
| PH-00 Synthetic Acceptance Fixtures Rev0.1.0 | `5d0ad94a2dba7a489bc8d5ddbe6b90846a29a366` | Generic synthetic subject, classification, untrusted-input, common-mode and retention examples; not a 21-Oracle fixture suite. |

## 3. Structural and traceability re-performance

### 3.1 Requirement identity and exact text

- Contract Rev0.3.0 contains SYS-151–SYS-171.
- Requirements Register Rev0.1.0 contains all 310 SYS rows.
- Acceptance/Oracle Matrix Rev0.1.3 contains exactly 21 unique SYS-151–171 rows.
- Every matrix `exact_requirement_declaration` matches the Contract and Register declaration exactly: **21/21**.
- No missing, duplicate or out-of-range SYS ID was detected.

### 3.2 Adversarial integration

- Adversarial Challenge Matrix contains exactly 21 rows.
- For every SYS row, its `owner_or_external_dependency` token is reflected in the Oracle matrix preconditions/gap fields: **21/21**.
- Every `challenge_disposition` is reflected in the corresponding Oracle matrix dedicated gap: **21/21**.
- Every Oracle matrix row carries `CHALLENGE_INCORPORATED; PROPOSED_ONLY; NOT_EXECUTED`: **21/21**.

This confirms document-level integration, not the truth or execution of the proposed Oracle.

## 4. Oracle registry and test execution boundary

The Oracle Registry Schema is only a CSV header. The Instantiation Plan explicitly states that it has zero Oracle instances. Therefore no row-specific Oracle ID/version, expected-result authority/source revision, author/custodian, fixture lineage, parser/runtime dependency, execution environment, common-mode assessment record, human adjudicator, evidence record or independence status is registered.

The plan also states that no independent execution environment, external custodian, signing identity or trust root is claimed. This is consistent with the Batch007 status; no independence claim is justified.

The 55-row Foundation Acceptance Tests register and 21-row PH-00 Acceptance Test Protocol contain no direct row mapped to SYS-151–SYS-171. The 310-record FND-008 quality review is a requirement-quality review, not a substitute for row-specific behavioral test cases. The generic PH-00 synthetic fixtures do not create or bind the 21 Oracles.

## 5. Row-level Oracle authority and common-mode requirements

The companion matrix lists the expected-result authority inputs and common-mode concern for each SYS ID. The key dependencies are:

| SYS IDs | Required authority/input before execution | Critical common-mode concern |
|---|---|---|
| 151–152 | Owner risk policy; lifecycle/effectiveness policy | Gate shares risk policy store; expected graph shares persistence corruption. |
| 153–154 | Independent inventories; Owner boundary/classification/trigger | Threat model shares omissions with architecture model; gate shares approval store. |
| 155–157 | Role, identity, session and test-denominator policy | Oracle copied from enforcement implementation; omitted identity/action/session combinations. |
| 158–159 | Trusted custody root; original authorized scope and adversarial corpus | Git store can rewrite evidence and digest together; model judge shares model/provider. |
| 160–162 | Inventory scope/freshness; risk-based test policy; incident playbook and qualified review | Build graph omissions; risk-author excludes difficult tests; observer/procedure-author conflict. |
| 163–166 | Classification taxonomy; disclosure authority; approved service registry; purpose/necessity matrix | Publisher labels/classifier miss data; mutable publication refs; stale service registry; collection schema reused as expected baseline. |
| 167–168 | Retention schedule; copy/deletion/processor evidence model | Scheduler and dashboard share incomplete inventory; unknown copies cannot be disproved. |
| 169–171 | Provenance/IP authority; distribution model/legal review; deployment facts/legal review | Self-referential provenance; license scanners lack legal context; cloud region is not complete data-flow evidence. |

The full 21-row companion matrix is the controlling row-level engineering analysis for this package.

## 6. Findings

**NCVES-B007-REC-F007 — Oracle instantiation and test mapping gap.**

- Classification: `ORACLE_INSTANTIATION_AND_TEST_MAPPING_GAP`.
- Status: OPEN.
- The Oracle design and adversarial matrices are integrated, but there are zero Oracle instances and no direct row-specific test records for SYS-151–171.
- This blocks Oracle independence claims, execution and acceptance; it does not block continued design research.
- Corrective work requires approved expected-result authorities, exact source revisions, independently controlled fixtures, SUT/runner identity, execution environment, custody/trust-root evidence, common-mode analysis and qualified human adjudication.
- No Owner decision, role, threshold, WI, Gate mapping or registry instance is created by this finding.

The Oracle Registry Instantiation Plan cites `NCVES-PH00-F-007`. This report does not claim that separate finding is closed or superseded.

## 7. Next work required

1. Recover or obtain Owner-approved policy inputs for the 21 row-specific dependencies.
2. Define row-specific Oracle IDs only after expected-result authority and fixture provenance can be pinned.
3. Create separately controlled fixture sets and an explicit SUT/Oracle dependency map.
4. Establish the execution environment, independent custody, signing identity/trust root and qualified human adjudication route where required.
5. Define proposed row-specific test IDs in a non-normative research artifact first; do not silently edit or promote the current test register.
6. Only after the above, seek authorization for test implementation and execution. Record each lifecycle state separately: DESIGNED, IMPLEMENTED, EXECUTED, PASSED, FAILED, BLOCKED.

## 8. Status and non-claims

- Oracle design rows: 21/21 structurally complete and declaration-matched.
- Adversarial integration: 21/21 verified.
- Oracle registry instances: 0.
- Oracle independence: NOT ESTABLISHED.
- Row-specific test-register mapping: 0 direct cases.
- Row-specific execution: NOT EXECUTED.
- FND-008 execution: NOT EXECUTED.
- Independent Audit: NOT STARTED.
- Batch007: OPEN / INCOMPLETE_DRAFT.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN.
- PH-01: NOT AUTHORIZED.

No source Contract, Register, Roadmap, Oracle Registry Schema, test register, Owner Decision, approved Mandate, protected branch or application code was modified. No test or CI run was performed. No Owner acceptance or independent verdict is claimed.

**End of Rev0.1.0 DRAFT.**


## 9. Companion matrix identity

The row-level 21-record re-performance matrix is `research/PH00/NCVES_SYS288_BATCH007_SYS151_SYS171_ORACLE_DESIGN_REPERFORMANCE_MATRIX_Rev0.1.0_DRAFT.csv`, Git blob SHA `79bf958cb5b2652e82d776859bf60dcb00c6d83e`. It records the expected-result authority inputs, common-mode risks, unresolved prerequisites, Oracle registry status, test-register mapping status and execution disposition for every SYS-151–SYS-171 requirement.
