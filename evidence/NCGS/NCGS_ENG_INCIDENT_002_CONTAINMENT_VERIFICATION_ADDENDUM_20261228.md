# Incident 002 — containment verification addendum

**Date:** 2026-12-28  
**Related record:** NCGS_ENG_INCIDENT_002_TREE_BASE_MISMATCH_20261228.md

The recursive tree comparison is now complete.

- Exact parent commit: 76dbeaef0b4ddef971be8be1c20a0365442a4b21
- Parent tree: 655323621dcc43614e584ff6a705c74eed525aa4
- Current Engineering branch HEAD at verification: 8212d4bd2ba27187d7bcc4068d8e6b8cfdcbfb60
- Current tree: dac2279bb1ecedd8627085c16e7f609a937c800c
- Parent blob entries: 176
- Current blob entries: 179
- Missing parent blobs: 0
- Changed parent blobs: exactly 1, the Engineering finding matrix, intentionally updated for PKG-010.
- New blob paths: exactly 3:
  - contracts/NCGS/evidence/engineering/NCGS_ENG_INCIDENT_002_TREE_BASE_MISMATCH_20261228.md
  - contracts/NCGS/evidence/engineering/NCGS_ENG_PKG_010_F022_RECORD_SCHEMA_BOUNDARY_TESTS_20261228.md
  - contracts/NCGS/tests/test_record_schema_boundaries.py

All 175 other parent blob objects are unchanged; the single matrix change is the intended evidence update. The original parent blob inventory is therefore fully preserved. The Engineering branch now contains the complete prior blob set plus the three recorded additions.

**Containment:** RESTORED / VERIFIED by recursive blob inventory comparison.  
**Residual:** the transient intermediate commit remains in branch history and is documented; no main ref was changed.
