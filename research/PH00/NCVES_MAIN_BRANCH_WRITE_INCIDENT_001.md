# NCVES Main-Branch Write Incident 001

**Incident ID:** NCVES-INC-001
**Date:** 2027-01-01
**Severity:** GOVERNANCE / NOT RATED BY SOURCE
**Status:** OPEN / OWNER DISPOSITION REQUIRED
**Affected repositories:** 2nw8m4zf5y-jpg/NCVES; 2nw8m4zf5y-jpg/Documents
**Authorized working branch:** engineering/ncves-ph00-layer00-rev050-20261226
**Default branch:** main

## 1. Incident summary

A GitHub create-file operation for the correction addendum to Sync Manifest 016 was invoked without an explicit branch argument. GitHub applied each operation to the repository default branch, main. This was an Engineer execution error and violated the NCVES rule prohibiting unapproved main/protected-branch writes.

## 2. Exact observed changes

NCVES main:
- Resulting commit: 0b03d828dcdff9da40116560bb1cd3ed1ae35444.
- Parent: 430b6a4ad20bb5e990ad6a60820d21c0f9e1f155.
- Added path: research/PH00/NCVES_EDIT_NCVES_SYNC_MANIFEST_016_CORRECTION_001.md.
- Blob: ce3ad43584401f117b6e5b21221ac070838697e4.

Documents main:
- Resulting commit: 39fa46c4769f70eba6a74be6fc8104fd387df1c7.
- Parent: a8ad28992b5b7cf0411b389bdfe85da43088ac9c.
- Added path: ncves отчеты/исследования/PH00/NCVES_EDIT_NCVES_SYNC_MANIFEST_016_CORRECTION_001.md.
- Same blob: ce3ad43584401f117b6e5b21221ac070838697e4.

GitHub compare results for both commits show exactly one added file, 28 additions, zero deletions and no other changed files. The added file bytes and blob SHA are identical across repositories.

## 3. Containment and scope

- At incident detection the authorized working refs were NCVES cce3fff01172c7b339b8ac420b2fc89ab9dc36ce and Documents ead7d6fd7815f016e4415537376bc0d8a15aa3f8.
- No product source, System Contract, Roadmap, test/Oracle register, Owner Decision Register, phase gate, release, deployment or merge was changed by these incident commits.
- No deletion, revert or force-push has been attempted. Cleanup would itself require another main-branch write and is BLOCKED pending explicit Owner authorization.
- The correction addendum is separately published to the authorized working branch with an explicit branch argument.

## 4. Root cause

The Engineer omitted the branch parameter in two create_file calls. The tool defaulted to main. The pre-action gate did not catch the missing explicit target argument; immediate post-action branch verification was not performed. This is an Engineer process failure, not a GitHub outage.

## 5. Required corrective controls

1. Every write MUST include the exact authorized branch as an explicit argument; omission is an unconditional BLOCK.
2. Before each write, read the repository default/protected refs and target branch ref.
3. After each write, re-read both refs, verify expected parent/commit, and inspect the exact changed-file list.
4. Do not clean up the two main commits until the Owner explicitly decides whether to revert/delete the correction file.
5. Independent Auditor must verify the incident evidence and confirm no other protected files changed.
6. Protocol NCVES-MCP-001 Rev0.1.1 adds MCP-GATE-13; successor mandate Rev0.7.5 proposes binding this gate.

## 6. Owner decision required

Required Owner decision: authorize or decline a specific cleanup action for the two main-branch additions. Until then, the main-branch files and commits remain untouched. No implicit approval is inferred from the original request to continue the audit.

**End of NCVES-INC-001.**
