# NCGS-ENG-PKG-005 — F-022 Missing Mandatory Record Schemas

**Status:** SCHEMA IMPLEMENTATION ADDED / SEMANTIC RETEST PENDING / FINDING OPEN  
**Branch:** engineering/ncgs-rev040-audit064-remediation-20261227  
**Baseline:** 74a32985b37441f8b048079ea0ce619caba8c419  
**Normative source:** NCGS Rev0.4.0 candidate §§8, 11, 12, 17, 18 and 24.3–24.8. No normative contract text changed.

## Implemented schema artifacts
- schemas/contract-record.schema.json — contract identity, revision, spec_hash/meta_hash, lifecycle projection, canonical source and transition head.
- schemas/evidence-bundle.schema.json — immutable evidence identity, contract/revision/spec binding, requirement, method/result, actor, timestamp, source identity and immutable artifact references; automated-test evidence requires command, environment, exit code, stdout and stderr references; PASS requires exit_code=0.
- schemas/revocation-record.schema.json — target, reason, effective time, retroactive scope, issuer, supporting evidence and affected records; retroactive revocation requires rationale.
- schemas/human-review-attestation.schema.json — exact contract/revision/spec, artifact hashes, reviewed diff, human reviewer identity proof, review scope, checklist, findings, decision and timestamp.
- schemas/delegation-record.schema.json — principal/delegate, exact scope, allowed capabilities, constraints, validity interval, issuer, approval record, trusted key registry reference and signature envelope.
- schemas/transition-event.schema.json — lifecycle event identity, exact contract revision/spec, sequence, actor authority reference, timestamp, previous/event hashes and schema-enforced legal transition tuples, including INITIALIZE and TRANSITION_REJECTED semantics.
- Added positive and negative synthetic record fixtures and test_record_schemas.py. The existing CI workflow discovers the new test file through unittest discovery.

## Explicit non-claims and remaining work
- JSON Schema shape validation does not verify cryptographic signatures, trusted key custody, actor authority, event-chain hashes, append-only storage, artifact byte hashes, source custody, or human identity. Those require semantic validators and actual trust/identity infrastructure.
- The delegation schema records a key-registry reference but no trusted key registry or signature verifier is established by this package.
- Contract-record schema is a minimum schema scaffold. Complete deterministic JCS/meta_hash generation, metadata projection, lifecycle event-chain verification and index generation remain unimplemented.
- AI provenance completeness and cross-artifact exact-diff attestation matching still require semantic validation.
- Schema vocabulary or details not explicitly determined by the pinned clauses are not silently promoted to normative meaning; unresolved semantics remain OPEN/BLOCKED for Owner adjudication where necessary.
- F-022 remains OPEN until all five originally referenced schemas plus the transition-event schema are independently validated against authoritative positive/negative fixtures, semantic validators and exact source records, executed on exact SHA, and independently retested.
- All new tests and Draft 2020-12 meta-schema checks are NOT EXECUTED in CI as of this report. The latest workflow run failed before steps; this is not a test failure.

## Acceptance boundary
No contract is declared operational from schema presence alone. No lifecycle state, approval, implementation authorization, delegation authority, evidence PASS, integration, delivery or Owner acceptance is inferred. No Auditor finding is closed by Engineering.
