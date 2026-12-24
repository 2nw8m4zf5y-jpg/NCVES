# NCVES Threat and Data-Flow Assessment Worksheet — Draft

**Document ID:** NCVES-SEC-ASSESS-001  
**Revision:** 0.1.0  
**Status:** DRAFT / SECURITY REVIEW REQUIRED  
**Normative effect:** NONE  
**Source:** Initial Threat Model Rev0.1.0, blob `9e6d98efd45395f8ab75becbfb4d0d82e9eba157`

## 1. Purpose

This worksheet expands the 15 preliminary threat scenarios identified by NCVES-AUDIT-028 finding F-005. It does not assert that any threat is fully assessed or any mitigation is implemented. Each threat row preserves the existing scenario, assets/boundary and mitigation text while exposing the missing assessment fields.

## 2. Required per-threat evidence

For every threat, record:
- threat actor and capability, including insider, external user, compromised provider, malicious source, extension or supply-chain actor where applicable;
- exact entry point and end-to-end data-flow path, including trust-boundary crossings;
- preconditions and required access;
- consequence and affected security properties/assets;
- likelihood rationale and impact rationale, using a defined, consistent risk method;
- treatment decision, mitigation/control, control owner and implementation evidence;
- residual risk, compensating controls, review trigger and expiry;
- explicit Owner risk acceptance where required.

Do not infer actors, likelihood, severity or control ownership from the threat title. Use UNKNOWN/UNASSESSED until evidence exists.

## 3. Data-flow coverage

The nine existing trust-boundary labels are not a complete data-flow model. The next design pass must create a source-to-sink inventory for at least: user input, public source retrieval, parsing/OCR, model/provider processing, extension execution, Oracle/evaluation, evidence persistence, dashboard/report/export, backup/restore and independent review. Each flow must identify data class, authorization, credentials, trust boundary, storage/retention, failure behavior and audit evidence.

## 4. Non-negotiable default-deny conditions

Until explicit Owner-approved policy and tested controls exist:
- real-source intake remains disabled;
- confidential, personal, internal, restricted and unknown-origin material remains prohibited from the public repository;
- non-public data transmission to external model/tool providers remains disabled;
- no threat mitigation is described as implemented without exact test evidence;
- the platform cannot accept its own residual risk.

## 5. Status

All 15 rows in the companion worksheet are DRAFT_NOT_TESTED. Risk values and treatment owners are unassessed. This worksheet does not close F-005, approve risk or authorize PH-01 real-source ingestion.
