# ARC-002 Owner-Question Namespace Correction Review

**Artifact ID:** NCVES-RES-SYS288-B007-ARC002-ORQ013-GOVERNANCE-REVIEW-001  
**Revision:** Rev0.1.0 DRAFT  
**Status:** ENGINEERING GOVERNANCE CORRECTION / NOT ACCEPTED  
**Normative effect:** NONE  
**Branch:** engineering/ncves-ph00-layer00-rev050-20261226

## 1. Newly discovered canonical Owner-question source

The repository already contains:
- Owner Review Question Pack Rev0.3.0, blob 7db2d3537f1e2a57c75bc1a6b190af6ee7e60800; ORQ-013 is “Generic module-to-module contracts”.
- Owner Review Question Crosswalk Rev0.2.0, blob a4fe88263cf265c0d97f40db6c90bf437cff3981; ORQ-013 maps to SYS-174 and is NO DECISION; CANDIDATE ONLY.
- Architecture Decision Input Matrix Rev0.1.0, blob 8818a592dc0ccb9d610084a79d85b95d7166d05f; SYS-174 row is NO SCOPED OWNER DECISION; PENDING / NOT ESTABLISHED.

## 2. Defect in prior ARC-002 Owner Brief

ARC-002 Owner Brief Rev0.1.0/Rev0.2.0 introduced ODQ-ARC002-01…07 as seven subquestion IDs. Although it did not create ODR entries, this duplicates and fragments the already-existing ORQ-013 question identity. The seven topics are useful as a decision decomposition, but must not be maintained as a parallel question namespace.

## 3. Correction

- Withdraw ODQ-ARC002-01…07 as current identifiers; preserve their content only as unnumbered decision dimensions under ORQ-013.
- Create ORQ-013 Decision Support Note Rev0.1.0, retaining the seven dimensions without assigning new IDs.
- Keep ORQ-012 separate for module population/hierarchy and the 13-to-18 distinction.
- Update the ARC-002 crosswalk and design to reference ORQ-013 and existing CF-001…CF-022.
- Preserve prior Owner Brief files as immutable historical drafts; they are superseded for current navigation.

## 4. Non-interference

No ODR, controlled Owner Question Pack, Owner Decision Input Matrix, System Contract, Roadmap, gate, phase status, module identity, implementation or protected branch changed. No Owner decision is recorded.

**Verdict:** GOVERNANCE IDENTITY CORRECTED; ORQ-013 REMAINS PENDING.

**End of review.**
