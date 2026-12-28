# NCVES PH-00 / FND-008 Batch007 — F-B007-ARC-004 / F-B007-ARC-008 Evidence-Dependency Crosswalk

**Artifact ID:** NCVES-B007-ARC-004-008-DEPENDENCY-001  
**Revision:** Rev0.1.0 DRAFT / ENGINEERING RESEARCH / NOT ACCEPTED  
**Session:** 070  
**Date:** 2026-12-28  
**Active Engineering Mandate:** NCVES-ENG-MANDATE-001 Rev0.7.0 APPROVED / ACTIVE; blob `eb3e054a56ff038403a7271825373c6be6fbdae0`  
**System Contract:** Rev0.3.0 DRAFT / OWNER APPROVAL REQUIRED; blob `e6a0bf2f11ac32467db93595202566b9e96cc575`  
**Roadmap:** Rev1.2.0 DRAFT / OWNER REVIEW REQUIRED; blob `dcf8b0cf523f3ef91824cb32c8480ec24eadf4c7`  
**Baseline:** NCVES branch `engineering/ncves-ph00-layer00-rev050-20261226`; pre-package HEAD `ccb76ff639ccdac821f0fd45a3e33cab30dbf852`; Documents pre-package HEAD `2c2093bcaf7fd7371dbfeb7594e6ce7fe99dc896`.  
**Normative effect:** NONE. No finding status, requirement, architecture, module population, hierarchy, ownership, WI, Gate, ODR decision or acceptance status is changed.

## 1. Objective and verdict

Determine whether F-B007-ARC-004 (SYS-175 authoritative data ownership/write/transaction model) and F-B007-ARC-008 (Contract/Roadmap 13-to-18 responsibility/module population) are duplicate findings or distinct findings that share evidence and have a dependency relationship.

**Primary verdict: DISTINCT FINDING SCOPES; SHARED EVIDENCE; PARTIAL DEPENDENCY.**

The findings are not duplicates. Their failure conditions differ:

- **ARC-004** is triggered by the absence of an authoritative mapping from in-scope data/aggregates/entities/fields to responsible logical owners, plus missing command/write authority and transaction/conflict semantics. It remains open even if the 13-to-18 population is resolved.
- **ARC-008** is triggered by the unresolved population/classification relationship between the 18 Contract §14.1 logical-responsibility locators and the 13 initial Roadmap §7 logical modules. It remains open even if a candidate data-authority map is produced.

The findings share evidence because a complete ARC-004 module-authority map needs a defined population/locator set. ARC-008 therefore constrains the completeness and denominator of ARC-004. That dependency does not collapse the findings into one.

## 2. Source and artifact basis

| Source | Exact scope | What it establishes | What it does not establish |
|---|---|---|---|
| System Contract Rev0.3.0 §14.1 | 18 numbered logical responsibilities; SYS-172–SYS-180 immediately follow | The source locator population and explicit architecture obligations | Whether responsibilities 14–18 are peers, subordinate responsibilities, cross-cutting capabilities, or a separate architecture layer |
| Roadmap Rev1.2.0 §7 | 13 initial logical modules | The initial 13 logical-module set and its conceptual descriptions | Exhaustiveness against all Contract responsibilities; a 13-module ceiling; a parent/child hierarchy |
| Roadmap Rev1.2.0 §8 | Core/extension boundaries | High-level separation of core and domain-pack responsibilities | A mapping of Contract entries 14–18 to specific §7 modules |
| Conceptual Data Model Rev0.1.0 §§2–7 | Aggregates, entities, typed relations, authority and projection principles | Conceptual aggregate-level owned truth and source-of-truth invariants | An accepted aggregate/entity/field-to-module allocation, command permissions, physical write path or deployed transaction behavior |
| Work-Package and Roadmap Model Rev0.1.0 §5 | Safe parallelism | General preconditions for parallel work and conflict prevention/resolution | Concrete lock/isolation/conflict implementation or per-entity transaction boundaries |
| Architecture Findings Ledger Rev0.2.0 | ARC-004 and ARC-008 records | Existing stable finding identities, scopes, triggers and status | Permission to change finding statuses |
| Write-Authority Transaction Assessment Rev0.1.0 | 35-row conceptual map and command/transaction review | 0 accepted entity/module ownership mappings; no complete command/write/transaction map | A module population decision or implementation-backed write path |
| Multi-Affinity Roadmap Cross-Check Rev0.1.0 | Ten corrected multi-affinity rows | Seven pairs use locators within the first 13; three pairs touch Contract locators 16–18 | Ownership, interfaces, write grants or transaction semantics |

## 3. Distinct triggers and closure boundaries

