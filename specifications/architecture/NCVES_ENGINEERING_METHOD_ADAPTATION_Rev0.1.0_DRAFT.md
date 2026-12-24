# NCVES Engineering Method Adaptation Note

**Document ID:** NCVES-METHOD-ADAPT-001  
**Revision:** 0.1.0  
**Status:** DRAFT / OWNER REVIEW REQUIRED  
**Normative effect:** NONE  
**Prepared:** 2026-12-24

## 1. Purpose

This note records how NCVES adapts publicly documented engineering and security practices from NASA, Microsoft, Apple and NIST. It does not claim access to confidential internal procedures, reproduce proprietary processes, or imply endorsement, certification or partnership.

The goal is to borrow disciplined methods: explicit stakeholder outcomes, traceable requirements, risk-driven design, security integrated through the lifecycle, independent verification, operational feedback and controlled change.

## 2. Public method sources and applicability

### 2.1 NASA systems engineering

The public NASA Systems Engineering Handbook describes stakeholder expectations, technical requirements, logical decomposition and design solution as interdependent and iterative processes. It emphasizes consistency among stakeholder expectations, ConOps and derived requirements, followed by validation against intended outcomes.

**NCVES adaptation:**
- PH-00 begins with mission, stakeholder needs, ConOps, constraints and measures of success.
- Requirements are not approved merely because they are written; they must be clear, feasible, traceable and verifiable.
- Architecture and ConOps are iterated against stakeholder expectations before the execution engine is selected.
- Verification (meeting specified requirements) and validation (meeting intended use and stakeholder outcomes) remain separate.
- Material architecture decisions preserve context, alternatives, consequences and reconsideration triggers.

### 2.2 Microsoft Security Development Lifecycle

Microsoft's public SDL guidance integrates security and privacy requirements, threat modeling, secure implementation, verification, release and response into the software lifecycle. Its public guidance also emphasizes least privilege and review separation.

**NCVES adaptation:**
- Threat modeling and data classification start in PH-00, not after implementation.
- Security requirements are linked to product requirements and trust boundaries.
- Untrusted source material is treated as data, not authority.
- Implementation checks, automated analysis, human review and operational response are planned as lifecycle activities.
- The person producing a critical change is not the sole reviewer or acceptance authority.

### 2.3 Apple public security guidance

Apple's public Platform Security and Developer Security documentation describe layered controls for identity, authorization, data protection, code validity, sandboxing and secure platform APIs.

**NCVES adaptation:**
- Prefer platform-provided security primitives and high-level APIs where applicable.
- Minimize custom cryptographic and authorization mechanisms.
- Separate authentication, authorization and data access.
- Apply least privilege and isolation to extensions and connectors.
- Treat data protection and usability as coupled design concerns.

These are general design principles, not a claim that NCVES uses Apple's private engineering process or platform implementation.

### 2.4 NIST Secure Software Development Framework

NIST SP 800-218 SSDF v1.1 is a final publication. NIST lists SP 800-218 Rev.1 v1.2 as a draft published on 2025-12-17. NCVES may monitor that draft, but must not cite it as a final normative standard until its status changes.

**NCVES adaptation:**
- Establish secure development practices and roles before runtime implementation.
- Protect the development environment and software supply chain.
- Verify security controls and preserve evidence.
- Handle vulnerabilities and corrective actions through an explicit lifecycle.

## 3. NCVES lifecycle synthesis

The adapted engineering loop is:

1. Establish stakeholder need and intended outcome.
2. Define scope, exclusions, constraints and operating concept.
3. Derive atomic, verifiable requirements and acceptance criteria.
4. Identify assets, trust boundaries, hazards, privacy/IP constraints and residual risks.
5. Develop a domain-neutral logical model and record architecture decisions.
6. Decompose work into finite packages with dependencies, owners, evidence and stop conditions.
7. Implement only after foundation entry criteria and authority gates are met.
8. Verify requirements with reproducible tests and justified Oracles.
9. Validate intended use with representative users and subject families.
10. Obtain independent challenge for critical conclusions and system claims.
11. Release only after security, operational and owner acceptance gates.
12. Monitor, respond, correct and reassess as threats, sources and dependencies change.

## 4. PH-00 application

PH-00 must produce more than a mission paragraph. Its evidence package should contain:
- approved mission and problem statement;
- stakeholder-needs register with candidate/approved traceability;
- ConOps covering actors, goals, operating context, assumptions, dependencies, normal/degraded modes and retirement;
- scope, exclusions and one-active-subject session decision;
- initial threat model, data classification and untrusted-input boundary;
- retention/deletion policy outline or explicit owner-approved deferral with real-source intake disabled;
- measurable success criteria, denominators and stop/escalation rules;
- requirement quality attributes and validation methods;
- human authority, reviewer separation and independence limitations;
- accessibility and intended-user needs;
- acceptance tests with actual execution evidence;
- unresolved decisions and risks visible for owner disposition.

## 5. Architecture restraint

Large organizations do not benefit from complexity for its own sake. NCVES must not assume microservices, autonomous agents, a fixed number of executable functions, a specific database, a cloud provider or an AI model before workload, scale, security, offline, cost and recovery requirements are evidenced.

A modular monolith is a viable starting hypothesis, not a pre-approved architecture. Any more complex design requires a recorded decision with options, constraints, measured justification and rollback implications.

## 6. Assurance and independence

- A passing structural validator proves only the invariants it actually checks.
- A successful CI run is not semantic acceptance.
- A test definition is not a test execution.
- A second AI response is not an independent Oracle by itself.
- A role name is not proof of separate custody, credentials or execution.
- A review report is not owner approval.
- A commit records a change; it does not make the change normative.

Critical claims must identify their evidence, method, source revision, evaluator, limitations and authority.

## 7. References

- NASA, Systems Engineering Handbook, §4.0 System Design Processes: https://www.nasa.gov/reference/4-0-system-design-processes/
- NASA, Systems Modeling Handbook for Systems Engineering (2025): https://standards.nasa.gov/node/3111
- Microsoft, Security Development Lifecycle: https://learn.microsoft.com/en-us/windows/security/security-foundations/msft-security-dev-lifecycle
- Microsoft, SDL Practices: https://www.microsoft.com/en-us/securityengineering/sdl/practices
- Apple, Platform Security (August 2026 edition): https://support.apple.com/guide/security/welcome/1/web
- Apple Developer, Security: https://developer.apple.com/documentation/security/
- NIST SP 800-218, SSDF v1.1 Final: https://csrc.nist.gov/Pubs/sp/800/218/Final
- NIST SSDF publications and revision status: https://csrc.nist.gov/Projects/ssdf/publications

**Status:** DRAFT / OWNER REVIEW REQUIRED. These references inform methodology only; they do not establish conformance or endorsement.
