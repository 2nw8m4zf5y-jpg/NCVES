# NCVES PH-00 Research Batch 02 — Supplement 001

**Document ID:** NCVES-RES-PH00-B02-SUP-001  
**Revision:** 0.1.0  
**Status:** SUPPLEMENTARY RESEARCH / DRAFT / OWNER AND DOMAIN REVIEW REQUIRED  
**Normative effect:** NONE  
**Date:** 2026-12-24  
**Applies to:** NCVES-SYS-008 through NCVES-SYS-018  
**Base report:** `research/PH00/NCVES_PH00_RESEARCH_BATCH_02_SYS008_SYS018_Rev0.1.0_DRAFT.md`, blob `bdf9a6a200de9741df29c7b25e1d6893c9c8dccb`  
**Base evidence matrix:** `research/PH00/NCVES_PH00_RESEARCH_BATCH_02_EVIDENCE_MATRIX_Rev0.1.0_DRAFT.csv`, blob `244b7de1d116a8ba222995dcfdc8d54e51c0e830`

## 1. Purpose and preservation rule

This addendum appends supplementary primary-source evidence and sharper technical qualifications discovered during continued research. It does not replace, rewrite, or silently amend the base Batch 02 report or its evidence matrix. Existing source IDs E-01 through E-11 remain unchanged. New sources are assigned E-12 through E-26 in the companion evidence-matrix addendum.

All findings remain preliminary and PROPOSED. No contract, register, roadmap, acceptance suite, or Owner Decision is changed. Independent audit remains deferred by owner instruction.

## 2. Supplementary findings

### 2.1 Domain neutrality and extension boundary (SYS-008 / SYS-009)

W3C RDF 1.1 provides a generic graph data model, while RDF Schema supplies a vocabulary layer for defining classes and properties. W3C PROV-DM makes the architectural distinction even more explicit: it has a domain-agnostic provenance core and extension points for domain/application-specific information.

**Research consequence:** SYS-008 should be interpreted as “no single domain ontology is mandatory in the universal core,” not “the system has no ontology.” A minimal generic kernel remains necessary. The kernel/extension boundary must be testable by cross-family fixtures and must preserve specialist semantics without flattening them into arbitrary untyped blobs.

**SYS-009 additional control:** extension manifests and runtime checks should declare capabilities, data classes, dependency versions, permissions, isolation, resource limits, provenance, revocation state, and conformance evidence. NIST SP 800-53 AC-5/AC-6 supports separation of duties and least privilege, but does not itself specify a plugin sandbox. Runtime permission enforcement remains an NCVES design obligation.

### 2.2 Human authority, challenge, and independence (SYS-010 / SYS-011 / SYS-016)

W3C PROV-DM models delegation as an agent acting on behalf of a responsible agent. NIST SP 800-53 distinguishes separation of duties and least privilege. NASA IV&V materials describe technical, managerial, and financial independence.

**Research consequence:** keep three controls distinct:
- SYS-010: who has authority to decide or delegate;
- SYS-011: whether an effective challenge process exists;
- SYS-016: whether the claimed independence is supported by evidence.

A different reviewer or plugin name is not enough to claim full independence. Independence must be scoped by relevant dimensions: authorship, assumptions/logic, data/fixtures, evaluator, tools/model, execution, credentials, custody, management/reporting, incentives, and decision authority. A review may be technically separate but still share data, logic, credentials, or custody. Report that limitation instead of issuing a binary “independent” label.

### 2.3 Reproducibility (SYS-012)

Reproducible Builds defines a narrow, strong case: identical outputs from the same source, environment, and instructions. SLSA Build Provenance v1.2 provides a structured account of where, when, and how a software artifact was produced.

**Research consequence:** these sources support exact source/environment/method pinning, but their build-specific guarantees must not be overgeneralized to all research. NCVES should declare the target reproducibility class and comparison rule: bit-identical, structurally equivalent, semantically equivalent, procedural replay, or expert-adjudicated. External model/provider drift, inaccessible source content, and lawful retention restrictions must reduce the declared reproducibility level rather than be hidden.

### 2.4 Append-only history (SYS-013)

RFC 9162 defines Merkle consistency proofs that let clients verify append-only consistency between earlier and later tree states in Certificate Transparency.

**Research consequence:** append-only application semantics, tamper-evident cryptographic history, independently witnessed history, and externally protected custody are different assurance levels. Merkle proofs can support consistency checking but do not alone prove truth, authorship, authorization, non-truncation, or absence of split views. Any NCVES claim must name its exact trust boundary and checkpoint/witness assumptions.