### 3.1 F-B007-ARC-004 — SYS-175 data-authority gap

**Trigger:** even with a known module population, the inspected source set does not establish which logical responsibility owns authoritative truth for each relevant aggregate/entity/field, which commands may mutate it, or how transactions and conflicts are resolved.

**Scope includes:**
- aggregate/entity/field-to-responsibility authority;
- authoritative source-of-truth designation;
- command and handler authorization;
- create/update/delete or state-transition write paths where applicable;
- transaction boundaries and atomicity;
- isolation, ordering and concurrency semantics;
- idempotency, retry, replay and partial-failure handling;
- conflict detection, adjudication and reconciliation;
- side-effect consistency and durable event relationships.

**Required evidence to resolve the finding:**
1. An approved responsibility/module population or an explicitly bounded source-locator set for provisional mapping.
2. A complete row-by-row map from authoritative aggregate/entity/field to responsible logical owner, including explicit UNKNOWN / NOT APPLICABLE dispositions.
3. Command catalogue with operation identity, actor/grant, read/write set, input/output contract and side effects.
4. Per-command or justified command-family transaction boundary, atomicity and failure semantics.
5. Concurrency, ordering, idempotency, retry, replay, conflict and reconciliation rules.
6. Source-backed implementation/interface evidence where the claim concerns actual behavior.
7. Independent expected-result basis and reproducible negative/positive tests before any runtime behavior is marked verified.

**Closure evidence:** an accepted and complete authority map tied to the approved population; traceable command/write paths; explicit transaction/conflict semantics; relevant executable verification and independent review where required; and the required Owner disposition. A 13-to-18 crosswalk alone cannot close ARC-004.

### 3.2 F-B007-ARC-008 — 13-to-18 population gap

**Trigger:** Contract §14.1 contains 18 logical-responsibility locators while Roadmap §7 lists 13 initial logical modules; the five additional locators 14–18 are not classified by an approved relationship to the initial 13.

**Scope includes:**
- whether the 18 entries are responsibility locators, logical modules, or a mixed set;
- how the 13 initial Roadmap modules relate to Contract entries 1–13;
- explicit classification of Contract entries 14–18 as peer modules, subordinate responsibilities, cross-cutting capabilities, or another source-supported form;
- parent/child or containment relationships, if explicitly authorized and evidenced;
- consequences for the descriptor denominator and architecture coverage;
- consistent terminology that does not confuse logical responsibility counts with deployable service counts.

**Required evidence to resolve the finding:**
1. A source-backed 13-to-18 crosswalk covering all 18 locators, with each relation typed and justified.
2. Explicit classification for each of entries 14–18, with source citations and unresolved alternatives retained where evidence is insufficient.
3. A descriptor-denominator impact assessment and consequences for SYS-173, SYS-174 and SYS-175.
4. A controlled interpretation or successor wording approved through Owner governance; no silent amendment to Contract or Roadmap.
5. If hierarchy is selected, explicit parent/child evidence and corresponding interface, dependency, ownership and failure-behavior implications.

**Closure evidence:** a complete controlled crosswalk or other explicit Owner-approved interpretation; all 18 locators accounted for; source-consistent terminology; descriptor and traceability consequences reconciled; and the required Owner decision recorded. A data-authority map alone cannot close ARC-008.

## 4. Dependency and overlap analysis

### 4.1 Dependency relationship

`ARC-008 → ARC-004 (population/denominator dependency)`

This arrow means: resolution of ARC-008 provides the approved population or typed responsibility set needed to claim that an ARC-004 authority map is complete against the intended architecture population.

It does **not** mean:
- ARC-008 proves data ownership;
- ARC-008 supplies write permissions or transaction semantics;
- ARC-004 requires that every implementation use exactly 13 or exactly 18 deployable services;
- the two findings share the same acceptance criterion.

ARC-004 can continue in bounded, explicitly provisional work using the existing 18 source locators and the conceptual 35-row aggregate/entity map. It must mark unresolved module allocation as UNKNOWN and must not claim completeness. The missing population decision blocks final denominator closure, not all useful investigation.

### 4.2 Shared evidence, not duplicate failure conditions

The following artifacts legitimately contribute to both findings:
- 35-row Aggregate/Entity/Field Responsibility Map;
- ten-row Multi-Affinity Responsibility Crosswalk;
- 13-to-18 Roadmap cross-check;
- Conceptual Data Model and SYS-172–SYS-175 source excerpts.

Their contribution differs:
- For ARC-008, they show that proposed affinities cannot classify the five extra responsibility locators or establish a hierarchy.
- For ARC-004, they show that conceptual affinities are not authoritative write grants and that entity/field ownership, commands and transactions remain unestablished.

