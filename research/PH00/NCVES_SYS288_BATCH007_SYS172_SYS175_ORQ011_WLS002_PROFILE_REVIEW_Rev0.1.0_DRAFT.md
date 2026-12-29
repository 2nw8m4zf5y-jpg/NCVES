# WLS-002 Synthetic Profile Example — Static Review

**Artifact ID:** NCVES-RES-SYS288-B007-ORQ011-WLS002-PROFILE-REVIEW-001  
**Revision:** Rev0.1.0 DRAFT  
**Status:** PROFILE EXAMPLE / NOT EXECUTABLE / NOT ACCEPTED  
**Normative effect:** NONE  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Scope and source basis

Prepared a bounded synthetic parameter example for WLS-002, Source Ingestion and Parsing Burst, using scenario matrix Rev0.2.0 and Dataset/Profile Specification Rev0.3.0. Run Manifest Schema Rev0.5.0 is used for field identity and execution-state separation.

## 2. Profile design

- Four synthetic source fixtures use exact byte sizes and a declared format mix.
- Five source revisions are counted and a linear, acyclic revision policy is explicit.
- Two concurrent workers, two concurrent writes, queue capacity two and four queued jobs form an illustrative queue-saturation input.
- A deterministic synthetic parse failure is attached to one exact source fixture with a fault ID, precondition, injection point and fixture-level expected result.
- One retry attempt is represented as an input; retry timing and terminal runtime outcome remain unapproved/UNKNOWN.
- A cancellation request input is represented at queue capacity; runtime cancellation semantics remain UNKNOWN.
- Session ownership and source-job isolation declarations are explicit; these are profile declarations, not runtime verification.

## 3. Static consistency

Counts reconcile: four source artifacts, five source revisions, four sections, eight items, 17 typed relations; relation-type counts sum to 17. Source-format counts sum to four. Source byte-size entries match the four source fixtures. All counts are non-negative integers.

The profile does not embed parameter_manifest_sha256. Detached digest remains NOT_CALCULATED in the readiness matrix. Generator specification revision and exact Git blob SHA are pinned to Rev0.3.0.

## 4. Blockers and non-claims

Generator implementation NOT_AVAILABLE; PRNG NOT_SELECTED; serialization implementation NOT_AVAILABLE; fixture catalogue NOT_AVAILABLE; resource budgets NOT_APPROVED; detached digest NOT_CALCULATED; dataset NOT_GENERATED; benchmark NOT_EXECUTED.

Retry/backoff semantics and cancellation runtime outcomes remain UNKNOWN. No throughput, latency, queue behavior, adapter reliability, production source mix or architecture conclusion is established.

**Verdict:** ILLUSTRATIVE WLS-002 PROFILE DRAFT PREPARED; NOT EXECUTABLE, NOT ACCEPTED AND NOT MEASURED.

**End of review.**