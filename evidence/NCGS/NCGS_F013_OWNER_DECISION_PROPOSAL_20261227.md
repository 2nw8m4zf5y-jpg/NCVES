# NCGS-F-013 — Owner Decision Proposal: Requirement Status Transitions

**Status:** PROPOSED / OWNER DECISION REQUIRED / NO NORMATIVE EFFECT  
**Finding:** NCGS-F-013 (HIGH / OPEN)  
**Related:** NCGS-F-039 (MEDIUM / OPEN)  
**Normative source:** §10.3, NCGS-000251–000260.

## 1. Confirmed facts
§10.3 defines seven requirement statuses: PROPOSED, APPROVED, UNDERSPECIFIED, UNKNOWN, CONFLICTED, DEPRECATED and WITHDRAWN. §10.3 also requires requirement status to remain separate from implementation status. §8.2 defines implementation and verification states separately.

The source does not define a complete allowed requirement-status transition matrix, transition guards, reopening rules, or status-history event schema. Engineering must not invent those rules.

## 2. Implemented safe portion
A Draft 2020-12 requirement-record schema now requires the seven exact §10.3 status values and separate implementation and verification fields, plus rationale, applicability, acceptance condition, source references and verification method/rationale.

No transition validator or automatic state mutation is enabled. The schema does not claim lifecycle transition conformance.

## 3. Owner decision required
Please authorize one of these approaches:
- **Option A:** define an explicit transition matrix and guards for all seven statuses, including reopening from DEPRECATED/WITHDRAWN, correction of UNKNOWN/UNDERSPECIFIED, and conflict resolution;
- **Option B:** keep status as an owner-maintained current classification with append-only history, but explicitly state that no universal transition matrix is required;
- **Option C:** provide another controlled model.

The decision must also state who may propose, approve, change and resolve each status; what evidence is required; and whether status history is append-only.

## 4. No normative change
Until Owner approval, no transition semantics are inferred and no normative NCGS text is edited. F-013 remains OPEN / PARTIALLY IMPLEMENTED.
