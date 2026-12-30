# NCVES PH-00 — Preliminary Research Review SYS-148…SYS-150

**Document ID:** NCVES-PH00-REVIEW-SYS148-SYS150-20261230
**Revision:** Rev0.1.0 DRAFT
**Date:** 2026-12-30
**Status:** PRELIMINARY ROW-LEVEL REVIEW / NOT ACCEPTED / NOT AUDITED / NOT TESTED
**Normative effect:** NONE
**Scope:** FND-008 Group 06 final Batch 13 slice SYS-148…SYS-150 only (3 requirements).
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Authority, scope and ordered queue

This review examines only SYS-148…SYS-150 from Batch 13. Queue Boundary Correction 001 establishes:
- Group 06: SYS-126…SYS-150.
- Batch 12: SYS-140…SYS-147.
- Batch 13: SYS-148…SYS-159.
- The current package covers only the three Group 06 records SYS-148…SYS-150; SYS-151+ is outside this review scope.

Authority:
- Engineering Mandate Rev0.7.1: APPROVED / ACTIVE.
- Continuous Execution Directive Rev0.1.0: APPROVED / ACTIVE / NON-NORMATIVE.
- System Contract Rev0.3.0: DRAFT working source; no normative promotion.
- Requirements Register Rev0.1.0: DRAFT / candidate records only.
- Roadmap Rev1.2.0: DRAFT / OWNER REVIEW REQUIRED / non-normative.
- Original Batch 13 report, matrix and session log: Rev0.1.0 DRAFT / non-normative.
- Original Batch 13 report and bibliography remain immutable. The review source register adds exact metadata and locators; it does not rewrite or retroactively attribute review metadata to the original researcher.

## 2. Source lineage and pinned baseline

Original Batch 13 report, evidence matrix and session log were fetched from the original NCVES and Documents source branches and both current working branches. All four copies of each matched exactly:
- B13 report: 0ea1f12f92574b941a9fd2c14eae57a5480e0ce1.
- B13 evidence matrix: f9211ae4ca1657877daf4f2de473dde1737c193a.
- B13 session log: 59f124fa0e52e48a3febdd3f215a5564c377b8a4.

Original source branch: research/ncves-ph00-group13-sys148-sys159-20261224.
Original B13 branch HEAD: 982f8ef444d245223c5e0274b57e770b09a49121.

Pinned internal inputs:
- Contract Rev0.3.0: e6a0bf2f11ac32467db93595202566b9e96cc575.
- Requirements Register Rev0.1.0: 48ba9c818ce27ba001fef303e790782f726b39fe.
- Historical B13 Roadmap Rev1.0.0 baseline: e908783993bedc1ef781f1721a6b0d036ea9d4ab.
- Current mapping-check target Roadmap Rev1.2.0: dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7.

## 3. Declaration and candidate mapping checks

- Exact declaration equality: 3/3 between Contract Rev0.3.0 §13.1 and Requirements Register Rev0.1.0.
- IDs are unique and contiguous within scope: SYS-148…SYS-150.
- Each row is marked PROPOSED_CANDIDATE in the Requirements Register.
- Six exact candidate PH-11 WI IDs resolve in Roadmap Rev1.2.0:
  RM-NCVES-PH-11-WI-001…WI-006.
- Candidate Gate-10 resolves exactly.
- The same six WIs and Gate-10 are repeated across all three rows. Exact membership is verified; semantic relevance and sufficiency remain OPEN. The WI titles cover threat model/data classification, least privilege, separation of research/review/audit/owner decisions, evidence integrity/status, secrets/retention/export/deletion, and unauthorized-change/role-escalation/evidence-substitution tests. None explicitly defines the risk register, risk record schema, risk ownership/treatment fields or lifecycle risk-review process. The repeated membership therefore remains candidate-only and must not be promoted.

## 4. Source verification and applicability

### NIST SP 800-30 Rev.1 — Guide for Conducting Risk Assessments