### 2.5 Complexity and visible failure (SYS-014 / SYS-015)

NIST SP 800-160 Vol. 1 Rev. 1 explicitly recognizes that some complexity is unavoidable and advocates reducing unnecessary complexity. It discusses clear abstractions, modular structure, and safe response/recovery to failure, including degraded/alternative secure operation or shutdown when recovery would be unsafe.

**Research consequence:** “simplest” is comparative, not an absolute component-count target. Assess dependencies, interfaces, state ownership, failure modes, operational burden, security, testability, recoverability, and cognitive load. For SYS-015, an operation can have an unknown outcome after timeout or external side effect; it must not be mislabeled ordinary FAILED or SUCCEEDED. Distinguish partial, blocked, cancelled, degraded, recovery-required, and outcome-unknown states.

### 2.6 Evolution, privacy, and IP (SYS-017 / SYS-018)

NIST SP 800-128 supports controlled configuration management and change records. The NIST Privacy Framework page identifies version 1.1 (December 2026) as the current framework and states the framework itself is not law. WIPO explains that computer programs receive copyright protection and licenses are permissions from rights holders. SPDX provides machine-readable license identifiers and expressions.

**Research consequence:** versioning and migration are necessary, but rollback is not always possible after irreversible data transformations or external side effects. Distinguish rollback, forward-fix, compensation, and restore. For privacy/IP, public availability does not equal unrestricted reuse permission. Track purpose, data class, access, retention/deletion, jurisdiction/applicability, source license/terms, attribution, permitted operations, third-party processing, and unresolved rights questions. SPDX identifiers improve machine-readable metadata but do not determine legal permission for a particular use.

## 3. Additional acceptance-test refinements

These are proposed only; none were executed.

- SYS-008: add a new subject family without changing mandatory core fields; preserve extension data through import/export.
- SYS-009: deny revoked, incompatible, over-privileged, untrusted, or over-budget packs; prove they cannot mutate protected core state.
- SYS-010: reject missing, expired, revoked, or out-of-scope delegation; prove recommendation is not approval.
- SYS-011: reviewer accesses primary evidence, can choose challenge methods, and can report without developer approval.
- SYS-012: replay under a declared equivalence class; detect source, tool, method, model, and configuration drift.
- SYS-013: test append-only consistency, forked views, truncation, missing checkpoints, and privacy-compatible deletion.
- SYS-014: compare at least two viable architecture alternatives using explicit complexity and risk dimensions.
- SYS-015: inject timeout after side effect; require OUTCOME_UNKNOWN until reconciliation; verify idempotent retry.
- SYS-016: inject shared data/model/logic/credentials and verify independence limitations are disclosed.
- SYS-017: interrupt migration and test rollback or the declared compensating/forward-recovery route.
- SYS-018: test unknown license status, prohibited processing, retention expiry, deletion, and export restrictions.

## 4. Source applicability and limitations

- W3C RDF/PROV are conceptual data/provenance models, not required NCVES technologies.
- NIST SP 800-53, SP 800-128, SP 800-160, and the Privacy Framework are guidance/control sources whose application must be tailored; they do not automatically bind NCVES.
- NASA IV&V independence dimensions are a high-assurance reference, not a requirement for every low-risk review.
- RFC 9162 is an Experimental IETF protocol for certificate transparency; its mechanisms are analogies requiring a separate NCVES threat model.
- Reproducible Builds and SLSA concern software build artifacts and provenance; they do not establish deterministic reproducibility of human judgments or nondeterministic AI outputs.
- WIPO and SPDX do not replace jurisdiction-specific legal review or determine whether a specific source can lawfully be ingested, transformed, retained, or redistributed.

## 5. Disposition

- Base Batch 02 report: preserved unchanged.
- Base Batch 02 evidence matrix: preserved unchanged.
- New evidence: E-12 through E-26, recorded in the companion matrix addendum.
- Requirements: all remain PROPOSED_CANDIDATE.
- Normative changes: none.
- Tests: proposed only; NOT EXECUTED.
- Independent audit: NOT EXECUTED by owner instruction.
- Owner decisions: none.

**Overall supplementary conclusion:** the original Batch 02 verdict remains CONDITIONAL. This addendum strengthens the evidence base and clarifies limits; it does not upgrade any requirement to APPROVED, VERIFIED, or ACCEPTED.
