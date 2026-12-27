# NCGS F-009 — Owner Decision Proposal: Contract-Index Scope and Classification

**Status:** PROPOSED / OWNER DECISION REQUIRED / NO NORMATIVE EFFECT  
**Affected finding:** F-009 (HIGH / OPEN)  
**Current index instance:** one explicit SEC-001 example only  
**Coverage inventory:** six canonical Documents contract files

## 1. Decisions required

The NCGS candidate requires a contract index with a primary subject family, applicable subject-family set, refinement-level set and derived cross_cutting value. The current entry schema now enforces primary-family membership and authoritative source location. The semantic validator enforces canonical array order and derived cross_cutting.

Only SEC-001 has an explicit classification example in the NCGS Rev0.4.0 candidate. Engineering has not inferred classifications for the remaining five contract files.

## 2. Index scope

Owner must decide:
1. Does the index include only accepted/approved canonical contracts?
2. Does it also include proposed, draft and candidate contracts?
3. If both accepted and draft revisions exist for one contract ID, are they separate index entries or one identity with revision history?
4. Is the index scoped only to Documents, or must it include all authorized repositories?

## 3. Classifications requiring Owner approval

| Contract | Current source | Decision required |
|---|---|---|
| NCGS Rev0.3.2 | Documents main, canonical baseline | Primary family, applicable families, refinement levels, cross_cutting |
| NCGS Rev0.4.0 ID Normalized Draft | Documents Research candidate branch | Whether a draft revision is indexed; if yes, approve its classification |
| ADR-006 Rev3.1 Candidate | Documents main | Primary family, applicable families, refinement levels, cross_cutting |
| AI Copilot C++20 Interop Protocol v1.2.0 | Documents main | Primary family, applicable families, refinement levels, cross_cutting |
| NAGAPLAS 120 Functions Product Contract Rev0.1 | Documents main | Primary family, applicable families, refinement levels, cross_cutting |

SEC-001 SHIELD Rev0.5 is already represented in the validation instance using the explicit NCGS example: primary SECURITY_PRIVACY_IP; applicable families PRODUCT, ARCHITECTURE, INTERFACE_PROTOCOL, DATA_PERSISTENCE, SECURITY_PRIVACY_IP, BUILD_RELEASE_DELIVERY; refinement levels L1-L4; cross_cutting true. SEC-001 remains PROPOSED / DRAFT FOR REVIEW.

## 4. Evidence and decision rules proposed

For each approved entry, require:
- exact contract ID and title;
- exact revision where available;
- exactly one primary subject family;
- non-empty unique applicable family array containing the primary family;
- non-empty unique refinement-level array;
- arrays ordered exactly as the canonical enums in the NCGS schema;
- cross_cutting derived from the approved arrays, not manually guessed;
- authoritative repository, branch and path;
- exact commit/blob SHA where available.

No family, refinement level, lifecycle state, approval status or draft inclusion is inferred from filename, repository folder or document title alone.

## 5. Safe default pending Owner decision

- Keep the SEC-001 entry as a validation example only.
- Keep the five remaining contracts in OWNER_CLASSIFICATION_REQUIRED state in the coverage register.
- Do not create placeholder family values or empty classifications.
- Do not classify NCGS Rev0.3.2 or Rev0.4.0 draft by assumption.
- Keep F-009 OPEN until the full index scope and all required classifications are approved, the index is complete, and exact-SHA tests execute successfully.
