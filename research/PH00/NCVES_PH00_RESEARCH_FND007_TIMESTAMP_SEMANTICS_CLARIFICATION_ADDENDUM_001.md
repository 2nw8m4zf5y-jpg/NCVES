# NCVES PH-00 — FND-007 / SYS-036 Timestamp Semantics Clarification Addendum 001

**Artifact ID:** NCVES-PH00-RESEARCH-FND007-ADD-001
**Date:** 2026-12-31
**Status:** ENGINEERING RESEARCH CLARIFICATION / TEST VECTORS DESIGNED / NOT EXECUTED / NOT ACCEPTED
**Normative effect:** NONE
**Affected finding:** NCVES-ENG-RESEARCH-FND-007
**Affected requirement:** NCVES-SYS-036

## 1. Pinned source baseline

- System Contract Rev0.3.0: blob `e6a0bf2f11ac32467db93595202566b9e96cc575`; SYS-036 declaration includes “timestamp” among possible immutable references.
- B05 Research Batch 05 SYS-035…SYS-048 Rev0.1.0: blob `1c93207571d8097ad64c137ccd594e0aad2bcc48`.
- B05/B06 Review Matrix Rev0.2.0: blob `1b6b3d904c170ab0d70fe224e44bfa09d97ae073`.
- B05/B06 Review Source Register Rev0.2.0: blob `a0f0458db7bb12ac0fdee3eb4a57569613caf713`.
- NCVES-AUDIT-032 report: blob `be8335e700aa57d6df4e2d329989aca1c996ec78`.

The B05 report's categorical sentence that a timestamp alone is not a content-identity reference is valid when “content identity” means exact byte identity, but is too broad if read as excluding every source-issued timestamp from the Contract's possible source-revision references. The distinction below narrows the interpretation without changing the Contract.

## 2. Required identity distinctions

| Concept | Meaning | What it can establish | What it cannot establish by itself |
|---|---|---|---|
| Source-issued revision timestamp | Timestamp assigned by the publisher/custodian as part of a documented revision-identification scheme | A source-revision reference, but only where issuer, scheme, uniqueness, immutability and revision binding are evidenced | Exact captured bytes unless the source scheme explicitly binds the timestamp to those bytes |
| Retrieval/acquisition timestamp | Time at which NCVES observed or acquired a source | Observation-event timing and provenance | Publisher revision identity or byte identity |
| HTTP Last-Modified / mutable metadata timestamp | A server-provided change indicator whose semantics may be weak or mutable | A change signal under the source's documented behavior | Immutable revision identity without a source-specific guarantee |
| Unqualified timestamp | Timestamp with unknown issuer, role, uniqueness or mutation semantics | A recorded observation/claim with uncertainty | A defensible immutable revision pin |
| Content digest | Digest over a declared, exact byte representation | Identity/integrity of the captured bytes under the named algorithm | Publisher authenticity, authorship, authority or custody |

## 3. Conditional interpretation rule

A timestamp may be treated as a source-revision reference only when all of the following are established from a source-specific authoritative description or equivalent evidence:

1. The timestamp is issued or controlled by the source publisher/custodian, not merely recorded by the retriever.
2. The source defines the timestamp as a revision identifier or binds it unambiguously to a specific revision.
3. The value is unique within the declared source namespace and scope.
4. The value is immutable for that revision, or the source documents an equivalent stable guarantee.
5. The evidence records the issuer, scheme, scope, source locator and the basis for treating it as revision identity.

Even when these conditions hold, the timestamp does not automatically identify the exact bytes captured by NCVES. Where exact-byte identity is required and capture is possible, record a digest over the declared byte representation separately. Publisher revision identity and captured-byte identity are complementary dimensions.

A retrieval timestamp is always acquisition/observation metadata. It must not be substituted for a source-issued revision timestamp. A mutable HTTP metadata timestamp is only a change signal unless source-specific guarantees prove more.

## 4. Adversarial verification vectors

These are test designs, not executed product tests.

| Test ID | Input case | Expected classification | Required negative assertion |
|---|---|---|---|
| FND007-T01 | Publisher-issued timestamp; authoritative source documentation establishes unique, immutable binding to a revision | SOURCE_REVISION_REFERENCE_VALID; BYTE_IDENTITY_NOT_PROVEN unless separately bound | Do not claim exact-byte identity from timestamp alone |
| FND007-T02 | Retrieval timestamp assigned by NCVES at acquisition | OBSERVATION_METADATA_ONLY | Reject as publisher revision identity |
| FND007-T03 | HTTP Last-Modified timestamp with no immutability guarantee | CHANGE_SIGNAL_ONLY / WEAK_METADATA | Reject as immutable revision identity |
| FND007-T04 | Timestamp exists but issuer, uniqueness or semantics are unknown | UNKNOWN / NO_IMMUTABLE_REVISION_PIN_ESTABLISHED | Reject silent promotion to a source revision reference |
| FND007-T05 | No timestamp; a digest is computed over captured bytes | BYTE_IDENTITY_PINNED; SOURCE_REVISION_IDENTITY MAY REMAIN UNKNOWN | Do not infer publisher revision or authenticity from digest |
| FND007-T06 | No timestamp and no version, commit, document revision or digest | NO_IMMUTABLE_REFERENCE_ESTABLISHED | Report the identity gap; do not fabricate a pin |

## 5. Evidence and limits

- The pinned B05 source register contains NIST FIPS 180-4 and Library of Congress preservation guidance. Those sources support digest/fixity and provenance distinctions; the reviewed records do not establish a universal publisher timestamp scheme.
- No concrete publisher-issued timestamp scheme was identified in the current SYS-035…SYS-050 source set. Therefore FND007-T01 is a conditional test vector and remains NOT EXECUTED.
- No code, validator, Contract declaration, Roadmap mapping, requirement status, controlled register or Owner Decision was changed.
- No source-specific timestamp guarantee, semantic acceptance or product behavior is claimed.
- The addendum is a research clarification only. It does not create a normative timestamp hierarchy or approve SYS-036.

## 6. Disposition

**Engineering status:** PARTIALLY REMEDIATED — ambiguity is explicitly decomposed and adversarial test vectors are specified.

**Remaining:** source-specific evidence for a publisher-issued immutable timestamp scheme; execution of the six test vectors in an approved verification route; Independent Auditor review; Owner approval before any normative interpretation or Contract change.

**Finding remains OPEN / NOT ACCEPTED.**

**End of FND-007 / SYS-036 Timestamp Semantics Clarification Addendum 001.**
