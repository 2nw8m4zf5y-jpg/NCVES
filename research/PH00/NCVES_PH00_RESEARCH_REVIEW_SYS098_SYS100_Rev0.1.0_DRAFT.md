# NCVES PH-00 — Preliminary Research Review SYS-098…SYS-100

**Document ID:** NCVES-PH00-REVIEW-SYS098-SYS100-20261230
**Revision:** Rev0.1.0 DRAFT
**Date:** 2026-12-30
**Status:** PRELIMINARY ROW-LEVEL REVIEW / NOT ACCEPTED / NOT AUDITED / NOT TESTED
**Normative effect:** NONE
**Scope:** FND-008 Group 04 final source slice SYS-098…SYS-100 only (3 requirements).
**Working branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Purpose, authority and boundaries

This review examines only SYS-098…SYS-100 from Batch 10. Batch 10 itself spans SYS-098…SYS-119; this review does not advance to SYS-101+.

Authority and input state:
- Engineering Mandate Rev0.7.1: APPROVED / ACTIVE.
- Continuous Execution Directive Rev0.1.0: APPROVED / ACTIVE / NON-NORMATIVE.
- System Contract Rev0.3.0: DRAFT working source; no normative promotion implied.
- Requirements Register Rev0.1.0: DRAFT / candidate records only.
- Roadmap Rev1.2.0: DRAFT / OWNER REVIEW REQUIRED / non-normative.
- B10 report/matrix/session log: Rev0.1.0 DRAFT / non-normative.

Original B10 artifacts remain immutable. This review adds no approved method registry or implementation authority.

## 2. Source lineage and baseline

B10 report, evidence matrix and session log were fetched from the original NCVES and Documents B10 branches and from both current working branches. All six copies matched exact Git blob SHA:
- B10 report: 5cadabbb63589a455ade40661bf2fbe55417731d.
- B10 evidence matrix: a2490719c637ced95f7fbaca5333292cfb2c525b.
- B10 session log: 4b49ec006cbc83439b3e25717a12fec5da0213c8.

Pinned internal inputs:
- Contract Rev0.3.0: e6a0bf2f11ac32467db93595202566b9e96cc575.
- Requirements Register Rev0.1.0: 48ba9c818ce27ba001fef303e790782f726b39fe.
- Roadmap Rev1.2.0: dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7.
- Historical B10 Roadmap Rev1.0.0 baseline: e908783993bedc1ef781f1721a6b0d036ea9d4ab.

The historical baseline is preserved; candidate membership is checked separately against Rev1.2.0.

## 3. Exact declaration and candidate mapping checks

- Exact declaration equality: 3/3 between Contract Rev0.3.0 §10.1 and Requirements Register Rev0.1.0.
- Requirement IDs are unique and contiguous: SYS-098…SYS-100.
- All eight candidate WI IDs recorded in each row resolve as exact IDs in Roadmap Rev1.2.0: RM-NCVES-PH-07-WI-001, WI-002, WI-003, WI-005; RM-NCVES-PH-08-WI-001, WI-003, WI-005, WI-006.
- Both candidate gate IDs resolve exactly: NCVES-GATE-06 and NCVES-GATE-08.
- All three rows repeat the same eight candidate WIs and two candidate gates. Exact membership is verified; row-specific semantic relevance is not. No candidate mapping is promoted or rewritten.

## 4. Source verification and applicability

### S-01 — NIST AI RMF 1.0 (NIST AI 100-1)

NIST published AI RMF 1.0 on 2023-01-26. It is voluntary, rights-preserving, non-sector-specific and use-case agnostic. GOVERN, MAP, MEASURE and MANAGE provide a lifecycle risk-management structure. This is useful context for defining and selecting methods, but it does not prescribe the NCVES method schema or a selection rubric.

### S-02 — NIST AI 600-1 Generative AI Profile

NIST published the Generative AI Profile on 2024-07-26 as a companion to AI RMF 1.0. It discusses generative-AI risk, provenance, evaluation/TEVV and human oversight. It is voluntary guidance, not an NCVES method-registry specification.

### S-07 — NIST AI RMF official status page

The official NIST AI RMF page states that AI RMF 1.0 is being revised as part of the White House AI Action Plan. The exact future revision and publication date are not yet treated as an approved NCVES baseline. Review references pin AI RMF 1.0 as the version actually cited in B10 and record the current revision status separately.

B10 sources S-03…S-06 (adversarial ML taxonomy, initial public draft, HELM and search-time contamination) are not relied upon for this three-row slice. In particular, NIST SP 2400-102e2026 is an Initial Public Draft whose comment period closed 2026-12-18; it is not treated as final normative guidance.

