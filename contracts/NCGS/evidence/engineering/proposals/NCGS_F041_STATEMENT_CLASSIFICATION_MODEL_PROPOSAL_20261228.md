# NCGS F-041 — statement classification research and test model

**Date:** 2026-12-28  
**Finding:** NCGS-F-041  
**Status:** RESEARCH COMPLETE / NON-NORMATIVE MODEL PREPARED / 24 SYNTHETIC CASES / OWNER DECISION REQUIRED / NOT ACCEPTED  
**Authority:** Engineering research only. No normative contract, accepted schema, or production validator changed.

## 1. Exact baseline and finding

- Repository: `2nw8m4zf5y-jpg/Documents`
- Branch: `engineering/ncgs-rev040-audit064-remediation-20261227`
- Baseline HEAD: `dade53c2f00e447814f862dd88e2ddb2f7dbc551`
- Candidate contract: `contracts/canonical/NCGS_Contract_Governance_Standard_Rev0.4.0_ID_NORMALIZED_DRAFT.md`
- Exact candidate blob: `5a3544cf3f10610918408ff9a04a1eabfc525657`
- Finding source: Research Findings Register row 36, finding `NCGS-F-041`; matrix row maps it to `NCGS-000049`, §2, paragraph locator.
- Exact clause: `NCGS-000049` requires each contract to identify whether a statement is normative, informative, an assumption, a hypothesis, an example or an unresolved issue, and prohibits informative text from silently becoming normative.

The clause defines the six labels but supplies no classification unit, decision criteria, annotation syntax, metadata, mixed-content precedence, contradiction handling or reproducible verification procedure. The finding is a confirmed underspecification of the inspected clause; it is not evidence that every current contract is misclassified.

## 2. Existing architecture and gap

### Existing requirement record

- Schema: `contracts/NCGS/schemas/requirement-record.schema.json`
- Blob: `0e17c481a75594ff47b1b7135a9d02c64be51476`
- Existing fields include `normative_strength`, `rationale`, `applicability`, `status`, `verification_method`, `verification_method_rationale`, `acceptance_condition`, and `source_refs`.
- Its normative-strength enum is `MUST, MUST_NOT, SHOULD, SHOULD_NOT, MAY, OPTIONAL`.
- It does not represent the six statement classes, nor metadata for assumptions, hypotheses, examples or unresolved issues.

### Contract index and record boundaries

The contract index is a contract-level metadata index, not a per-statement inventory. The requirement-record schema is a requirement-level record, not a universal annotation format for all contract prose. Reusing either as if it classified every sentence would conflate distinct scopes.

**Core design conclusion:** statement class and normative strength are separate dimensions. A normative statement has a requirement strength; the other five classes do not. A keyword occurrence alone is not a classification oracle: a quoted `MUST` in an example or explanatory paragraph does not make that passage normative. Conversely, an obligation may be expressed without a canonical keyword, which creates a review/interpretation question rather than a reliable lexical result. F-040's pending keyword-case decision must remain a linked dependency.

## 3. External research and applicability

### ISO/IEC/IEEE 29148:2018 — Requirements engineering

- Publisher: ISO / IEC / IEEE.
- Official ISO preview: https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec-ieee%3A29148%3Aed-2%3Av1%3Aen
- Official IEC catalogue: https://webstore.iec.ch/en/publication/64315
- Official IEEE summary: https://standards.ieee.org/ieee/29148/6937/
- Accessed: 2026-12-28.

The official preview defines a requirement as a statement expressing a need with constraints and conditions, and emphasizes precision and unambiguity. The official catalog describes requirements processes and information items across the life cycle. The complete paid standard was not accessed; this report does not claim clause-level conformance or reproduce inaccessible text.

The 2026 third-edition DIS is a draft under development, not treated here as an approved replacement for the 2018 edition: https://www.iso.org/standard/94091.html

### NASA Systems Engineering Handbook

- Publisher: NASA.
- Official source: https://www.nasa.gov/reference/4-0-system-design-processes/
- Appendix/checklist: https://www.nasa.gov/reference/system-engineering-handbook-appendix/
- Accessed: 2026-12-28.

