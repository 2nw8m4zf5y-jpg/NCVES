# NCVES PH-00 Layer00 — Sync Manifest 041 Addendum 089

**Date:** 2026-12-30
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226
**Status:** B06 ARTIFACT IDENTITY CORRECTION PUBLISHED / EXACT DUAL-REPOSITORY READ-BACK VERIFIED
**Normative effect:** NONE
**Supersedes:** Sync Manifest 041 Addendum 088 only for B06 report identity and current finding/index state. Earlier artifacts remain immutable.

## 1. Repository commit identities

- B06 correction commit: NCVES aec0ae692406c3433c508cf30f27840044c8b39c; Documents cda6a5a40e82d998daf1452651f32a2e686306e5.
- Retest-status commit: NCVES e915abd5247473c6970c770d3db6a889aa224cc4; Documents c6a9fa091dbd82ba79a51e1d667c16eebd0a9045.
- Active-index/session checkpoint commit: NCVES 0264056181427a826299445387556410be89bce6; Documents 007c3346add222e3348b10e3f5c33a77eab2749c.
- Current branch heads at manifest preparation: NCVES 0264056181427a826299445387556410be89bce6; Documents 007c3346add222e3348b10e3f5c33a77eab2749c.

## 2. Corrected active artifacts

| NCVES path | Documents path | Shared Git blob SHA |
|---|---|---|
| research/PH00/NCVES_PH00_RESEARCH_BATCH_06_SYS049_SYS062_Rev0.2.1_DRAFT.md | ncves отчеты/исследования/PH00/NCVES_PH00_RESEARCH_BATCH_06_SYS049_SYS062_Rev0.2.1_DRAFT.md | 93fd972e6f3871a3e762a2135f37f64f47aa08ac |
| research/PH00/NCVES_PH00_RESEARCH_FINDING_REGISTER_Rev0.2.3_DRAFT.csv | ncves отчеты/исследования/PH00/NCVES_PH00_RESEARCH_FINDING_REGISTER_Rev0.2.3_DRAFT.csv | e3f59c4b69899ab2baeac9c7a2603605fa3f9479 |
| research/PH00/NCVES_PH00_RESEARCH_BATCH_06_ARTIFACT_IDENTITY_CORRECTION_ADDENDUM_001.md | ncves отчеты/исследования/PH00/NCVES_PH00_RESEARCH_BATCH_06_ARTIFACT_IDENTITY_CORRECTION_ADDENDUM_001.md | 319d2ded071d29963a649c44e1eac62e8727e270 |
| research/PH00/NCVES_PH00_RESEARCH_REVIEW_SYS035_SYS050_CORRECTION_ADDENDUM_002.md | ncves отчеты/исследования/PH00/NCVES_PH00_RESEARCH_REVIEW_SYS035_SYS050_CORRECTION_ADDENDUM_002.md | 3c4a1365c0f52e79164d8055da8d39483673d42f |
| research/PH00/NCVES_PH00_RESEARCH_REVIEW_SYS035_SYS050_INDEX_004.md | ncves отчеты/исследования/PH00/NCVES_PH00_RESEARCH_REVIEW_SYS035_SYS050_INDEX_004.md | e222f62d5d0ef0d55572a2d9b2f268a027642cfb |
| research/PH00/NCVES_PH00_RESEARCH_FND010_RETEST_STATUS_ADDENDUM_001.md | ncves отчеты/исследования/PH00/NCVES_PH00_RESEARCH_FND010_RETEST_STATUS_ADDENDUM_001.md | 2430ba2c8f37fcc42c260fd3dc9f5028a35f852c |
| research/PH00/NCVES_PH00_LAYER00_SESSION_LOG_041_ADDENDUM_091.md | ncves отчеты/исследования/PH00/NCVES_PH00_LAYER00_SESSION_LOG_041_ADDENDUM_091.md | ed6e55ced813e24a2db22d12b225abdf25a03f16 |
| research/PH00/NCVES_PH00_SESSION_EVENT_JOURNAL_20261230_SESSION_01_ADDENDUM_048.md | ncves отчеты/исследования/PH00/NCVES_PH00_SESSION_EVENT_JOURNAL_20261230_SESSION_01_ADDENDUM_048.md | 92d983712f78633eccb2232d8ca141baf0624f59 |

## 3. Explicitly disavowed historical artifact

The path research/PH00/NCVES_PH00_RESEARCH_BATCH_06_SYS049_SYS062_Rev0.2.0_DRAFT.md, blob SHA 7213a0eda86d494abe04f8b0d709deb02874e1af, contains the B05/B06 review report for SYS-035…SYS-050. It is not a B06 report. It remains immutable and is marked SUPERSEDED / DO NOT RELY in Active Evidence Index 004.

Correct B06 report Rev0.2.1 was generated from original B06 Rev0.1.0 blob 86a76c3869a8cedd0d8316cd4b202e3e7b52ebbd.

## 4. Read-back result

All eight correction artifacts above were fetched from both repositories after publication. For each artifact:
- NCVES blob SHA equals the expected SHA.
- Documents blob SHA equals the same expected SHA.
- Full content is byte-identical across repositories.

Active Evidence Index 004, Session Log Addendum 091 and Event Journal Addendum 048 were also fetched back from both repositories with exact SHA and content matches. The manifest itself is published as a separate final commit and verified independently.

## 5. Finding and authority state

FND-010 is RETESTED: mislabelled Rev0.2.0 fails title/scope identity check; correct Rev0.2.1 passes; index disavowal and dual-repository read-back pass. Independent review remains pending. FND-006 and FND-008 remain RETESTED; independent review remains pending. Other findings remain as listed in Finding Register Rev0.2.3.

B06 remains DRAFT / NOT ACCEPTED / NOT AUDITED / NOT TESTED. FND-008 acceptance tests remain NOT EXECUTED. No main/protected branch, merge, product test, real-source ingestion, Owner acceptance or normative baseline was changed.

**End of Sync Manifest 041 Addendum 089.**
