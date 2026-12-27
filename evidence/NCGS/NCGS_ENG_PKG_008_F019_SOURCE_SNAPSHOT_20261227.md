# NCGS-ENG-PKG-008 — F-019 Immutable Candidate Source Snapshot

**Status:** IMPLEMENTED / READ-BACK PENDING / FINDING OPEN  
**Source candidate:** 90f59b5c32bd91c0be9d9affc705083af056160e  
**Source tree:** 2da40b162456e81f3e7d347d2a0d88c44abb917a

Created an immutable source-locator snapshot manifest for the exact Researcher candidate commit. The manifest contains:
- repository, branch, exact commit SHA and tree SHA;
- recursive tree inventory of all 101 blob entries with path, mode, Git blob SHA and reported size;
- capture timestamp;
- explicit absence-claim scope limited to the exact pinned tree;
- exact tree-enumeration method and limitations (no unexecuted grep/search command is claimed);
- registry path/blob and 757-entry count;
- candidate test baseline: NOT EXECUTED;
- separate Engineering workflow-run references, clearly labeled as runs on a different branch and not candidate test evidence;
- explicit distinction between Git blob SHA and content SHA-256.

No source candidate file was modified. No file-level SHA-256 content digests were computed. The manifest is a historical snapshot, not a live branch pointer and not a normative baseline manifest under §24.6.

F-019 remains OPEN pending Independent Auditor review of scope completeness and any required per-file byte digests or search evidence. No global absence claim is made.
