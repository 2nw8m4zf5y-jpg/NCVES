# NCGS-ENG-PKG-004 Addendum 001 — F-011 Graph Integrity Strengthening

**Status:** IMPLEMENTED IN CANDIDATE / RETEST PENDING / F-011 OPEN  
**Base implementation:** 717641a2cffba24a7ccaedb771dacecae5aba342  
**Addendum source head:** 327c72333d6b5af0a4e3f534e5c7ed76ed4ea473

Additional fail-closed checks added:
- parent/child links must be reciprocal at exact contract revision;
- coverage requirement IDs must match across both sides of each reciprocal link;
- duplicate references to the same exact contract revision are rejected;
- the parent hierarchy must be acyclic;
- cycle detection applies only to parent hierarchy edges, not all typed relationships.

Added negative fixtures/tests for mismatched coverage and parent hierarchy cycles. The partial SEC-001 example remains intentionally schema-invalid until authoritative §11.2 fields are available.

This addendum does not close F-011. The full authoritative index, generated metadata/event/evidence projection, dependency cycle policy and exact-SHA test execution remain outstanding. Latest CI run 52155335880 failed before steps; tests are NOT EXECUTED.
