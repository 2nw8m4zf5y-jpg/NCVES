# NCGS-AUD-2026-004 — SEC-001 Rev0.5 presence and object-boundary correction

**Disposition:** RESEARCHER CLAIM CORRECTED IN ENGINEER-OWNED ADDENDUM / REV0.5 PRESENCE VERIFIED / REVISION-ID BOUNDARY UNRESOLVED / OWNER DECISION REQUIRED  
**Candidate commit:** `90f59b5c32bd91c0be9d9affc705083af056160e`  
**Candidate contract blob:** `5a3544cf3f10610918408ff9a04e1aabfc525657`  
**Candidate registry blob:** `5e25f7b774d7ae68e5522a0fa1c7cbaa2a6d6c1b`  
**Pinned security branch commit:** `df51555670a5e249cae78a6bddcfc61f65683058`  
**Pinned security tree:** `2e200d3d2d63755a327c28d370760de4585cecd2`  
**Rev0.5 source blob:** `78f3e9fa431518e325eee61635ffa729f47b60b5`  
**Rev0.4 source blob:** `bed35709c39e8ada0d97a4884cc2bf2980b33141`  
**Researcher finding under correction:** NCGS-F-049, source blob `a00056e26ed555b29a6511999b976081cbd95a13`

## 1. Verified facts

1. The complete pinned security tree response is not truncated and contains exactly two blob entries (the Rev0.4 and Rev0.5 files).
2. The two SEC-001 files in that tree are:
   - `contracts/SEC-001_SHIELD_Rev0.4.md`, blob `bed35709c39e8ada0d97a4884cc2bf2980b33141`;
   - `contracts/SEC-001_SHIELD_Rev0.5.md`, blob `78f3e9fa431518e325eee61635ffa729f47b60b5`.
3. Candidate §26.2 source lines 1056–1058 contain:
   - line 1056: `NAGAPLAS-SEC-001 (registry identity listed by NCGS)` with marker `NCGS-000742`;
   - line 1057: `SEC-001 SHIELD Rev0.5 (latest observed proposal)` **without an ID marker**;
   - line 1058: `SEC-001 SHIELD Rev0.4 (earlier proposal, retained)` with marker `NCGS-000743`.
4. Registry entry `NCGS-000742` is a `CODE_TREE_NODE` at source line 1056, parent `NCGS-000741`, excerpt `NAGAPLAS-SEC-001 (registry identity listed by NCGS)`.
5. Registry entry `NCGS-000743` is a `CODE_TREE_NODE` at source line 1058, child of `NCGS-000742`, excerpt `SEC-001 SHIELD Rev0.4 (earlier proposal, retained)`.
6. The registry does not contain a separate row for the untagged Rev0.5 line 1057.

## 2. Correction to the Researcher claim

The statement in NCGS-F-049 that Rev0.5 is “omitted” from §26.2 is factually incorrect. Rev0.5 is present in the candidate contract tree at line 1057 and its file is present in the exact pinned security tree.

The evidence supports a narrower and materially different issue:
- Rev0.5 is represented in the text but has no explicit NCGS ID marker.
- The relationship between ID000742 (contract identity node), the untagged Rev0.5 revision line and ID000743 (Rev0.4 revision line) is not unambiguously specified.
- Whether Rev0.5 is an independently addressable revision object requiring its own ID is an Owner-controlled object-boundary and ID-allocation decision.

Accordingly, the claim “Rev0.5 is absent from the observed tree” is withdrawn by this engineer-owned correction. The possible revision-specific ID coverage gap remains unresolved pending Owner decision. The original Researcher finding and report remain immutable.

## 3. Owner decision proposal — no ID allocated

**Proposed model for Owner consideration:**
- Treat ID000741 as the SECURITY / PRIVACY / IP family node.
- Treat ID000742 as the NAGAPLAS-SEC-001 contract identity/container node.
- Treat ID000743 as the explicit revision object for SEC-001 Rev0.4.
- Decide whether SEC-001 Rev0.5 must be represented as a separate revision object beneath ID000742, with its own stable, revision-bound NCGS ID and exact source locator.

**No new ID is allocated in this addendum.** The current ID-allocation rule is itself under NCGS-F-037 / Owner decision control. If Owner determines that Rev0.5 requires a separate ID, allocation must follow an Owner-approved rule and must bind the ID to the exact Rev0.5 source revision/blob. If Owner determines that ID000742 already represents the latest revision, the normative tree and registry must state that relationship explicitly and reconcile ID000743's child semantics. Neither interpretation is silently selected here.

## 4. Acceptance criteria for this correction

1. The Independent Auditor confirms Rev0.5 presence from the exact pinned tree and candidate line 1057.
2. The Independent Auditor accepts withdrawal of the false “omitted” claim and evaluates the narrowed ID-coverage ambiguity.
3. Owner decides the object boundary and whether a revision-specific ID is required.
4. Any future ID allocation is Owner-authorized, stable, revision-bound and separately read back from the canonical candidate after approval.
5. No approval, activation, normative authority or implementation permission is inferred from repository presence.

## 5. Preservation and limits

- No Researcher source file, Auditor source file, candidate contract, registry, `main`, Rev0.3.2 or Frozen Master Test Register was modified.
- This is an engineering correction and Owner decision proposal, not a normative amendment.
- NCGS-F-049 remains a Researcher-owned record and is not closed or rewritten by Engineering.
- NCGS-AUD-2026-004 remains OPEN until Independent Auditor retest and Owner decision.

**Status:** FACTUAL MISSTATEMENT CORRECTED IN ENGINEERING EVIDENCE / OBJECT BOUNDARY BLOCKED ON OWNER / AUDITOR CLOSURE NOT CLAIMED.