NIST's official publication page identifies SP 800-30 Rev.1, published September 2012. Chapter 3 defines prepare, conduct, communicate and maintain steps. Section 3.2 addresses risk factors including likelihood and impact. Section 3.4 Tasks 4-1 and 4-2 require ongoing monitoring of risk factors and updating existing risk assessments based on monitoring results.

Applicability: supports risk assessment rationale, likelihood/impact analysis and maintenance for SYS-148…SYS-150.
Limitations: guidance for federal information systems and organizations; it does not define the NCVES eight-category taxonomy or a universal project risk-register schema. Its process is not itself a complete risk register.

### NIST SP 800-37 Rev.2 — Risk Management Framework for Information Systems and Organizations

NIST's official publication page identifies SP 800-37 Rev.2, published December 2018. Section 1.2 describes applicability; the RMF integrates security/privacy risk into the system development life cycle. Section 3.3 Task S-5 defines a system-level continuous-monitoring strategy. Section 3.7 covers monitoring. NIST states that control monitoring begins at the operational phase and continues through the disposal phase. Section 1 identifies risk types including program, compliance/regulatory, financial, legal, project, reputational, safety, strategic-planning, security and privacy risks.

Applicability: supports lifecycle security/privacy risk management, monitoring strategy, role/accountability concepts and risk-based decisions.
Limitations: mandatory for federal government use; non-federal organizations may use it voluntarily. Its primary focus is information security/privacy and supply-chain risk. It does not by itself establish the NCVES research-validity, licensing or human-factor taxonomy or an NCVES-specific risk-record schema.

### Source provenance

The original B13 bibliography already cites NIST SP 800-30 Rev.1 as S-01 and SP 800-37 Rev.2 as S-02, but does not record per-source access dates or claim-level section/task locators. A separate review-only source register adds the exact official metadata and locators. This does not change the original B13 bibliography or imply that the original researcher consulted the specific subsections recorded by this review.

## 5. Row-level findings

### SYS-148 — Lifecycle-wide risk register

**Declaration:** The project MUST maintain a risk register covering technical, research-validity, operational, security, privacy, legal, licensing and human-factor risks.

**Evidence:** The contract and register define the exact eight categories. NIST SP 800-30 Rev.1 supports risk assessment preparation, conduct, communication and maintenance. NIST SP 800-37 Rev.2 describes organization-wide and system-level risk management and includes several broader risk classes.

**Analysis:** The requirement is broader than security/privacy risk management. A risk assessment is not the same artifact as a maintained risk register. NIST guidance supports process and assessment concepts, but neither source defines the exact NCVES eight-category register or its record schema. The requirement itself is the authority for the listed categories.

**Open gaps:** category definitions and inclusion rules; risk ID and lifecycle state; affected asset/requirement/source; scenario and consequence; risk owner; assessment method/version; likelihood/impact rationale; treatment; trigger; residual risk; review date/event; links to incidents, defects and decisions.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

**Proposed verification:** create representative risks in all eight required categories across design, implementation, operation, change and retirement; verify no category or risk record is silently omitted and each record has an accountable owner, treatment and review history.

### SYS-149 — Material risk fields and review conditions

**Declaration:** Each material risk MUST have likelihood/impact rationale, owner, treatment, trigger, residual risk and review date or condition.

**Evidence:** NIST SP 800-30 Rev.1 addresses likelihood, impact, risk determination and ongoing maintenance. NIST SP 800-37 Rev.2 describes risk-management roles, risk tolerance, authorization and continuous monitoring.

**Analysis:** A numeric score without evidence and rationale is not auditable. The risk owner who maintains/treats a risk is not automatically the authorized official who accepts residual risk. Neither cited publication provides a ready-made NCVES schema containing every required field.

**Open gaps:** likelihood/impact scales and rationale evidence; risk-owner assignment and delegation; treatment states; trigger semantics; residual-risk calculation/rationale; review due/overdue handling; separation of risk owner from authorized acceptance authority.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

