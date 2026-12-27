# NCGS-F-014 — Owner Decision Proposal: NCGS Self-Conformance Remediation

**Status:** PROPOSED / OWNER DECISION REQUIRED / NO NORMATIVE EFFECT  
**Finding:** NCGS-F-014 (HIGH / OPEN)  
**Candidate:** NCGS Rev0.4.0 ID Normalized Draft  
**Source:** NCGS §9 (NCGS-000212–000230); Researcher Group09 deep-cycle evidence; AUDIT-064 final adjudication.

## 1. Confirmed gap

The independent research evidence identifies these missing or incomplete elements in the exact candidate:
- no dedicated assumptions/preconditions section or explicit NOT_APPLICABLE rationale (NCGS-000218);
- no complete requirement-record structure demonstrating normative strength, rationale, applicability and acceptance condition (NCGS-000219);
- no dedicated interfaces/ownership section or explicit NOT_APPLICABLE rationale (NCGS-000220);
- invariants exist, but explicit postconditions are only partially demonstrated (NCGS-000221);
- no coherent failure-semantics section covering rejection, rollback, recovery and observability, or explicit NOT_APPLICABLE rationale (NCGS-000222).

This proposal does not rely on the candidate's existing §9 checklist as evidence that the candidate itself satisfies the checklist.

## 2. Normative boundary

Adding or materially changing normative contract text is not an Engineering-only correction. No normative text is changed by this proposal. The existing §9 obligations remain unchanged.

## 3. Proposed amendment approach

Owner may authorize a controlled candidate-only amendment that adds a dedicated NCGS self-conformance profile, with:
1. assumptions and preconditions relevant to the NCGS governance process;
2. a structured requirement-record schema/table carrying ID, strength, rationale, applicability and acceptance condition;
3. interfaces and ownership for Owner, Engineering Assistant, Independent Auditor, repository, CI and evidence custody, without granting new authority;
4. explicit postconditions for each lifecycle/engineering gate;
5. failure semantics for missing source, unresolved authority, invalid schema, failed CI, failed transition, stale evidence, unavailable oracle, rejected approval and incomplete handoff;
6. exact NOT_APPLICABLE rationales only where the scope genuinely excludes a required element;
7. a traceability matrix mapping every required §9 item to exact candidate section/record and evidence.

## 4. Options

**Option A — Dedicated self-conformance section:** add a controlled section to the candidate containing the missing NCGS-specific material and a full 16-item mapping. Lowest migration impact; may repeat existing material but can link to canonical clauses.

**Option B — Reorganize the candidate into the §9 structure:** higher impact and potential identifier/source-locator churn; requires full 757-ID preview/source locator regression and compatibility review.

**Option C — Explicitly mark selected sections NOT_APPLICABLE:** only where an evidence-backed scope rationale exists. This cannot be used to waive assumptions, interfaces, postconditions or failure semantics that are actually relevant to NCGS.

## 5. Engineering recommendation

Option A is the smallest controlled candidate amendment, provided it links to existing authoritative clauses rather than duplicating them and does not expand any role's authority. It must include the complete 16-item self-conformance mapping and structured requirement metadata.

## 6. Required Owner decision

Owner must explicitly select an option or provide another direction and authorize the exact candidate-only normative amendment scope. Until then:
- F-014 remains OPEN / BLOCKED FOR NORMATIVE EDIT;
- no normative Markdown is changed;
- Engineering may continue non-normative validators, templates, tests and evidence;
- Independent Auditor retains authority to retest and determine whether the finding is resolved.
