# NCVES-INC-001 — Owner-Authorized Revert Correction 001

**Date:** 2027-01-01
**Incident:** NCVES-INC-001
**Authorization:** Explicit Owner approval received in the current conversation: “Да разрешаю!”
**Action:** Revert the two accidental main-branch file additions by creating new forward commits that restore each exact parent tree. No force-push, reset, history rewrite or unrelated file change.

## 1. NCVES repository
- Branch: main
- Incident commit: 0b03d828dcdff9da40116560bb1cd3ed1ae35444
- Incident parent: 430b6a4ad20bb5e990ad6a60820d21c0f9e1f155
- Revert commit: b380fb6ce776f5df094e1275cdeef5dfc84c9b5a
- Revert parent: incident commit above
- Restored parent tree: b66743add3f261ab660706bfa3f4f872930818a8
- Removed path: research/PH00/NCVES_EDIT_NCVES_SYNC_MANIFEST_016_CORRECTION_001.md
- Removed blob: ce3ad43584401f117b6e5b21221ac070838697e4
- Post-revert main HEAD: b380fb6ce776f5df094e1275cdeef5dfc84c9b5a
- Read-back: target path absent; revert tree equals exact incident-parent tree.

## 2. Documents repository
- Branch: main
- Incident commit: 39fa46c4769f70eba6a74be6fc8104fd387df1c7
- Incident parent: a8ad28992b5b7cf0411b389bdfe85da43088ac9c
- Revert commit: 3963e3963a031dccd9deacf180dfe2d572087fd2
- Revert parent: incident commit above
- Restored parent tree: b9293cb6489a4b7bafa8bb78e09a2a992ac17257
- Removed path: ncves отчеты/исследования/PH00/NCVES_EDIT_NCVES_SYNC_MANIFEST_016_CORRECTION_001.md
- Removed blob: ce3ad43584401f117b6e5b21221ac070838697e4
- Post-revert main HEAD: 3963e3963a031dccd9deacf180dfe2d572087fd2
- Read-back: target path absent; revert tree equals exact incident-parent tree.

## 3. Verification and limits
- Each revert is a new commit parented by its exact incident commit.
- Both main refs were updated with force=false and expected_sha equal to the exact incident commit.
- Each revert diff contains exactly one deletion: the accidental 28-line correction file. No other path changed.
- Both post-write main refs match the revert commits; both target paths are absent.
- The correction addendum remains preserved on the authorized working branch.
- Historical incident commits remain in Git history; no history rewrite occurred.
- Incident containment is IMPLEMENTED / ENGINEERING VERIFIED. Root cause and process-control effectiveness still require Independent Auditor review. The incident is not fully CLOSED until required independent verification passes.

**End of Owner-Authorized Revert Correction 001.**