NASA guidance separates requirement statements from rationale and assumptions, recommends one thought per requirement statement, and checks clarity, completeness, consistency and verifiability. It supports atomic statement granularity and separate rationale/assumption handling. NASA guidance is a reference model, not an NCGS authority.

### W3C Process and Manual of Style

- W3C Process 2023: https://www.w3.org/2023/Process-20230612/
- W3C Manual of Style: https://www.w3.org/guide/manual-of-style/
- Accessed: 2026-12-28.

W3C explicitly separates normative text from informative material and treats examples/notes as informative. Its style guidance recommends marking informative sections and keeping examples/notes from silently becoming normative. It also shows a published standards practice where conformance requirements are expressed by normative assertions and RFC 2119 terms, while explanatory examples and notes remain non-normative.

### Synthesis and limits

The sources converge on: distinguish obligation from explanation; isolate atomic requirements; capture assumptions/rationale; preserve verifiability and provenance; and make informative/example boundaries visible. They do not prescribe NCGS's exact six-class taxonomy or authorize adopting this proposal. Owner approval is still required.

## 4. Proposed six-class decision model

Classification unit: one atomic proposition at the smallest source-addressable span that preserves its meaning. A sentence is not automatically atomic.

1. **NORMATIVE** — imposes an obligation, prohibition, recommendation or permission on an identified subject within a defined scope. Must bind a requirement ID, normative strength, applicability, acceptance condition and verification method.
2. **INFORMATIVE** — describes context, rationale, definitions, observed facts or explanations without independently imposing an obligation. A normative-looking keyword quoted or discussed as text does not change this class.
3. **ASSUMPTION** — a provisional premise treated as true for a bounded scope, not established as fact. Must identify owner, validation method and review trigger. Confirmation changes the assumption's state/evidence; it does not retroactively convert the premise into a requirement.
4. **HYPOTHESIS** — a testable proposition under investigation. Must identify owner, observable prediction, test method and falsification criteria. Until tested, it is not an established fact or requirement.
5. **EXAMPLE** — an illustrative positive, negative, boundary or counterexample case. Must identify what existing requirement it demonstrates and state that the example itself creates no new normative scope. An example can illustrate a prohibited outcome without authorizing it.
6. **UNRESOLVED** — an issue, ambiguity, conflict or decision question whose classification/authority cannot yet be established. Must identify owner, exact question and decision needed. It must not be interpreted as implicit permission or obligation.

### Atomicity and mixed statements

- If a sentence, table cell, list item or paragraph contains propositions of different classes, split it into separately addressable records.
- If splitting would change meaning or the class cannot be determined from authoritative context, mark the unit UNRESOLVED and record the precise ambiguity.
- A paragraph may contain several classes; paragraph-level classification is insufficient where the content is mixed.
- A single statement record has exactly one primary class. Do not invent a seventh `MIXED` class. Mixed is a diagnostic requiring split or unresolved disposition.

### Precedence and conflict handling

1. Exact approved source/owner decision and requirement identity outrank an informal keyword scan.
2. A normative requirement remains authoritative only within its explicit scope and approved revision.
3. Informative prose, assumptions, hypotheses and examples cannot create, amend, waive or override a normative requirement.
4. Conflicting approved requirements remain CONFLICTED under the existing governance process; a classifier cannot resolve the conflict.
5. Missing authority, ambiguous scope, or pending F-040 keyword interpretation remains UNRESOLVED; do not infer a requirement from prose style alone.

## 5. Proposed annotation and metadata

A non-normative sidecar record is proposed, one record per atomic statement. It binds the contract ID/revision, source locator, exact statement text, class, rationale, review status and reviewer role.

Class-specific metadata:
- NORMATIVE: requirement ID, strength, applicability, acceptance condition, verification method.
- INFORMATIVE: source/provenance references where a factual claim depends on external evidence.
- ASSUMPTION: accountable owner, validation method, review trigger.
- HYPOTHESIS: owner, observable prediction, test method, falsification criteria.
- EXAMPLE: role (positive/negative/boundary/counterexample), requirement(s) demonstrated, explicit non-normative notice.
- UNRESOLVED: issue owner, open question, required decision.

Proposed schema file: `contracts/NCGS/evidence/engineering/proposals/f041-statement-classification-record.schema.json`. It is a research proposal only; it is not referenced by production schemas or CI.

