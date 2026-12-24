# NCVES Oracle Registry and Independence Instantiation Plan — Draft

**Document ID:** NCVES-ORC-REG-001  
**Revision:** 0.1.0  
**Status:** DRAFT / NO ORACLE INSTANCES REGISTERED  
**Normative effect:** NONE  
**Related finding:** NCVES-PH00-F-007

## 1. Registry status

The companion CSV contains the registry schema only and intentionally has zero Oracle instances. This accurately reflects the audit result. No model name, second plugin, repeated prompt or role label is accepted as proof of independence.

## 2. Mandatory instance binding

Every future Oracle instance must identify:
- stable Oracle ID and version;
- claim/test/function scope;
- expected-result authority and exact authoritative source;
- authority qualification and who authored the expected result;
- source, fixture, parser/extractor, SUT, model/provider and evaluator dependencies;
- execution environment and versioned configuration;
- common-mode failure analysis;
- qualified human adjudication route and escalation;
- evidence records, lifecycle state and independent review status.

## 3. Independence dimensions

Record role/method, source acquisition, authorship, expected-result authority, execution environment, data/fixture lineage, parser/toolchain, model/provider, evaluator, custody, credentials and organizational authority separately. Each dimension may be ESTABLISHED, PARTIAL, NOT_ESTABLISHED or UNKNOWN with evidence. A second plugin name is not a trust root.

## 4. Fail-closed policy

If expected-result authority or critical independence is not established, the result must remain INCONCLUSIVE / BLOCKED / NOT_ESTABLISHED. A human route is acceptable only when the person's qualification, authority, evidence access and conflict-of-interest controls are recorded.

## 5. Current status

Zero Oracle registry instances exist. No independent execution environment, external custodian, signing identity or trust root is claimed. This plan does not close F-007.
