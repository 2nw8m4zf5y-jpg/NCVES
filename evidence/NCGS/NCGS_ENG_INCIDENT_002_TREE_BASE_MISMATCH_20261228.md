# Engineering control incident 002 — incorrect base tree during branch write

**Classification:** ENGINEERING BRANCH CONTENT REGRESSION / DETECTED AND RESTORED  
**Date:** 2026-12-28  
**Repository:** `2nw8m4zf5y-jpg/Documents`  
**Branch:** `engineering/ncgs-rev040-audit064-remediation-20261227`

## Event

During PKG-010 publication, a Git tree was initially created using the protected `main` tree SHA instead of the exact Engineering branch parent tree SHA. Commit `ebb41c7eb151201f90f11ecd63952ba7189b6735` therefore temporarily made the Engineering branch tree omit pre-existing Engineering-branch content, although its parent remained the prior Engineering commit. The newly added test and report were present, but a subsequent attempt to read the finding matrix returned NOT_FOUND, exposing the incorrect tree base.

## Detection and containment

1. The incorrect branch tree was detected by the missing matrix read-back.
2. The exact parent commit `76dbeaef0b4ddef971be8be1c20a0365442a4b21` was fetched from GitHub.
3. Its actual tree SHA `655323621dcc43614e584ff6a705c74eed525aa4` was fetched directly from the Git commit object.
4. A recovery tree was built from that exact parent tree, reapplying the PKG-010 test blob `fa8cc96c258dd222b51bf57887cb11af32de6a9c` and report blob `c00f12879892ef77c48a1608afdd0ec2e4dec46a`.
5. Recovery commit `68a921ed08ac49d93700974569eaaf555add2e48` advanced the Engineering branch by fast-forward with expected-head protection.
6. The original matrix was fetched again, updated for NCGS-F-022, and committed as `a81d1b674ee8b8a1877a16efac09142fff04a4f9`.
7. Exact read-back verified the PKG-010 test, report and updated matrix. Their blob SHAs match the source blobs.

## Scope and impact

- No write was made to `main` during this incident.
- The Engineering branch temporarily exposed an incomplete tree between commits `ebb41c7...` and `68a921e...`; the recovery commit restored the complete parent tree plus PKG-010 files.
- The final branch tree must be treated as restored only after the current tree is compared with the parent tree plus the intended additions.
- PR #40 was not merged. No normative contract content was changed.

## Prevention

For every subsequent Git Data API write:
- fetch the exact current branch ref;
- fetch that exact commit object and use its returned tree SHA as `base_tree_sha`;
- never substitute the main tree or a remembered tree SHA;
- create the new commit with the exact current branch head as parent;
- advance with `force=false` and `expected_sha`;
- verify both the new files and representative pre-existing files after every update;
- compare recursive tree entries when a write changes an existing branch tree.

**Status:** DETECTED / RESTORED / READ-BACK PARTIAL. The relevant files and matrix were read back exactly; full recursive-tree equality is still required for complete containment verification.