The schema enforces shape and class-specific required fields. A separate semantic validator would still be needed for unique IDs, source-locator binding, link resolution, class leakage, exact revision binding and mixed-content detection. JSON Schema alone cannot determine the semantic class of arbitrary natural-language prose.

## 6. Synthetic test model

Catalogue: `contracts/NCGS/evidence/engineering/proposals/f041-classification-test-catalogue.json`.

24 synthetic cases cover:
- all six classes;
- explicit and implicit obligations;
- keyword mentions and quoted MUST language;
- examples that appear to contradict a rule;
- lowercase modal ambiguity linked to F-040;
- mixed requirement/assumption, requirement/rationale, and assumption/hypothesis spans;
- conflicting and authority-unknown statements;
- table-cell granularity;
- evidence/status statements about assumptions.

Each case carries an Engineering expected class and rationale. These are a proposed oracle, not independent reviewer results. The catalogue explicitly identifies its oracle as not independently adjudicated.

### Executed prototype checks

A deterministic in-session harness checked:
- 24/24 case IDs unique;
- all six expected classes represented;
- all normative cases have a strength;
- all non-normative cases have no normative strength;
- all split-required cases are explicitly flagged;
- no case silently introduces an unrecognized seventh class.

Result: **24/24 catalogue integrity checks PASS in the in-session harness**.

This verifies the synthetic test catalogue's internal consistency only. It does not establish semantic classification accuracy, independent reviewer agreement, production schema validation, or repository Python/CI test execution. No Python or CI tests were executed.

## 7. Adversarial test obligations for a later executable validator

The next implementation candidate should add, at minimum:
- reject missing/duplicate statement IDs;
- reject dangling related-statement and requirement references;
- reject normative records without all required normative metadata;
- reject normative-strength fields on non-normative records;
- reject assumptions without owner, validation method and review trigger;
- reject hypotheses without falsification criteria;
- reject examples without demonstrated requirement references and non-normative notice;
- reject unresolved issues without an owner and explicit decision question;
- flag mixed-class spans for split;
- flag unsupported factual assertions with missing provenance;
- never classify by keyword matching alone;
- never let an example, assumption or hypothesis supersede an approved requirement;
- preserve F-040 as an unresolved dependency for case treatment involving lowercase modal keywords.

A human-reviewed gold set with at least two independent reviewers, disagreement adjudication and a held-out challenge set is required before claiming classification consistency.

## 8. Owner decision ODR-035

Owner approval is requested for:
1. adopting the six-class model as the intended interpretation of `NCGS-000049`;
2. defining the atomic classification unit and mixed-content split/unresolved rule;
3. accepting the proposed class-specific metadata and sidecar annotation model;
4. adopting the precedence/conflict rules;
5. deciding whether a later production schema/validator is authorized and which artifacts are canonical;
6. deciding whether existing contracts are to be classified retroactively or only prospectively;
7. approving a human-reviewed gold set and acceptance threshold for inter-reviewer consistency.

**Engineering recommendation:** approve the conceptual separation of statement class and normative strength, atomic statement granularity, and explicit unresolved handling. Keep the sidecar schema provisional until its integration impact and owner authority are confirmed.

## 9. Impact analysis and exclusions

- Contract §2 / `NCGS-000049`: affected directly; no text changed.
- Requirement record schema: inspected; no text changed.
- Contract record/index schemas: remain contract-level metadata; no text changed.
- Template §9: potential future annotation point; no text changed.
- Registry: structural IDs unchanged.
- Production validator/tests/CI: unchanged; proposal is not wired into CI.
- Rev0.3.2 and Frozen Master Test Register: untouched.
- Main branch, merges and releases: untouched.

## 10. Finding disposition

- F-041: RESEARCH COMPLETE / MODEL PROPOSAL PREPARED / OWNER DECISION REQUIRED / OPEN.
- Prototype catalogue integrity: 24/24 PASS in the in-session harness.
- Semantic accuracy: NOT VERIFIED independently.
- Production schema validation: NOT EXECUTED.
- CI: NOT EXECUTED.
- Normative amendment: NOT MADE.
- Independent Auditor retest: PENDING.
- Owner acceptance: PENDING.

No claim is made that F-041 is fixed or closed.