**Proposed verification:** reject records missing any mandatory field; test missing/ambiguous owners, completed treatment with no residual-risk statement, absent trigger, overdue review and attempted self-acceptance by an unauthorized risk owner.

### SYS-150 — Risk management across the lifecycle

**Declaration:** Risk management MUST continue through design, implementation, operation, change and retirement.

**Evidence:** NIST SP 800-30 Rev.1 §3.4 Tasks 4-1/4-2 covers ongoing monitoring and updating assessments. NIST SP 800-37 Rev.2 integrates security/privacy risk into the SDLC; its continuous-monitoring strategy begins in operation and continues through disposal.

**Analysis:** A one-time design or release assessment cannot establish that risk remains acceptable after architecture, provider, data, environment, threat or operating-condition changes. Retirement introduces data disposal, credential revocation, retention and residual-risk issues. The cited NIST guidance is primarily security/privacy-focused; the requirement extends to all project risk categories.

**Open gaps:** mandatory lifecycle review events; material-change definition; risk reassessment ownership; monitoring frequency; retirement/disposal checklist; treatment of risks that remain open at retirement; evidence that risk decisions are updated and preserved.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.

**Proposed verification:** trigger risk reviews at design approval, implementation changes, operational incidents, material architecture/provider/data changes and retirement; verify that affected risks are updated, unaffected risks are not blanket-invalidated, and residual risks and closure decisions remain traceable.

## 6. Cross-row risks and interactions

1. SYS-148 defines the taxonomy and population; SYS-149 defines required record fields; SYS-150 defines lifecycle update/trigger behavior. They need one coherent risk-record model without collapsing distinct responsibilities.
2. Risk owner and authorized risk-acceptance authority are different roles unless an approved governance decision explicitly permits one person to hold both with adequate controls.
3. NIST security/privacy guidance cannot substitute for explicit NCVES treatment of research-validity, licensing, legal and human-factor risks.
4. Risk scores are not decisions. Rationale, evidence, treatment, residual risk and authorized acceptance must remain visible.
5. The six PH-11 candidate WIs are relevant to security assurance generally but do not explicitly cover a project-wide risk register or its lifecycle schema. Semantic mapping remains OPEN.

## 7. Finding-register impact

- FND-003 extended to SYS-148…SYS-150: original B13 pins historical Roadmap Rev1.0.0; exact candidate membership was checked against current Roadmap Rev1.2.0. Candidate status remains unchanged; semantic relevance remains open.
- FND-014 extended to SYS-148…SYS-150: original B13 source bibliography gives NIST S-01/S-02 titles and URLs but no access dates or claim-level locators. Supplemental review source records are added; original B13 bibliography remains unchanged.
- No new finding ID was created. No Owner mapping decision is inferred.

## 8. Verification and limitations

- Exact declarations: 3/3.
- Candidate WI membership: 6/6 exact IDs resolve in Roadmap Rev1.2.0.
- Candidate gate membership: 1/1 exact ID resolves in Roadmap Rev1.2.0.
- Review matrix contains only SYS-148…SYS-150; it does not alter the original 12-row B13 matrix.
- Review source register contains pinned internal inputs/artifacts and two supplemental NIST source records with exact dates and locators.
- No risk register implementation, risk scoring engine, continuous-monitoring service, incident simulation, acceptance test or operational lifecycle trigger was executed.
- No Independent Audit or Owner acceptance is claimed.

## 9. Decision

**Review verdict:** 3 rows CONDITIONAL / UNDERSPECIFIED.
**Package status:** PRELIMINARY ROW-LEVEL REVIEW COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.
**Group 06 status:** SYS-126…SYS-150 now have preliminary row-level coverage (25/25). This is not group acceptance or closure.
**FND-008 status:** DRAFT / NOT EXECUTED.
**PH-00 status:** ENGINEERING IN PROGRESS / NOT ACCEPTED. GATE-00 OPEN. PH-01 NOT AUTHORIZED.

**End of Research Review SYS-148…SYS-150 Rev0.1.0 DRAFT.**
