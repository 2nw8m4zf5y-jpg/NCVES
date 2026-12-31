# NCVES FND-003 — B10 Candidate Work-Item Mapping Review

**Artifact ID:** NCVES-FND003-B10-MAPPING-REVIEW-001  
**Revision:** Rev0.1.0 DRAFT  
**Date:** 2026-12-31  
**Finding:** NCVES-ENG-RESEARCH-FND-003  
**Status:** B10 TITLE-LEVEL CANDIDATE MAPPING REVIEW COMPLETE / SEMANTIC ACCEPTANCE OPEN  
**Normative effect:** NONE  
**Scope:** SYS-098…SYS-119; all eight candidate WI assignments in the live Requirements Register (176 pairs).

## 1. Purpose and boundary

This package reviews every candidate WI assignment for B10 at title level. The original B10 research and its source-provenance addendum remain immutable. No candidate mapping is accepted, rejected, removed, promoted or rewritten. No gate disposition or semantic sufficiency is inferred.

## 2. Verified source baseline

- NCVES working branch before B09: `f3a91f02db41932189b8c7c93af2a599feec841d`; after B09 package + manifest: `8436de6382ef6a0714067d2653b9f30c423a08e8`.
- Documents working branch before B09: `4d3ba6a6d0ee21cfedb65c623774f4d88c65f380`; after B09 package + manifest: `f220b41f00bde78964204a697b115099b00b1413`.
- System Contract Rev0.3.0: blob `e6a0bf2f11ac32467db93595202566b9e96cc575`.
- Requirements Register Rev0.1.0 DRAFT: blob `48ba9c818ce27ba001fef303e790782f726b39fe`.
- Current Roadmap Rev1.2.0: blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`.
- Historical Roadmap Rev1.0.0 pinned by original B10: blob `e908783993bedc1ef781f1721a6b0d036ea9d4ab`.
- Original B10 report: blob `5cadabbb63589a455ade40661bf2fbe55417731d`.
- Original B10 evidence matrix: blob `a2490719c637ced95f7fbaca5333292cfb2c525b`.

The live register contains 22 rows SYS-098…SYS-119. Each row repeats the same eight candidate WIs and two candidate gates. All eight candidate WI IDs resolve in Roadmap Rev1.2.0; their exact titles were inspected. The original B10 pins Roadmap Rev1.0.0, which is preserved as the historical research baseline. Current title resolution does not rewrite or backdate the original source.

## 3. Candidate WI title baseline

| Candidate WI | Roadmap Rev1.2.0 title |
|---|---|
| `RM-NCVES-PH-07-WI-001` | Define versioned extension interfaces |
| `RM-NCVES-PH-07-WI-002` | Define domain method packs and their capability manifests |
| `RM-NCVES-PH-07-WI-003` | Define parser, extractor, classifier, graph, and analysis adapters |
| `RM-NCVES-PH-07-WI-005` | Define extension conformance tests and version lifecycle |
| `RM-NCVES-PH-08-WI-001` | Define research question and claim acceptance criteria |
| `RM-NCVES-PH-08-WI-003` | Define deterministic, reference, property-based, metamorphic, differential, expert-rubric, and human-review methods where appropriate |
| `RM-NCVES-PH-08-WI-005` | Define ambiguity, broken-problem, missing-source, and invalid-ground-truth handling |
| `RM-NCVES-PH-08-WI-006` | Calibrate automated assessments against qualified human review where the domain requires it |

## 4. Title-level results

| Classification | Pair count |
|---|---:|
| DIRECT_TITLE_ALIGNMENT | 18 |
| PARTIAL_TITLE_ALIGNMENT | 92 |
| NO_DIRECT_TITLE_SIGNAL | 66 |
| **Total** | **176** |

The matrix contains one record per requirement/WI pair. “Direct” is a title signal only; it does not prove that the WI is sufficient to satisfy the requirement. “Partial” identifies adjacent/supporting title scope. “No direct title signal” means no clear textual alignment in the WI title.

## 5. Material observations

1. **Repeated candidate set:** all 22 requirements repeat the same eight WI IDs. This is section-level fan-out, not demonstrated row-specific allocation.
2. **PH-07 scope:** extension interfaces, method packs, adapters, conformance tests and version lifecycle are relevant to method execution and extension governance. Their titles do not directly cover every method-selection, AI provenance, evaluation and adversarial-reasoning requirement.
3. **PH-08 scope:** research-question/claim criteria, evaluation methods, ambiguity/missing-source handling and human calibration provide the strongest title signals for research validity and evaluation. They do not by themselves define all execution metadata, access control, immutable conclusion history or model/provider provenance.
4. **Gate fan-out:** GATE-06 and GATE-08 repeat across all 22 rows. Their per-requirement applicability is not established by title review.
5. **Change control:** all 22 register rows retain `PENDING_CHANGE_CONTROL_RECORD`; no mapping-history update is made here.

## 6. Required follow-up

- Perform semantic allocation of each requirement to necessary/sufficient/overlapping/irrelevant WIs.
- Review gate applicability independently from WI title alignment.
- Reconcile original B10 Roadmap Rev1.0.0 baseline against current Rev1.2.0 without altering historical research.
- Resolve row-level change-history gaps through authorized configuration control.
- Preserve all candidate mappings until Owner/Auditor disposition.

## 7. Acceptance boundary

- 22 requirements reviewed.
- 8 candidate WIs per requirement; 176 title-level pairs reviewed.
- No semantic acceptance, final mapping, gate disposition, register mutation, normative change or implementation claim.
- FND-003 remains OPEN.

**End of B10 Candidate Work-Item Mapping Review Rev0.1.0 DRAFT.**
