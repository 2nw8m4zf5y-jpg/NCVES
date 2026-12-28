# Correction — SYS-175 Boundary/Oracle Coverage Reassessment Rev0.1.0

**Related report blob:** `9b325fee4d176be21466ec7dc9cb8388b3f4fd79`  
**Date:** 2026-12-28  
**Status:** DRAFT / NON-NORMATIVE / NOT ACCEPTED

The report's §5 sentence stating that the 21-row Dimension-Specific Oracle Assertions file contains three assertion layers for "DIM-NEG-034 through DIM-NEG-040" is incorrect.

The exact seven vectors are:
- Six new case IDs: DIM-NEG-034, DIM-NEG-035, DIM-NEG-036, DIM-NEG-037, DIM-NEG-038 and DIM-NEG-039.
- One test-vector refinement to an existing case: EXT-NEG-009-ATOMIC-01, linked to NEG-009.

The 21 assertion rows are exactly three layers for each of these seven vectors. No DIM-NEG-040 exists in the pinned candidate set. The report's separate statement that the 21-row file is not part of the 99-row NEG-001…NEG-033 decomposition remains correct.

No coverage count, source-support conclusion, finding status or normative disposition changes. The original report remains immutable; this correction supersedes only the incorrect vector range.
