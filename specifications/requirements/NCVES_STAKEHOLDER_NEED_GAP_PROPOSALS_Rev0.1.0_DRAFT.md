# NCVES PH-00 Stakeholder Mapping Review — Preliminary Analyst Pass

**Document ID:** NCVES-TRC-PH00-001  
**Revision:** 0.1.0  
**Status:** DRAFT / INDEPENDENT REVIEW REQUIRED / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Baseline reviewed:** NCVES requirements register and stakeholder-needs register at commit `a478aa2ea66469f8ac6534ca3c38f218c8dca77f`  
**Scope:** The 12 PH-00 requirements marked `UNMAPPED_PENDING_REVIEW` at the pinned baseline.

## 1. Purpose and boundary

This review narrows the 275-row lexical candidate backlog to the 12 currently unmapped requirements whose candidate phase list includes PH-00. It is a preliminary analyst assessment, not an independent audit, owner decision, requirements approval, or controlled-register update.

The lexical TF-IDF matrix was used only to locate possible terms for inspection. Its scores were not used as semantic confidence, evidence of stakeholder intent, or a decision rule. Each disposition below is based on the exact requirement declaration and the exact stakeholder-need statement.

## 2. Disposition vocabulary

- `PROPOSED_LINKS_FOR_REVIEW`: one or more direct candidate links are proposed for independent challenge.
- `PARTIAL_LINK_AND_NEED_GAP`: some clauses have plausible need coverage, but the requirement is broader or compound and a gap is recorded.
- `NO_DIRECT_NEED_IDENTIFIED`: no current stakeholder need directly expresses the requirement. This is not a rejection of the requirement; it may derive from architecture, assurance, governance, law, contract, or risk.
- No row is `ACCEPTED`, `OWNER_ACCEPTED`, or `INDEPENDENTLY_ACCEPTED`.

## 3. Preliminary findings

| Requirement | Preliminary disposition | Candidate needs | Main finding |
|---|---|---|---|
| N​​CVES-SYS-001 | PROPOSED_LINKS_FOR_REVIEW | SN-005, SN-001 | Evidence-backed claim review and explicit scope |
| N​​CVES-SYS-013 | NO_DIRECT_NEED_IDENTIFIED | — | Append-only history is not explicit in current needs |
| N​​CVES-SYS-014 | NO_DIRECT_NEED_IDENTIFIED | — | Architecture simplicity is a design constraint |
| N​​CVES-SYS-017 | NO_DIRECT_NEED_IDENTIFIED | — | Migration/rollback needs are not directly stated |
| N​​CVES-SYS-030 | PROPOSED_LINKS_FOR_REVIEW | SN-001, SN-002, SN-003 | Session scope, progress, bounded work |
| N​​CVES-SYS-031 | PROPOSED_LINKS_FOR_REVIEW | SN-002, SN-009 | Incomplete state, uncertainty and failure visibility |
| N​​CVES-SYS-032 | PROPOSED_LINKS_FOR_REVIEW | SN-001 | Scope-change control |
| N​​CVES-SYS-033 | PROPOSED_LINKS_FOR_REVIEW | SN-002, SN-001 | Truthful completion against declared scope |
| N​​CVES-SYS-287 | NO_DIRECT_NEED_IDENTIFIED | — | Requirements quality rule; origin needs evidence |
| N​​CVES-SYS-288 | PARTIAL_LINK_AND_NEED_GAP | SN-012, SN-008 | Compound acceptance-attribute obligation; incomplete |
| N​​CVES-SYS-289 | PROPOSED_LINKS_FOR_REVIEW | SN-001, SN-003, SN-005, SN-007, SN-009 | Broad ConOps obligation with clause-level gaps |
| N​​CVES-SYS-309 | PARTIAL_LINK_AND_NEED_GAP | SN-009 | General comprehension need does not establish accessibility |

The CSV companion contains exact declarations, detailed rationale, gaps, reviewer requirements and owner actions for every row.

## 4. Important methodological correction: not every requirement must map to a stakeholder need

A universal system requirement can legitimately originate from more than one source class. The project must distinguish at least:

1. Stakeholder need or validated user outcome.
2. Legal or regulatory obligation.
3. Contractual obligation.
4. Safety, security, privacy or risk treatment.
5. Architecture or interface constraint.
6. Engineering quality / assurance rule.
7. Operational or maintainability constraint.
8. Derived system requirement whose parent rationale and derivation chain are explicit.

A requirement with no direct stakeholder link must not be deleted or forced onto the nearest-sounding need. Its actual origin must be recorded, supported by source evidence, and reviewed. Conversely, an origin label must not be invented merely to fill a blank field.

## 5. Identified stakeholder-need gap: accessibility and inclusive use

The current SN-009 need covers understanding uncertainty, stale evidence, failed operations and limitations. That is not equivalent to accessibility, assistive-technology compatibility, language coverage, or the ability of intended users to complete critical workflows.

Candidate addition for Owner consideration only:

**Candidate ID:** SN-013  
**Stakeholder:** All intended users, including users relying on accessibility features  
**Candidate need statement:** Complete critical NCVES workflows on the approved platforms in an accessible and understandable way, including when using applicable assistive technologies, language settings and error-recovery paths.  
**Rationale:** A general comprehension need does not define inclusive access or task completion.  
**Validation evidence:** Intended-user profiles; platform and assistive-technology inventory; task-based usability/accessibility evaluation; documented barriers and remediation; explicit acceptance criteria.  
**Status:** PROPOSED / NOT APPROVED.

Do not insert SN-013 into the controlled stakeholder-needs register until the Owner approves the need and its scope.

## 6. Required independent review protocol

The independent reviewer must:

- Inspect the pinned source commit and exact source documents, not rely on this report alone.
- Re-evaluate each candidate link against the full need and full requirement.
- Challenge indirect or merely thematic relationships.
- Confirm whether each multi-clause requirement needs decomposition.
- Check whether a no-link decision should instead identify a non-stakeholder origin class.
- Record reviewer identity/role, date, evidence inspected, disposition and rationale.
- Require a second qualified reviewer for security, privacy, safety, accessibility or high-consequence mappings where the approved governance model requires it.
- Leave disputed or ambiguous mappings unresolved; do not force consensus.

## 7. Gate and change-control rules

- The controlled requirements register is unchanged by this preliminary pass.
- The controlled stakeholder-needs register is unchanged.
- The lexical matrix remains a retrieval aid and is not promoted.
- SYS-288 remains NOT SATISFIED / INCOMPLETE DRAFT.
- PH-00 remains IN PROGRESS; NCVES-GATE-00 remains OPEN / NOT ACCEPTED.
- No requirement, stakeholder need, priority, risk, applicability or acceptance criterion is approved by this document.

## 8. Evidence basis and limitations

Reviewed source artifacts at `a478aa2ea66469f8ac6534ca3c38f218c8dca77f`:
- `specifications/requirements/NCVES_SYSTEM_REQUIREMENTS_REGISTER_Rev0.1.0_DRAFT.csv`
- `specifications/requirements/NCVES_STAKEHOLDER_NEEDS_Rev0.1.0_DRAFT.md`
- `specifications/traceability/NCVES_STAKEHOLDER_NEEDS_TRACEABILITY_Rev0.1.0_DRAFT.csv`
- `specifications/traceability/NCVES_STAKEHOLDER_NEEDS_LEXICAL_CANDIDATES_Rev0.1.0_DRAFT.csv`

This is a document-based analyst pass. No stakeholder interview, owner validation, independent audit, usability study, or acceptance test was executed.
