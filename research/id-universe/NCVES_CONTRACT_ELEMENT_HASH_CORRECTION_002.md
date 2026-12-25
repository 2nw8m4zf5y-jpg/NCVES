# NCVES Contract Element ID Hash Correction — 002

Status: ENGINEERING CORRECTION / SELF-CHECKS PASS / UITS SCHEMA VALIDATION NOT YET EXECUTED / AUDITOR NOT STARTED.

The previous candidate generator reversed the SHA-256 initial hash words and round constants. The Rev0.1.0 and Rev0.1.1 candidate artifacts are preserved unchanged as historical failed candidates and are superseded by this Rev0.1.2 rebuild. No native ID or UITS candidate ID was renumbered or reused.

## Corrected generation

- SHA-256 standard test vector abc: PASS.
- Structural elements: 656.
- Requirement definitions: 245/245.
- Native identities and UITS TEST candidates: 656 each.
- NOT_REVIEWED mappings: 656.
- Parent relationships: 655.
- Revision bindings: 656.
- Hash-chained events: 656.
- Native identity digest checks: PASS (656/656).
- Parent relationship endpoint checks: PASS (655/655).
- Event chain/hash checks: PASS (656/656).
- All native requirement IDs NCVES-SYS-001 through NCVES-SYS-245 present: PASS.

Source: 2nw8m4zf5y-jpg/NCVES/specifications/NCVES_UNIVERSAL_SYSTEM_CONTRACT_Rev0.1.0.md
Source commit: 3d03671ab2eb806ce34ef7753167b12e6819cd3d
Source blob SHA: 120407d9cd749348f0de242bd045beba831f4d7b

The bundle remains a non-production TEST candidate export. Mapping reviews remain pending; independent review, UITS schema/semantic validation, SQLite import, production activation, source write-back and runtime consumption have not occurred.