Reusing an artifact as evidence for two distinct propositions is not duplication when the proposition and required closure proof differ.

### 4.3 Three multi-affinity rows at the intersection

The corrected ten-row crosswalk identifies three rows involving locators outside Roadmap §7:
- Defect: Contract locator 18 ↔ 11;
- ChangeEvent: Contract locator 07 ↔ 18;
- Invocation: Contract locator 16 ↔ 17.

These rows are the clearest intersection of the two findings:
- ARC-008: locators 16–18 are not classified against the initial 13-module population.
- ARC-004: the corresponding conceptual affinities do not establish authoritative entity ownership, command authority, transaction boundaries or conflict semantics.

The other seven multi-affinity pairs use locators within the initial 13. They remain relevant to ARC-004 because their data/write semantics are still unknown, but they do not depend on the 13-to-18 classification gap in the same direct way.

## 5. Explicit non-overlap boundaries

| Do not infer | Correct boundary |
|---|---|
| “The 18 responsibilities are 18 modules.” | Contract §14.1 supplies 18 responsibility locators; module classification remains unresolved. |
| “The 13 Roadmap modules are the complete architecture population.” | Roadmap §7 calls them initial logical modules; exhaustiveness is not established. |
| “Resolving 13-to-18 closes data authority.” | Population classification does not supply entity ownership, write grants, transactions or conflict semantics. |
| “A data-authority map proves the 13-to-18 hierarchy.” | Ownership assignments do not determine whether entries 14–18 are peers, children or cross-cutting responsibilities. |
| “Different candidate affinities prove separate writers.” | Candidate affinity does not establish a write path or even a command handler. |
| “One authoritative truth means one code-level writer.” | Multiple authorized handlers may be legitimate when authority, transaction and conflict semantics are explicit. |
| “Shared evidence means duplicate findings.” | Finding identity follows the distinct failure condition and closure evidence, not the number of artifacts cited. |

## 6. Finding disposition

| Finding | Current status | This package's contribution | Status change |
|---|---|---|---|
| F-B007-ARC-004 | OPEN | Refines the distinction between population dependency and data-authority failure; specifies closure evidence and non-overlap boundary | NONE |
| F-B007-ARC-008 | OPEN | Refines the distinction between population classification and data-authority mapping; specifies closure evidence and non-overlap boundary | NONE |

**No new finding ID is created.** The current evidence fits the existing scopes. No finding is closed, downgraded, merged, split or reclassified.

## 7. Epistemic classification

- **FACT:** Contract §14.1 lists 18 numbered logical responsibilities; Roadmap §7 lists 13 initial logical modules; SYS-175 separately requires authoritative data ownership and prevention of conflicting sources of truth.
- **OBSERVATION:** the 35-row conceptual map contains 0 accepted entity-to-module ownership assignments; the ten-row multi-affinity crosswalk has seven pairs within the first 13 locators and three pairs touching Contract locators 16–18.
- **INFERENCE:** ARC-008 is a population/denominator dependency for final completeness claims under ARC-004; the findings remain distinct because their triggers and closure evidence differ.
- **UNKNOWN:** final classification of Contract entries 14–18; module-level authority; concrete write commands; per-command transactions; implementation-backed conflict and recovery behavior.
- **BLOCKER:** complete ARC-004 closure against the final architecture population is blocked by unresolved ARC-008 classification and absent lower-level authority/command evidence. Bounded conceptual work remains possible.

## 8. Execution and program status

- Static source and artifact comparison: COMPLETED for this bounded scope.
- New finding IDs: 0.
- Existing finding status changes: 0.
- Module IDs, owners, hierarchy, interfaces, WIs, Gates or ODR decisions created: 0.
- Normative Contract/Roadmap changes: 0.
- Runtime tests, build, CI, independent Oracle, Independent Audit and Owner acceptance of Batch007: NOT EXECUTED / NOT ESTABLISHED.
- Batch007: OPEN / INCOMPLETE_DRAFT.
- PH-00: ENGINEERING IN PROGRESS / NOT ACCEPTED.
- GATE-00: OPEN.
- PH-01: NOT AUTHORIZED.
- Batch008 sequencing deviation: UNRESOLVED.
- Batch009: NOT STARTED.

**Next bounded work:** compare the exact SYS-173 descriptor denominator and the five required descriptor fields against all 18 Contract §14.1 locators and the current 13-to-18 classification evidence. Keep entries 14–18 unclassified unless source-backed evidence or an Owner decision resolves them. Do not assign module IDs or close ARC-001/008 by inference.

**End of Rev0.1.0 DRAFT.**
