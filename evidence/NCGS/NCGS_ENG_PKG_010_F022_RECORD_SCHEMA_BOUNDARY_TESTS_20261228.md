# NCGS Engineering PKG-010 — F-022 record-schema boundary tests

**Date:** 2026-12-28  
**Finding:** NCGS-F-022  
**Mode:** Engineering remediation; non-normative test-only addition  
**Status:** IMPLEMENTED / NOT EXECUTED / INDEPENDENT RETEST PENDING

## Baseline and authority

- Repository: `2nw8m4zf5y-jpg/Documents`
- Branch: `engineering/ncgs-rev040-audit064-remediation-20261227`
- Parent candidate HEAD: `76dbeaef0b4ddef971be8be1c20a0365442a4b21`
- Scope: existing nine record schemas and their committed positive fixtures.
- No normative contract text, schema behavior, Owner Decision Register, Researcher artifact, Auditor artifact, protected branch, or lifecycle authority was changed.

## Investigation

The existing `test_record_schemas.py` validates the nine positive fixtures, the committed negative fixture set, and four focused boundary cases. The schemas themselves explicitly defer cryptographic, identity, authority, custody, and chain-integrity questions to semantic/external verification. Those deferred questions cannot be safely filled by inventing hash canonicalization, trusted-key policy, actor authority, or event-chain rules.

PKG-010 therefore adds only adversarial tests for behavior already declared by the current schemas. It does not claim to implement semantic verification.

## Change

Added `contracts/NCGS/tests/test_record_schema_boundaries.py` with nine tests covering:

1. Exact coverage of the nine record schemas represented by the positive fixture set.
2. Rejection of unknown top-level properties by every record schema.
3. Rejection of malformed declared hash fields.
4. Rejection of malformed evidence artifact SHA-256 values.
5. Automated-test PASS with nonzero exit code.
6. Retroactive revocation without rationale.
7. Duplicate artifact hashes in a human-review attestation.
8. Non-human reviewer type in a human-review attestation.
9. Transition initialization sequence and predecessor-hash constraints.

These are schema-level tests only. They do not prove that supplied digests match artifact bytes, that a signature is cryptographically valid, that an actor is authorized, that an event chain is complete, or that immutable custody exists.

## Verification and evidence

- Source inspection: existing schemas and fixtures were fetched from the exact parent branch.
- Implementation: test file added to the Engineering branch.
- Execution: **NOT EXECUTED**. The previously observed GitHub Actions runner-allocation blocker remains unresolved. No local Python execution environment was used in this package.
- CI: NOT VERIFIED.
- Independent Auditor: NOT RETESTED.
- Finding closure: NOT CLAIMED.

## Residual blockers

F-022 remains OPEN. Semantic verification still requires separately specified and authorized rules for:
- trusted actor/key identity and authority;
- signature algorithms, key rotation/revocation and verification;
- canonical event-hash serialization and chain continuity;
- artifact byte retrieval and digest recomputation;
- exact source/applicability binding;
- append-only custody and tamper evidence.

Relevant Owner decisions remain in the consolidated register. This package does not supersede them.

## Exit result

**PKG-010: IMPLEMENTED / NOT EXECUTED / NOT VERIFIED.**  
The tests are committed as candidate-only engineering work. No PASS or Auditor closure is claimed.
