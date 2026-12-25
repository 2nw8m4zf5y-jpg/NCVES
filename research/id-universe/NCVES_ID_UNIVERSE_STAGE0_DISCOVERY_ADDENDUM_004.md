# NCVES ID Universe — Stage 0 Discovery Addendum 004

**Document ID:** NCVES-ID-STAGE0-ADD-004  
**Revision:** 0.1.0  
**Status:** DRAFT / ENGINEERING OBSERVATIONS / NO NORMATIVE EFFECT  
**Prepared:** 2026-12-25  
**Target branch:** engineering/ncves-id-universe-layered-20261225  
**Parent plan:** NCVES-PLAN-ID-001 Rev0.1.0  
**Purpose:** Refresh exact source-tree pins, preserve a complete file-level source manifest, and correct the prior source-coverage snapshot. This addendum does not freeze the ID baseline, approve namespaces, allocate production IDs, or close an audit finding.

## 1. Verified source snapshot

Three repository trees were fetched from the exact source refs below. Each Git tree response reported `truncated=false`.

| Repository | Source ref | Commit | Tree SHA | Tree entries | Blob files |
|---|---|---|---|---:|---:|
| NCVES | `engineering/ncves-audit031-remediation-20261225-v2` | `85883a9d79e9cb0f62354aae2eba9a64f1d6ddcb` | `396cfc088859237fce4ed61ff383e4887a492206` | 222 | 204 |
| Documents | `engineering/ncves-audit031-remediation-20261225-v2` | `6e447a08a9ea2c4ef19d9964a2a385812e0a5be8` | `59928bb12310a8bb84647cd47f5d432ff54f5507` | 287 | 272 |
| NAGAPLAS-EAX | `conversation-archive/bootstrap` | `e1844ae7f7352988962d1f2208380eeee13be59f` | `109ebedf90600abd61b5e8e523035ade06cf7696` | 1,031 | 1,011 |
| **Total** | | | | **1,540** | **1,487** |

The companion source-tree manifest records every blob path, repository, source ref, commit, tree SHA, blob SHA and byte size. It is a file-level provenance inventory, not an identifier occurrence scan.

## 2. EAX continuity refresh

The EAX stream `conv-20261222-uits-integration-001` is verified through EAX-NCVES-123:
- EAX-NCVES-122 is the owner message for the preceding continuation.
- EAX-NCVES-123 is the corresponding Engineer response.
- EAX-NCVES-123 links to EAX-NCVES-122 using the fetched user-record blob SHA.
- Current EAX branch head observed: `e1844ae7f7352988962d1f2208380eeee13be59f`.

The stream count is a count of archive records, not NCVES product objects. The EAX repository also contains other conversation streams and archive materials; its 1,011-file tree must not be interpreted as 1,011 NCVES IDs.

## 3. Source-branch versus working-branch distinction

The current research working branches are not the complete scan corpus:
- NCVES working branch `engineering/ncves-id-universe-layered-20261225` at `10f45ff56ac84db79d467665e5ba9c65d6af9166` has 18 tree entries / 12 blob files.
- Documents working branch `engineering/ncves-id-universe-layered-20261225` at `5cf07162509cfbc6cd27861fa7d67a1e8c111e57` has 187 tree entries / 154 blob files.

The pinned source refs contain 204 and 272 files respectively. Therefore, occurrence discovery must use the source refs and the exact per-file pins in the manifest, not assume the smaller working-branch trees are the authoritative corpus. Research artifacts are persisted on the working branches; source branches remain read-only inputs.

## 4. What is and is not established

**OBSERVED / VERIFIED:** 1,487 source files are enumerated by exact blob identity across the three pinned trees; all tree responses are non-truncated.

**NOT EXECUTED:** A full content-level identifier occurrence extraction across all 1,487 files. Tree enumeration does not reveal identifiers inside file content.

**NOT ESTABLISHED:** Complete coverage of historical branches, deleted Git objects, external systems, unindexed repositories, private records outside these repositories, or non-file data.

No new logical-object count is inferred from the file manifest. The prior 512 native-register subtotal remains provisional and limited to the seven previously identified register families. The nine document-control IDs remain partial observations, not a complete document-ID count. EAX archive records, Git object SHAs, report numbers, issue/PR/run IDs, examples, aliases and ordinary references remain separate typed classes.

## 5. Required next extraction

The next Stage 0 work package is deterministic content extraction over the pinned file manifest:
1. Scan source content without modifying source refs.
2. Record every candidate occurrence with repository, ref, commit, path, blob SHA, line/byte location, exact token and bounded context.
3. Classify occurrence type before deduplicating logical objects: CANONICAL_OBJECT, DOCUMENT_ID, REFERENCE, ALIAS, EXAMPLE, TEMPLATE, EXTERNAL_ID, GIT_OBJECT, ARCHIVE_RECORD or UNKNOWN.
4. Preserve repeated occurrences; derive unique-object counts separately.
5. Apply family-specific parsers to structured registers and record files that cannot be decoded or scanned.
6. Reconcile all candidate families and source exclusions before freezing Layer 1 membership.
7. Only then complete deterministic 25-ID Layer 1 batches. Auditor review begins only after all Layer 1 batches are complete.

## 6. Status and authority

Stage 0: IN PROGRESS.  
Layer 1: IN PROGRESS.  
L1-B001: SOURCE OCCURRENCES OBSERVED; NOT CLOSED.  
Full 1,487-file content scan: NOT EXECUTED.  
Auditor: NOT STARTED.  
Production UITS allocation: DISABLED.  
Owner baseline decision: PENDING.

**Verdict: CONDITIONAL.** Continue source extraction and classification. Do not freeze the baseline, start Layer 2, change protected or accepted normative documents, migrate native IDs, or activate production allocation.