## 5. Row-level findings

### SYS-098 — Method specification

**Exact declaration:** Each method MUST declare objective, inputs, assumptions, applicability, output schema, failure modes, required expertise, and validation strategy.

NIST AI RMF supports contextual risk mapping, measurement and governance. NIST AI 600-1 supports documenting knowledge limits, provenance, evaluation and TEVV. Neither defines an NCVES method registry schema or mandatory lifecycle.

Open gaps: canonical method identity/version, field types and constraints, UNKNOWN/NOT_APPLICABLE semantics, owner/maintainer, review/approval authority, enabled/retired lifecycle, validation independence, output schema compatibility and method deprecation/migration. The validation strategy must not rely solely on the method output being validated.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Complete and incomplete method definitions; missing/invalid field types; UNKNOWN/NOT_APPLICABLE cases; method with no validation strategy; circular validation; retired or incompatible method selection.

### SYS-099 — Justify method selection by research question and source type

**Exact declaration:** Method selection MUST be justified by the research question and source type.

NIST AI RMF MAP/MEASURE functions support context-sensitive understanding and fit-for-purpose measurement. This supports the requirement's direction but does not provide an NCVES method-selection rubric.

Open gaps: question taxonomy, source-type taxonomy, applicability scoring/decision criteria, required rationale fields, rejected alternatives, limitations, confidence/uncertainty, expertise requirements, escalation when no method fits and how method-selection changes are recorded.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Use varied research questions and source types (native structured data, scanned documents, legal clauses, statistical samples, audio, generated content). Verify the selected method and rationale change appropriately; ensure a poor-fit method is rejected or marked BLOCKED/UNKNOWN rather than silently used.

### SYS-100 — Version methods and pin them to the session

**Exact declaration:** Methods MUST be versioned and pinned to the session.

NIST AI RMF lifecycle guidance supports ongoing measurement and adaptation as methods and contexts evolve. It does not define immutable NCVES method revisions or session-binding semantics.

Open gaps: stable method ID, version syntax, content digest, immutable revision record, session binding, exact parameter/template/schema versions, concurrent update behavior, compatibility policy, migration, rollback and explicit change-impact/approval event. A mutable "latest" alias is not an adequate historical pin.

**Disposition:** CONDITIONAL / UNDERSPECIFIED.
**Proposed verification:** Start a session on method revision A, publish revision B, and prove the original session remains bound to A. Test method alias mutation, content-digest mismatch, concurrent update, incompatible schema, rollback and explicit approved migration.

## 6. Cross-row risks and interactions

1. SYS-098 defines what a method is; SYS-100 must bind that exact definition/revision to the session.
2. SYS-099 must justify selection against SYS-098 applicability and source-type declarations.
3. SYS-099 selection rationale must itself be bound to the exact method revision under SYS-100.
4. SYS-098 validation strategy must be independent enough to avoid circular self-validation.
5. The current AI RMF 1.0 revision process must not silently mutate the pinned reference used by an existing session.

## 7. Finding-register impact

- FND-003 is extended to SYS-098…SYS-100 because B10's historical baseline is Roadmap Rev1.0.0 and current candidate membership is checked against Rev1.2.0.
- FND-014 is extended to B10 because the original source list does not record per-source access dates or claim-level locators; this review source register supplements it without changing B10.
- No new finding ID is allocated. No source identity mismatch was found within the three-row slice.
- The broader B10 sources S-03…S-06 are outside this review slice; their review is not claimed.

## 8. Verification and limitations

- Exact declarations: 3/3.
- Candidate WI membership: 8/8 exact IDs resolve in Roadmap Rev1.2.0.
- Candidate gate membership: 2/2 exact IDs resolve in Roadmap Rev1.2.0.
- Source records: review sources have access dates, exact locators, authority/applicability and caveats.
- No method registry, method-selection engine, AI model evaluation, runtime, code or FND-008 acceptance test was executed.
- No Independent Audit or Owner acceptance is claimed.

## 9. Decision

**Review verdict:** 3 rows CONDITIONAL / UNDERSPECIFIED.
**Package status:** PRELIMINARY ROW-LEVEL REVIEW COMPLETE / NOT ACCEPTED / NOT AUDITED / NOT TESTED.
**Group 04 status:** PRELIMINARY ROW-LEVEL COVERAGE 25/25; acceptance and closure remain open.
**FND-008 status:** DRAFT / NOT EXECUTED.
**PH-00 status:** ENGINEERING IN PROGRESS / NOT ACCEPTED. GATE-00 OPEN. PH-01 NOT AUTHORIZED.

**End of Research Review SYS-098…SYS-100 Rev0.1.0 DRAFT.**
